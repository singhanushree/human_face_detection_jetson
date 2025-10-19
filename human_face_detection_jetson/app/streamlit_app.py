from streamlit import st
import cv2
import numpy as np
from app.config import CONFIG
from app.detectors import mtcnn, yolov5, opencv_dnn, facenet
from app.components.camera import Camera
from app.utils.helpers import log_performance

# Initialize the Streamlit app
st.title("Human Face Detection on NVIDIA Jetson Orin")
st.sidebar.title("Settings")

# Model selection
model_option = st.sidebar.selectbox("Select Face Detection Model", 
                                     ["MTCNN", "YOLOv5", "OpenCV DNN", "FaceNet"])

# Initialize camera
camera = Camera()

# Display webcam feed
stframe = st.empty()
while True:
    frame = camera.get_frame()
    if frame is not None:
        stframe.image(frame, channels="BGR")

        # Perform face detection
        if model_option == "MTCNN":
            detections = mtcnn.detect_faces(frame)
        elif model_option == "YOLOv5":
            detections = yolov5.detect_faces(frame)
        elif model_option == "OpenCV DNN":
            detections = opencv_dnn.detect_faces(frame)
        elif model_option == "FaceNet":
            detections = facenet.detect_faces(frame)

        # Draw detections on the frame
        for detection in detections:
            x, y, w, h = detection['box']
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, detection['label'], (x, y - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Log performance metrics
        log_performance(detections)

        # Update the displayed frame
        stframe.image(frame, channels="BGR")

# Cleanup
camera.release()