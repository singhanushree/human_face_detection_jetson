# File: /human_face_detection_jetson/human_face_detection_jetson/app/models/model_configs.py

class ModelConfig:
    def __init__(self, name, input_size, confidence_threshold, nms_threshold):
        self.name = name
        self.input_size = input_size
        self.confidence_threshold = confidence_threshold
        self.nms_threshold = nms_threshold

# Configuration for different face detection models
model_configs = {
    "MTCNN": ModelConfig(name="MTCNN", input_size=(640, 480), confidence_threshold=0.9, nms_threshold=0.3),
    "YOLOv5": ModelConfig(name="YOLOv5", input_size=(640, 640), confidence_threshold=0.25, nms_threshold=0.45),
    "OpenCV_DNN": ModelConfig(name="OpenCV_DNN", input_size=(300, 300), confidence_threshold=0.5, nms_threshold=0.4),
    "FaceNet": ModelConfig(name="FaceNet", input_size=(160, 160), confidence_threshold=0.8, nms_threshold=0.5),
}

def get_model_config(model_name):
    return model_configs.get(model_name, None)