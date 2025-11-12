from fastapi import APIRouter, HTTPException, UploadFile, File, Form, Depends
from fastapi.responses import JSONResponse
from typing import Optional, Dict, Any
import base64
import io
from PIL import Image
import time
import logging

from services.ai_ml.emotion_detection.service import EmotionDetectionService
from services.auth_service import get_current_user
from models import User

# Configure logging
logger = logging.getLogger(__name__)

# Create router
router = APIRouter(prefix="/emotion", tags=["emotion"])

# Initialize emotion detection service
emotion_detector = EmotionDetectionService()

@router.post("/analyze")
async def analyze_emotion(
    image: Optional[UploadFile] = File(None),
    image_data: Optional[str] = Form(None),
    metadata: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user)
):
    """
    Analyze emotion from an image.
    
    Args:
        image: UploadFile containing the image
        image_data: Base64 encoded image data (alternative to file upload)
        metadata: Additional metadata about the image
        current_user: Current authenticated user
    
    Returns:
        JSON response with emotion analysis results
    """
    try:
        # Check if either image file or image_data is provided
        if not image and not image_data:
            raise HTTPException(status_code=400, detail="No image provided")
        
        # Process image data
        if image:
            # Read image from uploaded file
            image_bytes = await image.read()
            
            # Validate image format
            try:
                img = Image.open(io.BytesIO(image_bytes))
                img.verify()  # Verify it's a valid image
                img = Image.open(io.BytesIO(image_bytes))  # Reopen after verify
            except Exception as e:
                raise HTTPException(status_code=400, detail=f"Invalid image format: {str(e)}")
        else:
            # Process base64 image data
            try:
                # Remove data URL prefix if present
                if image_data.startswith('data:'):
                    image_data = image_data.split(',')[1]
                
                image_bytes = base64.b64decode(image_data)
                img = Image.open(io.BytesIO(image_bytes))
                img.verify()  # Verify it's a valid image
                img = Image.open(io.BytesIO(image_bytes))  # Reopen after verify
            except Exception as e:
                raise HTTPException(status_code=400, detail=f"Invalid base64 image data: {str(e)}")
        
        # Check image size (limit to 10MB)
        if len(image_bytes) > 10 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="Image too large (max 10MB)")
        
        # Parse metadata if provided
        parsed_metadata = {}
        if metadata:
            try:
                import json
                parsed_metadata = json.loads(metadata)
            except json.JSONDecodeError:
                logger.warning(f"Invalid metadata JSON: {metadata}")
        
        # Analyze emotion
        start_time = time.time()
        result = await emotion_detector.analyze_emotion(
            image_bytes=image_bytes,
            metadata=parsed_metadata
        )
        analysis_time = time.time() - start_time
        
        # Add analysis time to result
        result["analysis_time"] = round(analysis_time, 2)
        
        # Add user ID to result
        result["user_id"] = current_user.id
        
        return JSONResponse(content=result)
    
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Error analyzing emotion: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error analyzing emotion: {str(e)}")

@router.get("/status")
async def get_emotion_service_status():
    """
    Get the status of the emotion detection service.
    
    Returns:
        JSON response with service status information
    """
    try:
        status = emotion_detector.get_service_status()
        return JSONResponse(content=status)
    except Exception as e:
        logger.error(f"Error getting emotion service status: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error getting service status: {str(e)}")

@router.post("/test")
async def test_emotion_analyzers():
    """
    Test all available emotion analyzers.
    
    Returns:
        JSON response with test results for each analyzer
    """
    try:
        test_results = await emotion_detector.test_analyzers()
        return JSONResponse(content=test_results)
    except Exception as e:
        logger.error(f"Error testing emotion analyzers: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error testing analyzers: {str(e)}")

@router.get("/recommendations/{emotion}")
async def get_emotion_recommendations(emotion: str):
    """
    Get recommendations for a specific emotion.
    
    Args:
        emotion: The emotion to get recommendations for
    
    Returns:
        JSON response with emotion-specific recommendations
    """
    try:
        recommendations = emotion_detector.get_recommendations(emotion)
        return JSONResponse(content={
            "emotion": emotion,
            "recommendations": recommendations
        })
    except Exception as e:
        logger.error(f"Error getting recommendations for {emotion}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error getting recommendations: {str(e)}")

