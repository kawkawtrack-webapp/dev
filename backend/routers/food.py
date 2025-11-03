from fastapi import APIRouter, Depends, HTTPException, File, UploadFile, Form
from sqlalchemy.orm import Session
import os
import tempfile

from models import User
from database import get_db
from services.nutrition.composite_meal_service import CompositeMealService
from services.auth_service import get_current_user

router = APIRouter()

@router.post("/scan-meal")
async def scan_meal(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
):
    """Scan and analyze a meal image using AI"""
    try:
        # Validate file type
        if not file.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail="File must be an image"
            )
        
        # Create temporary file to save uploaded image
        with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as temp_file:
            content = await file.read()
            temp_file.write(content)
            temp_file_path = temp_file.name
        
        try:
            # Initialize the meal recognition service
            meal_service = CompositeMealService()
            
            # Analyze the meal image
            analysis_result = await meal_service.analyze_meal_image(temp_file_path)
            
            return {
                "success": True,
                "data": analysis_result,
                "message": "Meal analyzed successfully"
            }
            
        finally:
            # Clean up temporary file
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
                
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error analyzing meal: {str(e)}"
        )
