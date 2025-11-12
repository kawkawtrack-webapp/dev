# Emotion Detection Service

This service provides emotion detection capabilities for the KawKawTrack application, allowing the system to analyze facial expressions in meal photos to determine the user's emotional state while eating.

## Overview

The emotion detection service integrates with the meal analysis pipeline to provide additional context about the user's eating experience. By detecting emotions such as happiness, satisfaction, or stress, the application can provide more personalized nutrition recommendations and insights.

## Architecture

The emotion detection system consists of several components:

1. **Emotion Detection Service** (`emotion_detection_service.py`) - Main service that orchestrates emotion detection
2. **Emotion Analyzers** (`emotion_analyzers.py`) - Different implementations for emotion detection
3. **API Integration** (`../composite_meal_service.py`) - Integration with the meal analysis pipeline
4. **API Endpoints** (`../../routers/emotion_detection.py`) - REST API endpoints for emotion detection

## Supported Analyzers

### DeepFace Analyzer

Uses the DeepFace library with TensorFlow backend for emotion detection.

- **Models**: VGG-Face, FaceNet, OpenFace, DeepFace
- **Emotions**: angry, fear, neutral, sad, disgust, happy, surprise
- **Advantages**: High accuracy, multiple model support
- **Disadvantages**: Requires TensorFlow, larger model size

### OpenCV Analyzer

Uses OpenCV's built-in face detection and emotion recognition capabilities.

- **Models**: Haar cascades for face detection
- **Emotions**: Basic emotion classification
- **Advantages**: Lightweight, fast processing
- **Disadvantages**: Lower accuracy compared to DeepFace

### FER Analyzer

Uses the Facial Expression Recognition (FER) library.

- **Models**: Pre-trained deep learning models
- **Emotions**: angry, disgust, fear, happy, sad, surprise, neutral
- **Advantages**: Specialized for facial expression recognition
- **Disadvantages**: Additional dependency

## Configuration

The emotion detection service can be configured through the following environment variables:

```bash
# Enable/disable emotion detection
EMOTION_DETECTION_ENABLED=true

# Default analyzer to use (deepface, opencv, fer)\EMOTION_DETECTION_DEFAULT_ANALYZER=deepface

# DeepFace model configuration
DEEPFACE_MODEL=VGG-Face
DEEPFACE_DETECTOR_BACKEND=opencv
DEEPFACE_DISTANCE_METRIC=cosine

# Performance settings
EMOTION_DETECTION_TIMEOUT=30
EMOTION_DETECTION_MAX_CONCURRENT_REQUESTS=5
```

## Usage

### Basic Usage

```python
from services.emotion_detection import EmotionDetectionService

# Initialize the service
emotion_service = EmotionDetectionService()

# Detect emotions from an image
with open("meal_photo.jpg", "rb") as f:
    image_data = f.read()

result = await emotion_service.detect_emotions(image_data)
print(f"Detected emotions: {result['emotions']}")
print(f"Dominant emotion: {result['dominant_emotion']}")
```

### Using a Specific Analyzer

```python
from services.emotion_detection import EmotionDetectionService
from services.emotion_detection.emotion_analyzers import DeepFaceAnalyzer

# Initialize with a specific analyzer
analyzer = DeepFaceAnalyzer()
emotion_service = EmotionDetectionService(analyzer=analyzer)

# Detect emotions
result = await emotion_service.detect_emotions(image_data)
```

### Integration with Meal Analysis

The emotion detection service is integrated into the composite meal service:

```python
from services.composite_meal_service import CompositeMealService

meal_service = CompositeMealService()

# Analyze a meal with emotion detection
result = await meal_service.analyze_meal_image(image_path)

# Access emotion detection results
if "emotion_detection" in result:
    emotions = result["emotion_detection"]["emotions"]
    dominant_emotion = result["emotion_detection"]["dominant_emotion"]
```

## API Endpoints

### Detect Emotions

```http
POST /api/emotion-detection/detect
Content-Type: multipart/form-data

# Request body:
image: [file]  # Image file to analyze
```

**Response:**

```json
{
  "success": true,
  "data": {
    "emotions": {
      "happy": 0.75,
      "neutral": 0.15,
      "sad": 0.05,
      "angry": 0.02,
      "fear": 0.01,
      "disgust": 0.01,
      "surprise": 0.01
    },
    "dominant_emotion": "happy",
    "confidence": 0.75,
    "face_detected": true,
    "processing_time_ms": 1250
  }
}
```

### Get Supported Analyzers

```http
GET /api/emotion-detection/analyzers
```

**Response:**

```json
{
  "success": true,
  "data": {
    "analyzers": [
      {
        "name": "deepface",
        "display_name": "DeepFace",
        "description": "High-accuracy emotion detection using deep learning",
        "enabled": true
      },
      {
        "name": "opencv",
        "display_name": "OpenCV",
        "description": "Lightweight emotion detection using OpenCV",
        "enabled": true
      },
      {
        "name": "fer",
        "display_name": "FER",
        "description": "Facial Expression Recognition library",
        "enabled": false
      }
    ]
  }
}
```

## Testing

### Running Tests

To run all emotion detection tests:

```bash
python backend/tests/run_emotion_detection_tests.py
```

To run specific test types:

```bash
# Unit tests only
python backend/tests/run_emotion_detection_tests.py --unit-only

# Integration tests only
python backend/tests/run_emotion_detection_tests.py --integration-only

# Performance tests only
python backend/tests/run_emotion_detection_tests.py --performance-only

# Verbose output
python backend/tests/run_emotion_detection_tests.py --verbose
```

### Test Coverage

The test suite includes:

1. **Unit Tests** (`tests/unit/`)
   - Test individual analyzer implementations
   - Test the main emotion detection service
   - Test utility functions

2. **Integration Tests** (`tests/integration/`)
   - Test API endpoints
   - Test integration with the meal analysis pipeline
   - Test error handling

3. **Performance Tests** (`tests/performance/`)
   - Test processing speed
   - Test memory usage
   - Test concurrent request handling

## Performance Considerations

1. **Model Loading**: Models are loaded on-demand and cached for subsequent requests
2. **Concurrent Processing**: The service supports concurrent processing with a configurable limit
3. **Timeout Handling**: Requests are timed out after a configurable duration to prevent hanging
4. **Memory Management**: Images are processed in memory-efficient ways to minimize memory usage

## Troubleshooting

### Common Issues

1. **TensorFlow Import Error**: Ensure TensorFlow is installed with the correct version for your system
2. **CUDA Errors**: If using GPU, ensure CUDA and cuDNN are properly installed
3. **Face Not Detected**: Ensure images contain clear, well-lit faces
4. **Slow Processing**: Consider using a lighter analyzer or reducing image resolution

### Debug Mode

Enable debug mode for more detailed logging:

```python
import logging
logging.getLogger("services.emotion_detection").setLevel(logging.DEBUG)
```

## Future Enhancements

1. **Additional Analyzers**: Support for more emotion detection libraries
2. **Custom Models**: Support for custom-trained models
3. **Video Analysis**: Emotion detection from video streams
4. **Real-time Processing**: Real-time emotion detection during video capture
5. **Emotion Trends**: Track emotion trends over time for each user

## Dependencies

- TensorFlow (for DeepFace)
- OpenCV
- DeepFace
- Pillow
- NumPy
- FastAPI (for API endpoints)

## License

This service is part of the KawKawTrack application and follows the same license terms.