def preprocess_image(image):
    # Resize the image to the required input size for the detection models
    resized_image = cv2.resize(image, (224, 224))  # Example size, adjust as needed
    # Normalize the image
    normalized_image = resized_image / 255.0
    # Convert the image to a format suitable for the model (e.g., HWC to CHW)
    preprocessed_image = np.transpose(normalized_image, (2, 0, 1))
    return preprocessed_image

def preprocess_video_frame(frame):
    # Convert the frame to RGB format
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    # Preprocess the frame for detection
    return preprocess_image(rgb_frame)