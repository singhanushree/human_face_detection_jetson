# Human Face Detection on NVIDIA Jetson Orin

This project is a Streamlit application designed for human face detection, optimized for the NVIDIA Jetson Orin platform. It provides a user-friendly interface to detect faces using various algorithms and simulates CPU computing power.

## Features

- **Multiple Face Detection Models**: The application supports several face detection algorithms, including:
  - MTCNN
  - YOLOv5
  - OpenCV DNN
  - FaceNet

- **Webcam Integration**: Real-time face detection using webcam feed.

- **Performance Metrics**: Displays CPU parameters and model metrics to evaluate performance.

- **Docker Support**: Easily deployable using Docker with configurations for both general and Jetson-specific environments.

## Project Structure

```
human_face_detection_jetson
├── app
│   ├── streamlit_app.py        # Main entry point for the Streamlit application
│   ├── config.py               # Configuration settings for the application
│   ├── components               # UI components for the application
│   │   ├── camera.py           # Webcam feed handling
│   │   └── ui.py               # User interface components
│   ├── detectors                # Face detection algorithms
│   │   ├── __init__.py         # Initialize detectors package
│   │   ├── mtcnn.py            # MTCNN face detection
│   │   ├── yolov5.py           # YOLOv5 face detection
│   │   ├── opencv_dnn.py       # OpenCV DNN face detection
│   │   └── facenet.py          # FaceNet face detection
│   ├── models                   # Model configuration settings
│   │   └── model_configs.py     # Configuration for different models
│   └── utils                    # Utility functions
│       ├── preprocess.py        # Image preprocessing functions
│       └── helpers.py           # Helper functions
├── tests                        # Unit tests for the application
│   ├── test_detectors.py       # Tests for face detection algorithms
│   └── test_app.py             # Tests for the main application logic
├── Dockerfile                   # Docker image definition
├── docker                       # Jetson-specific Docker configurations
│   └── Dockerfile.jetson       # Jetson Docker image definition
├── requirements.txt             # Python dependencies
├── requirements-jetson.txt      # Jetson-specific dependencies
├── pyproject.toml              # Project metadata and dependency management
├── .github                      # GitHub workflows
│   └── workflows
│       └── ci.yml              # Continuous integration workflow
├── .gitignore                   # Files to ignore by Git
├── LICENSE                      # Licensing information
└── README.md                    # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/singhanushree/human_face_detection_jetson.git
   cd human_face_detection_jetson
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. For Jetson-specific dependencies, install:
   ```
   pip install -r requirements-jetson.txt
   ```

4. Run the application:
   ```
   streamlit run app/streamlit_app.py
   ```

## Usage

- Open your web browser and navigate to `http://localhost:8501` to access the application.
- Select the desired face detection model and start the webcam feed to see real-time face detection.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.