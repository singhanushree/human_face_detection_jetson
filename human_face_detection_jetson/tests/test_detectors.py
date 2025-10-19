import unittest
from app.detectors.mtcnn import MTCNNDetector
from app.detectors.yolov5 import YOLOv5Detector
from app.detectors.opencv_dnn import OpenCVDNNDetector
from app.detectors.facenet import FaceNetDetector

class TestFaceDetectors(unittest.TestCase):

    def setUp(self):
        self.mtcnn_detector = MTCNNDetector()
        self.yolov5_detector = YOLOv5Detector()
        self.opencv_dnn_detector = OpenCVDNNDetector()
        self.facenet_detector = FaceNetDetector()

    def test_mtcnn_detection(self):
        # Test MTCNN detector with a sample image
        image = "path/to/sample/image.jpg"
        detections = self.mtcnn_detector.detect_faces(image)
        self.assertIsInstance(detections, list)
        self.assertGreater(len(detections), 0)

    def test_yolov5_detection(self):
        # Test YOLOv5 detector with a sample image
        image = "path/to/sample/image.jpg"
        detections = self.yolov5_detector.detect_faces(image)
        self.assertIsInstance(detections, list)
        self.assertGreater(len(detections), 0)

    def test_opencv_dnn_detection(self):
        # Test OpenCV DNN detector with a sample image
        image = "path/to/sample/image.jpg"
        detections = self.opencv_dnn_detector.detect_faces(image)
        self.assertIsInstance(detections, list)
        self.assertGreater(len(detections), 0)

    def test_facenet_detection(self):
        # Test FaceNet detector with a sample image
        image = "path/to/sample/image.jpg"
        detections = self.facenet_detector.detect_faces(image)
        self.assertIsInstance(detections, list)
        self.assertGreater(len(detections), 0)

if __name__ == '__main__':
    unittest.main()