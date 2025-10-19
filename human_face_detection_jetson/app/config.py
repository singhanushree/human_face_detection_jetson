# Contents of /human_face_detection_jetson/human_face_detection_jetson/app/config.py

class Config:
    def __init__(self):
        self.model_selection = 'yolov5'  # Default model
        self.simulate_cpu_power = True  # Simulate CPU computing power
        self.detection_threshold = 0.5  # Confidence threshold for detections
        self.jetson_optimizations = {
            'enable_tensor_rt': True,
            'use_cuda': True,
            'max_batch_size': 1,
        }

    def get_model_selection(self):
        return self.model_selection

    def set_model_selection(self, model_name):
        self.model_selection = model_name

    def is_simulating_cpu_power(self):
        return self.simulate_cpu_power

    def get_detection_threshold(self):
        return self.detection_threshold

    def get_jetson_optimizations(self):
        return self.jetson_optimizations