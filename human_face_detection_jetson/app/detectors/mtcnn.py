from mtcnn import MTCNN
import cv2

class MTCNNDetector:
    def __init__(self):
        self.detector = MTCNN()

    def detect_faces(self, image):
        # Convert the image from BGR to RGB
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        # Use MTCNN to detect faces
        faces = self.detector.detect_faces(rgb_image)
        return faces

    def draw_faces(self, image, faces):
        for face in faces:
            x, y, width, height = face['box']
            cv2.rectangle(image, (x, y), (x + width, y + height), (0, 255, 0), 2)
        return image