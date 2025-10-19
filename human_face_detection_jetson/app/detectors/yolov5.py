from pathlib import Path
import torch
import cv2

class YOLOv5FaceDetector:
    def __init__(self, model_path='yolov5s.pt', conf_threshold=0.4):
        self.model = torch.hub.load('ultralytics/yolov5', 'custom', path=model_path)
        self.conf_threshold = conf_threshold

    def detect_faces(self, image):
        results = self.model(image)
        detections = results.xyxy[0]  # Get detections
        faces = []

        for *box, conf, cls in detections.tolist():
            if conf >= self.conf_threshold and int(cls) == 0:  # Assuming class 0 is for 'person'
                faces.append({
                    'box': box,
                    'confidence': conf
                })

        return faces

    def draw_boxes(self, image, faces):
        for face in faces:
            x1, y1, x2, y2 = map(int, face['box'])
            cv2.rectangle(image, (x1, y1), (x2, y2), (255, 0, 0), 2)
            cv2.putText(image, f'Conf: {face["confidence"]:.2f}', (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

        return image

def main():
    detector = YOLOv5FaceDetector()
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        faces = detector.detect_faces(frame)
        frame = detector.draw_boxes(frame, faces)

        cv2.imshow('YOLOv5 Face Detection', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()