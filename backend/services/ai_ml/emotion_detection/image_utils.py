"""
Image Processing Utilities for Emotion Detection
Handles image validation, conversion, and preprocessing
"""

import base64
import io
import logging
from typing import Optional
import numpy as np
from PIL import Image
import cv2

logger = logging.getLogger(__name__)


def pil_image_from_base64(data_url: str) -> Image.Image:
    """
    Convert base64 data URL to PIL Image
    
    Args:
        data_url: Base64 encoded image data URL
        
    Returns:
        PIL Image object
        
    Raises:
        ValueError: If image data is invalid
    """
    try:
        # Handle data URL format (data:image/jpeg;base64,...)
        if data_url.startswith('data:'):
            header, data = data_url.split(',', 1)
        else:
            data = data_url
        
        # Decode base64 data
        image_data = base64.b64decode(data)
        
        # Create PIL Image
        image = Image.open(io.BytesIO(image_data))
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
            
        return image
        
    except Exception as e:
        logger.error(f"Failed to decode base64 image: {e}")
        raise ValueError(f"Invalid image data: {e}")


def validate_image(image: Image.Image) -> bool:
    """
    Validate image for emotion detection processing
    
    Args:
        image: PIL Image to validate
        
    Returns:
        True if image is valid, False otherwise
    """
    try:
        # Check if image exists and has valid dimensions
        if not image or image.size[0] == 0 or image.size[1] == 0:
            logger.warning("Image has invalid dimensions")
            return False
            
        # Check minimum size requirements
        min_size = 48  # Minimum size for face detection
        if image.size[0] < min_size or image.size[1] < min_size:
            logger.warning(f"Image too small: {image.size}. Minimum size: {min_size}x{min_size}")
            return False
            
        return True
        
    except Exception as e:
        logger.error(f"Image validation failed: {e}")
        return False


def preprocess_image_for_analysis(image: Image.Image) -> np.ndarray:
    """
    Preprocess PIL Image for emotion analysis
    
    Args:
        image: PIL Image to preprocess
        
    Returns:
        Preprocessed image as numpy array
    """
    try:
        # Convert PIL to numpy array
        image_array = np.array(image)
        
        # Convert RGB to BGR for OpenCV compatibility
        if len(image_array.shape) == 3 and image_array.shape[2] == 3:
            image_array = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)
            
        return image_array
        
    except Exception as e:
        logger.error(f"Image preprocessing failed: {e}")
        raise ValueError(f"Failed to preprocess image: {e}")


def resize_image_if_needed(image: Image.Image, max_size: int = 1024) -> Image.Image:
    """
    Resize image if it's too large while maintaining aspect ratio
    
    Args:
        image: PIL Image to resize
        max_size: Maximum dimension size
        
    Returns:
        Resized PIL Image
    """
    try:
        width, height = image.size
        
        # Check if resizing is needed
        if width <= max_size and height <= max_size:
            return image
            
        # Calculate new dimensions maintaining aspect ratio
        if width > height:
            new_width = max_size
            new_height = int((height * max_size) / width)
        else:
            new_height = max_size
            new_width = int((width * max_size) / height)
            
        # Resize image
        resized_image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        logger.info(f"Resized image from {width}x{height} to {new_width}x{new_height}")
        
        return resized_image
        
    except Exception as e:
        logger.error(f"Image resizing failed: {e}")
        return image  # Return original if resizing fails