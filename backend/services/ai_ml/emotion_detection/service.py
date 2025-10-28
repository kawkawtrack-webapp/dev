"""
Emotion Detection Service
Main service class that orchestrates emotion detection using various analysis engines
"""

import logging
import time
from typing import Dict, Any, Optional, List
from PIL import Image
import numpy as np

from .constants import EMOTIONS, EMOTION_MAPPINGS, EMOTION_RECOMMENDATIONS
from .image_utils import (
    pil_image_from_base64,
    validate_image,
    preprocess_image_for_analysis,
    resize_image_if_needed
)
from .analysis_engines import DeepFaceAnalyzer, CustomModelAnalyzer, FallbackAnalyzer

logger = logging.getLogger(__name__)


class EmotionDetectionService:
    """
    Main emotion detection service that coordinates different analysis engines
    and provides a unified interface for emotion detection
    """
    
    def __init__(self):
        """Initialize the emotion detection service with available analyzers"""
        self.analyzers = self._initialize_analyzers()
        self.preferred_order = ['deepface', 'custom_model', 'fallback_heuristic']
        
        logger.info(f"EmotionDetectionService initialized with {len(self.analyzers)} analyzers")
        for name, analyzer in self.analyzers.items():
            status = "available" if analyzer.is_available else "unavailable"
            logger.info(f"  - {name}: {status}")
    
    def _initialize_analyzers(self) -> Dict[str, Any]:
        """Initialize all available emotion analysis engines"""
        analyzers = {}
        
        # Initialize DeepFace analyzer
        try:
            deepface_analyzer = DeepFaceAnalyzer()
            analyzers['deepface'] = deepface_analyzer
        except Exception as e:
            logger.warning(f"Failed to initialize DeepFace analyzer: {e}")
        
        # Initialize custom model analyzer
        try:
            custom_analyzer = CustomModelAnalyzer()
            analyzers['custom_model'] = custom_analyzer
        except Exception as e:
            logger.warning(f"Failed to initialize custom model analyzer: {e}")
        
        # Initialize fallback analyzer (always available)
        try:
            fallback_analyzer = FallbackAnalyzer()
            analyzers['fallback_heuristic'] = fallback_analyzer
        except Exception as e:
            logger.error(f"Failed to initialize fallback analyzer: {e}")
        
        return analyzers
    
    def get_available_analyzers(self) -> List[str]:
        """Get list of available analyzer names"""
        return [name for name, analyzer in self.analyzers.items() if analyzer.is_available]
    
    def analyze_emotion_from_base64(self, image_data: str, preferred_method: Optional[str] = None) -> Dict[str, Any]:
        """
        Analyze emotion from base64 encoded image
        
        Args:
            image_data: Base64 encoded image string
            preferred_method: Preferred analysis method ('deepface', 'custom_model', 'fallback_heuristic')
            
        Returns:
            Dictionary containing emotion analysis results
        """
        try:
            start_time = time.time()
            
            # Convert base64 to PIL Image
            pil_image = pil_image_from_base64(image_data)
            
            # Validate image
            if not validate_image(pil_image):
                return {
                    'success': False,
                    'error': 'Invalid image format or corrupted image',
                    'processing_time': time.time() - start_time
                }
            
            # Preprocess image
            processed_image = preprocess_image_for_analysis(pil_image)
            
            # Analyze emotion
            result = self.analyze_emotion(processed_image, preferred_method)
            
            # Add total processing time
            result['total_processing_time'] = time.time() - start_time
            
            return result
            
        except Exception as e:
            logger.error(f"Error in analyze_emotion_from_base64: {e}")
            return {
                'success': False,
                'error': f'Failed to process image: {str(e)}',
                'processing_time': time.time() - start_time if 'start_time' in locals() else 0
            }
    
    def analyze_emotion(self, image: np.ndarray, preferred_method: Optional[str] = None) -> Dict[str, Any]:
        """
        Analyze emotion from preprocessed image array
        
        Args:
            image: Preprocessed image as numpy array
            preferred_method: Preferred analysis method
            
        Returns:
            Dictionary containing emotion analysis results
        """
        try:
            # Determine analysis order
            analysis_order = self._get_analysis_order(preferred_method)
            
            # Try each analyzer in order
            for method_name in analysis_order:
                if method_name not in self.analyzers:
                    continue
                    
                analyzer = self.analyzers[method_name]
                if not analyzer.is_available:
                    logger.debug(f"Skipping {method_name} - not available")
                    continue
                
                logger.debug(f"Attempting emotion analysis with {method_name}")
                
                try:
                    result = analyzer.analyze(image)
                    
                    if result.get('success', False):
                        # Normalize emotion name and add recommendations
                        normalized_result = self._normalize_result(result)
                        logger.info(f"Emotion analysis successful with {method_name}: {normalized_result['dominant_emotion']}")
                        return normalized_result
                    else:
                        logger.warning(f"{method_name} analysis failed: {result.get('error', 'Unknown error')}")
                        
                except Exception as e:
                    logger.error(f"Error with {method_name} analyzer: {e}")
                    continue
            
            # If all methods failed
            return {
                'success': False,
                'error': 'All emotion analysis methods failed',
                'attempted_methods': analysis_order
            }
            
        except Exception as e:
            logger.error(f"Error in analyze_emotion: {e}")
            return {
                'success': False,
                'error': f'Emotion analysis failed: {str(e)}'
            }
    
    def _get_analysis_order(self, preferred_method: Optional[str] = None) -> List[str]:
        """Get the order of analysis methods to try"""
        if preferred_method and preferred_method in self.analyzers:
            # Put preferred method first, then others
            order = [preferred_method]
            order.extend([method for method in self.preferred_order if method != preferred_method])
            return order
        else:
            return self.preferred_order.copy()
    
    def _normalize_result(self, result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Normalize analysis result and add recommendations
        
        Args:
            result: Raw analysis result from an analyzer
            
        Returns:
            Normalized result with recommendations
        """
        try:
            # Normalize emotion name
            dominant_emotion = result.get('dominant_emotion', 'neutral').lower()
            normalized_emotion = EMOTION_MAPPINGS.get(dominant_emotion, dominant_emotion)
            
            # Ensure normalized emotion is in our supported list
            if normalized_emotion not in EMOTIONS:
                logger.warning(f"Unknown emotion '{normalized_emotion}', defaulting to 'neutral'")
                normalized_emotion = 'neutral'
            
            # Get recommendations
            recommendations = self.get_recommendations(normalized_emotion)
            
            # Build normalized result
            normalized_result = {
                'success': True,
                'dominant_emotion': normalized_emotion,
                'confidence': result.get('confidence', 0.0),
                'method': result.get('method', 'unknown'),
                'recommendations': recommendations,
                'processing_time': result.get('processing_time', 0.0)
            }
            
            # Include all emotions if available
            if 'all_emotions' in result:
                normalized_result['all_emotions'] = result['all_emotions']
            
            # Include any additional metadata
            for key in ['note', 'model_version', 'preprocessing_info']:
                if key in result:
                    normalized_result[key] = result[key]
            
            return normalized_result
            
        except Exception as e:
            logger.error(f"Error normalizing result: {e}")
            return result  # Return original result if normalization fails
    
    def get_recommendations(self, emotion: str) -> Dict[str, Any]:
        """
        Get recommendations for a specific emotion
        
        Args:
            emotion: Detected emotion name
            
        Returns:
            Dictionary containing recommendations
        """
        try:
            emotion = emotion.lower()
            
            if emotion not in EMOTION_RECOMMENDATIONS:
                logger.warning(f"No recommendations found for emotion: {emotion}")
                return EMOTION_RECOMMENDATIONS.get('neutral', {})
            
            return EMOTION_RECOMMENDATIONS[emotion].copy()
            
        except Exception as e:
            logger.error(f"Error getting recommendations for {emotion}: {e}")
            return {}
    
    def get_service_status(self) -> Dict[str, Any]:
        """
        Get the current status of the emotion detection service
        
        Returns:
            Dictionary containing service status information
        """
        try:
            available_analyzers = self.get_available_analyzers()
            
            return {
                'service_name': 'EmotionDetectionService',
                'status': 'operational' if available_analyzers else 'degraded',
                'available_analyzers': available_analyzers,
                'total_analyzers': len(self.analyzers),
                'supported_emotions': EMOTIONS.copy(),
                'preferred_order': self.preferred_order.copy()
            }
            
        except Exception as e:
            logger.error(f"Error getting service status: {e}")
            return {
                'service_name': 'EmotionDetectionService',
                'status': 'error',
                'error': str(e)
            }
    
    def test_analyzers(self) -> Dict[str, Any]:
        """
        Test all available analyzers with a sample image
        
        Returns:
            Dictionary containing test results for each analyzer
        """
        try:
            # Create a simple test image (100x100 gray image)
            test_image = np.ones((100, 100, 3), dtype=np.uint8) * 128
            
            test_results = {}
            
            for name, analyzer in self.analyzers.items():
                if not analyzer.is_available:
                    test_results[name] = {
                        'status': 'unavailable',
                        'reason': 'Analyzer not available'
                    }
                    continue
                
                try:
                    start_time = time.time()
                    result = analyzer.analyze(test_image)
                    test_time = time.time() - start_time
                    
                    test_results[name] = {
                        'status': 'success' if result.get('success') else 'failed',
                        'test_time': test_time,
                        'result': result
                    }
                    
                except Exception as e:
                    test_results[name] = {
                        'status': 'error',
                        'error': str(e)
                    }
            
            return {
                'test_completed': True,
                'results': test_results,
                'summary': {
                    'total_tested': len(test_results),
                    'successful': len([r for r in test_results.values() if r.get('status') == 'success']),
                    'failed': len([r for r in test_results.values() if r.get('status') in ['failed', 'error']])
                }
            }
            
        except Exception as e:
            logger.error(f"Error testing analyzers: {e}")
            return {
                'test_completed': False,
                'error': str(e)
            }