from imutils.video import VideoStream
import cv2
import time

class Camera:
    def __init__(self, src=0):
        self.stream = VideoStream(src=src).start()
        time.sleep(2.0)  # Allow the camera to warm up

    def read(self):
        frame = self.stream.read()
        return frame

    def stop(self):
        self.stream.stop()