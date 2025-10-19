import streamlit as st
import cv2
import numpy as np
from app.detectors.mtcnn import MTCNN
from app.detectors.yolov5 import YOLOv5
from app.detectors.opencv_dnn import OpenCVDNN
from app.detectors.facenet import FaceNet

def load_detector(model_name):
    if model_name == "MTCNN":
        return MTCNN()
    elif model_name == "YOLOv5":
        return YOLOv5()
    elif model_name == "OpenCV DNN":
        return OpenCVDNN()
    elif model_name == "FaceNet":
        return FaceNet()
    else:
        raise ValueError("Unknown model name")

def main():
    st.title("Human Face Detection App")
    
    model_name = st.selectbox("Select Face Detection Model", ["MTCNN", "YOLOv5", "OpenCV DNN", "FaceNet"])
    detector = load_detector(model_name)

    st.write("Starting webcam...")
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            st.write("Failed to capture image")
            break

        detections = detector.detect_faces(frame)
        for detection in detections:
            x, y, w, h = detection['box']
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        st.image(frame, channels="BGR", use_column_width=True)

        if st.button("Stop"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()