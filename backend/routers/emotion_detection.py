from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from typing import Dict, Any, Optional
import logging
import time
import io
import base64
from PIL import Image

from services.ai_ml.emotion_detection.service import EmotionDetectionService
from services.auth.dependencies import get_current_user
from models import User

# Configure logging
logger = logging.getLogger(__name__)

# Create router
router = APIRouter(prefix="/emotion-detection", tags=["emotion-detection"])

# Initialize service
emotion_service = EmotionDetectionService()


@router.post("/analyze", response_model=Dict[str, Any])
async def analyze_emotion(
    image: UploadFile = File(...),
    analyzer_type: Optional[str] = None,
    user: User = Depends(get_current_user)
):
    """
    Analyze emotions from an uploaded image.
    
    Args:
        image: The image file to analyze
        analyzer_type: Optional specific analyzer to use (e.g., 'fer', 'deepface')
        user: Current authenticated user
    
    Returns:
        Dictionary containing emotion analysis results
    """
    try:
        # Validate image file
        if not image.content_type.startswith('image/'):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File must be an image"
            )
        
        # Read and process image
        image_data = await image.read()
        
        # Convert to PIL Image for validation
        try:
            pil_image = Image.open(io.BytesIO(image_data))
            # Convert to RGB if needed
            if pil_image.mode != 'RGB':
                pil_image = pil_image.convert('RGB')
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid image format: {str(e)}"
            )
        
        # Analyze emotions
        start_time = time.time()
        result = await emotion_service.analyze_emotion(
            image_data=image_data,
            analyzer_type=analyzer_type
        )
        analysis_time = time.time() - start_time
        
        # Add metadata
        result['metadata'] = {
            'analysis_time': analysis_time,
            'image_size': f"{pil_image.width}x{pil_image.height}",
            'analyzer_used': analyzer_type or 'default'
        }
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing emotion: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to analyze emotions: {str(e)}"
        )


@router.post("/analyze-base64", response_model=Dict[str, Any])
async def analyze_emotion_base64(
    image_data: Dict[str, str],
    analyzer_type: Optional[str] = None,
    user: User = Depends(get_current_user)
):
    """
    Analyze emotions from a base64 encoded image.
    
    Args:
        image_data: Dictionary containing base64 encoded image data
        analyzer_type: Optional specific analyzer to use
        user: Current authenticated user
    
    Returns:
        Dictionary containing emotion analysis results
    """
    try:
        # Extract base64 data
        if 'image' not in image_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Missing 'image' field in request data"
            )
        
        base64_string = image_data['image']
        
        # Remove data URL prefix if present
        if 'base64,' in base64_string:
            base64_string = base64_string.split('base64,')[1]
        
        # Decode base64 to bytes
        try:
            image_bytes = base64.b64decode(base64_string)
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid base64 image data: {str(e)}"
            )
        
        # Convert to PIL Image for validation
        try:
            pil_image = Image.open(io.BytesIO(image_bytes))
            # Convert to RGB if needed
            if pil_image.mode != 'RGB':
                pil_image = pil_image.convert('RGB')
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid image format: {str(e)}"
            )
        
        # Analyze emotions
        start_time = time.time()
        result = await emotion_service.analyze_emotion(
            image_data=image_bytes,
            analyzer_type=analyzer_type
        )
        analysis_time = time.time() - start_time
        
        # Add metadata
        result['metadata'] = {
            'analysis_time': analysis_time,
            'image_size': f"{pil_image.width}x{pil_image.height}",
            'analyzer_used': analyzer_type or 'default'
        }
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing emotion from base64: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to analyze emotions: {str(e)}"
        )


@router.get("/analyzers", response_model=Dict[str, Any])
async def get_available_analyzers(user: User = Depends(get_current_user)):
    """
    Get information about available emotion analyzers.
    
    Args:
        user: Current authenticated user
    
    Returns:
        Dictionary containing information about available analyzers
    """
    try:
        return await emotion_service.get_available_analyzers()
    except Exception as e:
        logger.error(f"Error getting analyzers: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get analyzers: {str(e)}"
        )


@router.post("/test-analyzers", response_model=Dict[str, Any])
async def test_analyzers(user: User = Depends(get_current_user)):
    """
    Test all available emotion analyzers.
    
    Args:
        user: Current authenticated user
    
    Returns:
        Dictionary containing test results for all analyzers
    """
    try:
        return await emotion_service.test_analyzers()
    except Exception as e:
        logger.error(f"Error testing analyzers: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to test analyzers: {str(e)}"
        )


@router.get("/health", response_model=Dict[str, Any])
async def health_check():
    """
    Health check endpoint for emotion detection service.
    
    Returns:
        Dictionary containing service health status
    """
    try:
        # Check if service is initialized
        is_initialized = emotion_service.is_initialized
        
        # Get available analyzers
        analyzers = await emotion_service.get_available_analyzers()
        
        return {
            'status': 'healthy' if is_initialized else 'unhealthy',
            'initialized': is_initialized,
            'available_analyzers': analyzers.get('available_analyzers', []),
            'active_analyzer': analyzers.get('active_analyzer')
        }
    except Exception as e:
        logger.error(f"Error in health check: {e}")
        return {
            'status': 'unhealthy',
            'error': str(e)
        }
