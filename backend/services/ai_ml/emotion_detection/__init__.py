"""
Emotion Detection Module
Provides modular emotion detection capabilities with multiple analysis engines
"""

from .service import EmotionDetectionService
from .constants import EMOTIONS, EMOTION_MAPPINGS, EMOTION_RECOMMENDATIONS
from .image_utils import (
    pil_image_from_base64,
    validate_image,
    preprocess_image_for_analysis,
    resize_image_if_needed
)
from .analysis_engines import DeepFaceAnalyzer, CustomModelAnalyzer, FallbackAnalyzer

__all__ = [
    'EmotionDetectionService',
    'EMOTIONS',
    'EMOTION_MAPPINGS', 
    'EMOTION_RECOMMENDATIONS',
    'pil_image_from_base64',
    'validate_image',
    'preprocess_image_for_analysis',
    'resize_image_if_needed',
    'DeepFaceAnalyzer',
    'CustomModelAnalyzer',
    'FallbackAnalyzer'
]

__version__ = '1.0.0'
__author__ = 'KKT Development Team'
__description__ = 'Modular emotion detection service with multiple analysis engines'