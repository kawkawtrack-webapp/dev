"""
FastAPI router for emotion detection endpoints
"""

from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Optional, Dict, Any
import base64
import io
from PIL import Image
import logging

from services.emotion_detection_service import analyze_emotion_from_image, get_emotion_recommendations

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/emotion", tags=["emotion-detection"])


class EmotionAnalysisRequest(BaseModel):
    image_data: str  # Base64 encoded image
    

class EmotionAnalysisResponse(BaseModel):
    success: bool
    analysis: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None
    timestamp: Optional[int] = None
    error: Optional[str] = None


class EmotionRecommendationsResponse(BaseModel):
    emotion_id: str
    recommendations: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


@router.post("/analyze", response_model=EmotionAnalysisResponse)
async def analyze_emotion(request: EmotionAnalysisRequest):
    """
    Analyze emotion from base64 encoded image data.
    
    Args:
        request: Contains base64 encoded image data
        
    Returns:
        Emotion analysis results with confidence scores and recommendations
    """
    try:
        if not request.image_data:
            raise HTTPException(status_code=400, detail="Image data is required")
        
        # Analyze emotion
        result = analyze_emotion_from_image(request.image_data)
        
        if not result.get('success'):
            raise HTTPException(
                status_code=400, 
                detail=result.get('error', 'Emotion analysis failed')
            )
        
        return EmotionAnalysisResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Emotion analysis endpoint error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error during emotion analysis")


@router.post("/analyze-file")
async def analyze_emotion_from_file(file: UploadFile = File(...)):
    """
    Analyze emotion from uploaded image file.
    
    Args:
        file: Uploaded image file
        
    Returns:
        Emotion analysis results
    """
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read and convert file to base64
        contents = await file.read()
        
        # Convert to PIL Image to validate
        try:
            image = Image.open(io.BytesIO(contents))
            image.verify()  # Verify it's a valid image
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid image file")
        
        # Convert to base64
        base64_data = base64.b64encode(contents).decode('utf-8')
        image_data = f"data:{file.content_type};base64,{base64_data}"
        
        # Analyze emotion
        result = analyze_emotion_from_image(image_data)
        
        if not result.get('success'):
            raise HTTPException(
                status_code=400, 
                detail=result.get('error', 'Emotion analysis failed')
            )
        
        return EmotionAnalysisResponse(**result)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"File emotion analysis endpoint error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error during file analysis")


@router.get("/recommendations/{emotion_id}", response_model=EmotionRecommendationsResponse)
async def get_recommendations(emotion_id: str):
    """
    Get personalized recommendations for a specific emotion.
    
    Args:
        emotion_id: The emotion identifier (e.g., 'happy', 'sad', 'angry')
        
    Returns:
        Personalized recommendations for the emotion
    """
    try:
        recommendations = get_emotion_recommendations(emotion_id)
        
        if recommendations is None:
            raise HTTPException(
                status_code=404, 
                detail=f"No recommendations found for emotion: {emotion_id}"
            )
        
        return EmotionRecommendationsResponse(
            emotion_id=emotion_id,
            recommendations=recommendations
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Recommendations endpoint error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error getting recommendations")


@router.get("/emotions")
async def get_supported_emotions():
    """
    Get list of supported emotions and their details.
    
    Returns:
        Dictionary of supported emotions with their metadata
    """
    try:
        from services.emotion_detection_service import EMOTION_MAPPINGS
        return {
            "emotions": EMOTION_MAPPINGS,
            "count": len(EMOTION_MAPPINGS)
        }
        
    except Exception as e:
        logger.error(f"Emotions list endpoint error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error getting emotions list")


@router.get("/health")
async def health_check():
    """
    Health check endpoint for emotion detection service.
    
    Returns:
        Service health status
    """
    try:
        from services.emotion_detection_service import emotion_service
        
        return {
            "status": "healthy",
            "deepface_available": emotion_service.deepface_available,
            "service": "emotion-detection",
            "version": "1.0.0"
        }
        
    except Exception as e:
        logger.error(f"Health check error: {e}")
        return {
            "status": "unhealthy",
            "error": str(e),
            "service": "emotion-detection"
        }