import os
import logging
from typing import Dict, List, Optional
import base64
from io import BytesIO
from PIL import Image
import google.generativeai as genai
from google.generativeai.types import HarmCategory, HarmBlockThreshold
from config import GOOGLE_API_KEY

# Configure logging
logger = logging.getLogger(__name__)

class EmotionService:
    """
    Service for analyzing emotions from meal images using Google's Generative AI.
    """
    
    def __init__(self):
        """Initialize the emotion service with Google Generative AI."""
        try:
            # Configure Google Generative AI
            genai.configure(api_key=GOOGLE_API_KEY)
            
            # Initialize the model with safety settings
            self.model = genai.GenerativeModel(
                model_name="gemini-pro-vision",
                safety_settings={
                    HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                    HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                }
            )
            logger.info("EmotionService initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize EmotionService: {str(e)}")
            raise
    
    def _prepare_image(self, image_data: bytes) -> Image.Image:
        """
        Prepare image for analysis.
        
        Args:
            image_data: Raw image data in bytes
            
        Returns:
            PIL Image object
        """
        try:
            # Convert bytes to PIL Image
            image = Image.open(BytesIO(image_data))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
                
            return image
        except Exception as e:
            logger.error(f"Error preparing image: {str(e)}")
            raise
    
    async def analyze_emotion(self, image_data: bytes) -> Dict[str, float]:
        """
        Analyze emotions from a meal image.
        
        Args:
            image_data: Raw image data in bytes
            
        Returns:
            Dictionary with emotion scores (0.0-1.0)
        """
        try:
            # Prepare the image
            image = self._prepare_image(image_data)
            
            # Create the prompt for emotion analysis
            prompt = """
            Analyze the emotional state of the person in this meal image. 
            Focus on facial expressions, body language, and overall mood.
            
            Return a JSON object with the following emotions and their scores (0.0-1.0):
            {
                "happiness": 0.0,
                "sadness": 0.0,
                "anger": 0.0,
                "surprise": 0.0,
                "disgust": 0.0,
                "fear": 0.0,
                "neutral": 0.0
            }
            
            Only return the JSON object, no additional text.
            """
            
            # Generate content with the image and prompt
            response = self.model.generate_content([prompt, image])
            
            # Extract the text response
            response_text = response.text
            
            # Parse the JSON response
            import json
            emotion_scores = json.loads(response_text)
            
            # Validate the response
            required_emotions = ["happiness", "sadness", "anger", "surprise", "disgust", "fear", "neutral"]
            for emotion in required_emotions:
                if emotion not in emotion_scores:
                    emotion_scores[emotion] = 0.0
                # Ensure scores are within valid range
                emotion_scores[emotion] = max(0.0, min(1.0, float(emotion_scores[emotion])))
            
            logger.info(f"Emotion analysis completed successfully")
            return emotion_scores
            
        except Exception as e:
            logger.error(f"Error analyzing emotion: {str(e)}")
            # Return default neutral emotion scores on error
            return {
                "happiness": 0.0,
                "sadness": 0.0,
                "anger": 0.0,
                "surprise": 0.0,
                "disgust": 0.0,
                "fear": 0.0,
                "neutral": 1.0
            }
    
    async def get_dominant_emotion(self, image_data: bytes) -> str:
        """
        Get the dominant emotion from a meal image.
        
        Args:
            image_data: Raw image data in bytes
            
        Returns:
            String representing the dominant emotion
        """
        try:
            emotion_scores = await self.analyze_emotion(image_data)
            
            # Find the emotion with the highest score
            dominant_emotion = max(emotion_scores.items(), key=lambda x: x[1])
            
            return dominant_emotion[0]
            
        except Exception as e:
            logger.error(f"Error getting dominant emotion: {str(e)}")
            return "neutral"
    
    async def get_emotion_summary(self, image_data: bytes) -> str:
        """
        Get a textual summary of the emotions detected in the meal image.
        
        Args:
            image_data: Raw image data in bytes
            
        Returns:
            String summary of the emotions
        """
        try:
            emotion_scores = await self.analyze_emotion(image_data)
            dominant_emotion = await self.get_dominant_emotion(image_data)
            
            # Create a summary based on the dominant emotion and scores
            if dominant_emotion == "happiness" and emotion_scores["happiness"] > 0.7:
                return "The person appears very happy and joyful while enjoying their meal."
            elif dominant_emotion == "happiness":
                return "The person seems to be in a good mood while eating."
            elif dominant_emotion == "sadness":
                return "The person appears to be feeling down or sad during their meal."
            elif dominant_emotion == "anger":
                return "The person seems to be feeling angry or frustrated."
            elif dominant_emotion == "surprise":
                return "The person looks surprised by something, possibly the food itself."
            elif dominant_emotion == "disgust":
                return "The person appears to be disgusted by the food."
            elif dominant_emotion == "fear":
                return "The person seems to be feeling fearful or anxious."
            else:
                return "The person appears to have a neutral expression while eating."
                
        except Exception as e:
            logger.error(f"Error getting emotion summary: {str(e)}")
            return "Unable to determine the emotional state from the image."

# Create a singleton instance
emotion_service = EmotionService()
