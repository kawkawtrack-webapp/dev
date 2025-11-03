"""
FastAPI router for KawKawTrack AI Agent endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from fastapi.security import OAuth2PasswordBearer
from typing import Dict, Optional
import json
from models import User
from services.ai_ml.kkt_agent import agent
from services.auth_service import get_current_user

router = APIRouter(prefix="/agent", tags=["AI Agent"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

@router.post("/analyze-meal")
async def analyze_meal(
    image: UploadFile = File(...),
    prompt: str = Form(...),
    session_id: str = Form(...),
    current_user: User = Depends(get_current_user)
):
    """
    Analyze a meal image with optional text prompt
    """
    try:
        # Read image data
        image_data = await image.read()
        
        # Process with AI agent
        result = await agent.analyze_image_with_text(
            image_data=image_data,
            text_prompt=prompt,
            session_id=session_id
        )
        
        if not result["success"]:
            raise HTTPException(
                status_code=500,
                detail=f"Analysis failed: {result['error']}"
            )
            
        return result
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to analyze meal: {str(e)}"
        )

@router.post("/chat")
async def chat_with_agent(
    message: str = Form(...),
    session_id: str = Form(...),
    user_context: Optional[Dict] = Form(None),
    current_user: User = Depends(get_current_user)
):
    """
    Chat with the KawKawTrack AI Agent
    """
    try:
        result = await agent.chat(
            message=message,
            session_id=session_id,
            user_context=user_context
        )
        
        if not result["success"]:
            raise HTTPException(
                status_code=500,
                detail=f"Chat failed: {result['error']}"
            )
            
        return result
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process chat: {str(e)}"
        )