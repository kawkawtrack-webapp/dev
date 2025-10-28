"""
Emotion Analysis Engines
Contains different emotion detection methods: DeepFace, Custom Model, and Fallback
"""

import logging
import random
import time
from typing import Dict, Any, Optional
import numpy as np
import os
from .constants import EMOTIONS, MODEL_PATH, MODEL_SETTINGS

logger = logging.getLogger(__name__)


class DeepFaceAnalyzer:
    """DeepFace-based emotion analysis engine"""
    
    def __init__(self):
        self.is_available = self._check_availability()
    
    def _check_availability(self) -> bool:
        """Check if DeepFace is available and working"""
        try:
            import deepface
            # Test with a simple operation
            return True
        except ImportError:
            logger.warning("DeepFace not available - install with: pip install deepface")
            return False
        except Exception as e:
            logger.warning(f"DeepFace initialization failed: {e}")
            return False
    
    def analyze(self, image: np.ndarray) -> Dict[str, Any]:
        """
        Analyze emotion using DeepFace
        
        Args:
            image: Image as numpy array
            
        Returns:
            Analysis result with emotion predictions
        """
        if not self.is_available:
            raise RuntimeError("DeepFace analyzer not available")
            
        try:
            import deepface
            from deepface import DeepFace
            
            # Analyze emotion with DeepFace
            result = DeepFace.analyze(
                img_path=image,
                actions=['emotion'],
                enforce_detection=False,
                silent=True
            )
            
            # Extract emotion data
            if isinstance(result, list):
                emotion_data = result[0]['emotion']
            else:
                emotion_data = result['emotion']
            
            # Find dominant emotion
            dominant_emotion = max(emotion_data, key=emotion_data.get)
            confidence = emotion_data[dominant_emotion] / 100.0  # Convert to 0-1 scale
            
            return {
                'success': True,
                'method': 'deepface',
                'dominant_emotion': dominant_emotion.lower(),
                'confidence': confidence,
                'all_emotions': {k.lower(): v/100.0 for k, v in emotion_data.items()},
                'processing_time': 0.0  # DeepFace doesn't provide timing
            }
            
        except Exception as e:
            logger.error(f"DeepFace analysis failed: {e}")
            return {
                'success': False,
                'method': 'deepface',
                'error': str(e)
            }


class CustomModelAnalyzer:
    """Custom model-based emotion analysis engine"""
    
    def __init__(self):
        self.model = self._load_model()
        self.is_available = self.model is not None
    
    def _load_model(self):
        """Load custom emotion detection model"""
        try:
            from tensorflow import keras
            model_path = os.path.join(os.path.dirname(__file__), "..", "..", "..", MODEL_PATH)
            if os.path.exists(model_path):
                return keras.models.load_model(model_path)
            else:
                logger.warning(f"Custom model not found at: {model_path}")
                return None
        except ImportError:
            logger.warning("TensorFlow not available. Custom model analyzer disabled.")
            return None
        except Exception as e:
            logger.error(f"Failed to load custom model: {e}")
            return None

    def analyze(self, image: np.ndarray) -> Dict[str, Any]:
        """
        Analyze emotion using custom model
        
        Args:
            image: Image as numpy array
            
        Returns:
            Analysis result with emotion predictions
        """
        if not self.is_available:
            raise RuntimeError("Custom model analyzer not available")
            
        try:
            start_time = time.time()
            
            img_size = MODEL_SETTINGS["img_size"]
            
            # Preprocess the image for the model
            from PIL import Image
            img = Image.fromarray(image).convert('L') # Convert to grayscale
            img = img.resize((img_size, img_size), Image.Resampling.LANCZOS)
            img_array = np.array(img)
            img_array = np.expand_dims(img_array, axis=0) # Add batch dimension
            img_array = np.expand_dims(img_array, axis=-1) # Add channel dimension
            img_array = img_array / 255.0 # Normalize

            # Run inference
            predictions = self.model.predict(img_array)[0]
            emotion_scores = {emotion: float(score) for emotion, score in zip(EMOTIONS, predictions)}
            
            dominant_emotion = max(emotion_scores, key=emotion_scores.get)
            confidence = emotion_scores[dominant_emotion]
            
            processing_time = time.time() - start_time
            
            return {
                'success': True,
                'method': 'custom_model',
                'dominant_emotion': dominant_emotion,
                'confidence': confidence,
                'all_emotions': emotion_scores,
                'processing_time': processing_time
            }
            
        except Exception as e:
            logger.error(f"Custom model analysis failed: {e}")
            return {
                'success': False,
                'method': 'custom_model',
                'error': str(e)
            }


class FallbackAnalyzer:
    """Fallback emotion analysis using heuristics"""
    
    def __init__(self):
        self.is_available = True  # Always available
    
    def analyze(self, image: np.ndarray) -> Dict[str, Any]:
        """
        Analyze emotion using fallback heuristics
        
        Args:
            image: Image as numpy array
            
        Returns:
            Analysis result with emotion predictions
        """
        try:
            start_time = time.time()
            
            # Simple heuristic-based emotion detection
            # This is a placeholder implementation
            height, width = image.shape[:2]
            
            # Use image properties to make educated guesses
            brightness = np.mean(image) if len(image.shape) == 3 else np.mean(image)
            
            # Heuristic rules based on image properties
            if brightness > 150:
                # Bright images tend to be associated with positive emotions
                emotion_weights = {
                    'happiness': 0.4,
                    'surprise': 0.2,
                    'neutral': 0.3,
                    'sadness': 0.05,
                    'anger': 0.02,
                    'disgust': 0.01,
                    'fear': 0.01,
                    'contempt': 0.01
                }
            elif brightness < 100:
                # Dark images might indicate negative emotions
                emotion_weights = {
                    'sadness': 0.3,
                    'neutral': 0.25,
                    'anger': 0.15,
                    'fear': 0.1,
                    'contempt': 0.1,
                    'disgust': 0.05,
                    'happiness': 0.03,
                    'surprise': 0.02
                }
            else:
                # Medium brightness - neutral emotions more likely
                emotion_weights = {
                    'neutral': 0.4,
                    'happiness': 0.2,
                    'sadness': 0.15,
                    'surprise': 0.1,
                    'anger': 0.05,
                    'fear': 0.04,
                    'contempt': 0.03,
                    'disgust': 0.03
                }
            
            # Add some randomness to make it less predictable
            for emotion in emotion_weights:
                emotion_weights[emotion] *= random.uniform(0.8, 1.2)
            
            # Normalize weights
            total_weight = sum(emotion_weights.values())
            emotion_scores = {k: v/total_weight for k, v in emotion_weights.items()}
            
            dominant_emotion = max(emotion_scores, key=emotion_scores.get)
            confidence = emotion_scores[dominant_emotion]
            
            processing_time = time.time() - start_time
            
            return {
                'success': True,
                'method': 'fallback_heuristic',
                'dominant_emotion': dominant_emotion,
                'confidence': confidence,
                'all_emotions': emotion_scores,
                'processing_time': processing_time,
                'note': 'Using fallback heuristic analysis'
            }
            
        except Exception as e:
            logger.error(f"Fallback analysis failed: {e}")
            return {
                'success': False,
                'method': 'fallback_heuristic',
                'error': str(e)
            }