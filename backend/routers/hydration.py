from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, date, timedelta
from typing import List, Optional
from pydantic import BaseModel

from models import User, WaterIntake
from database import get_db
from services.auth_service import get_current_user
from utils.error_handlers import ErrorHandler, create_success_response, create_paginated_response

router = APIRouter()

# Pydantic models for request/response
class WaterIntakeCreate(BaseModel):
    amount_ml: float
    date: Optional[str] = None  # YYYY-MM-DD format, defaults to today

class WaterIntakeResponse(BaseModel):
    id: int
    amount_ml: float
    date: str
    recorded_at: str
    
    class Config:
        from_attributes = True

class DailyHydrationSummary(BaseModel):
    date: str
    total_ml: float
    glass_count: int  # Assuming 1 glass = 500ml
    percentage_of_goal: float  # Based on 2000ml daily goal

@router.post("/save", response_model=WaterIntakeResponse)
async def save_water_intake(
    water_data: WaterIntakeCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Save water intake for the current user"""
    try:
        # Parse date or use today
        if water_data.date:
            intake_date = datetime.strptime(water_data.date, "%Y-%m-%d").date()
        else:
            intake_date = date.today()
        
        # Check if there's already an entry for today
        existing_entry = db.query(WaterIntake).filter(
            WaterIntake.user_id == current_user.id,
            func.date(WaterIntake.date) == intake_date
        ).first()
        
        if existing_entry:
            # Update existing entry
            existing_entry.amount_ml = water_data.amount_ml
            existing_entry.recorded_at = datetime.now()
            db.commit()
            db.refresh(existing_entry)
            
            return WaterIntakeResponse(
                id=existing_entry.id,
                amount_ml=existing_entry.amount_ml,
                date=existing_entry.date.strftime("%Y-%m-%d"),
                recorded_at=existing_entry.recorded_at.isoformat()
            )
        else:
            # Create new entry
            new_intake = WaterIntake(
                user_id=current_user.id,
                amount_ml=water_data.amount_ml,
                date=datetime.combine(intake_date, datetime.min.time()),
                recorded_at=datetime.now()
            )
            
            db.add(new_intake)
            db.commit()
            db.refresh(new_intake)
            
            return create_success_response(
                data=WaterIntakeResponse(
                    id=new_intake.id,
                    amount_ml=new_intake.amount_ml,
                    date=new_intake.date.strftime("%Y-%m-%d"),
                    recorded_at=new_intake.recorded_at.isoformat()
                ).dict(),
                message="Water intake saved successfully"
            )
            
    except Exception as e:
        return ErrorHandler.handle_database_error(e, "save water intake")

@router.get("/today", response_model=DailyHydrationSummary)
async def get_today_hydration(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get today's hydration summary for the current user"""
    try:
        today = date.today()
        
        # Get today's water intake
        today_intake = db.query(WaterIntake).filter(
            WaterIntake.user_id == current_user.id,
            func.date(WaterIntake.date) == today
        ).first()
        
        total_ml = today_intake.amount_ml if today_intake else 0.0
        glass_count = int(total_ml / 500)  # 1 glass = 500ml
        daily_goal = 2000  # 2L daily goal
        percentage = min((total_ml / daily_goal) * 100, 100)
        
        return create_success_response(
            data=DailyHydrationSummary(
                date=today.strftime("%Y-%m-%d"),
                total_ml=total_ml,
                glass_count=glass_count,
                percentage_of_goal=round(percentage, 1)
            ).dict(),
            message="Today's hydration data retrieved successfully"
        )
        
    except Exception as e:
        return ErrorHandler.handle_database_error(e, "get hydration data")

@router.get("/history", response_model=List[DailyHydrationSummary])
async def get_hydration_history(
    days: int = 7,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get hydration history for the specified number of days"""
    try:
        # Get water intake for the last N days
        history = db.query(WaterIntake).filter(
            WaterIntake.user_id == current_user.id,
            WaterIntake.date >= datetime.now() - timedelta(days=days)
        ).order_by(WaterIntake.date.desc()).all()
        
        daily_goal = 2000  # 2L daily goal
        summaries = []
        
        for intake in history:
            glass_count = int(intake.amount_ml / 500)
            percentage = min((intake.amount_ml / daily_goal) * 100, 100)
            
            summaries.append(DailyHydrationSummary(
                date=intake.date.strftime("%Y-%m-%d"),
                total_ml=intake.amount_ml,
                glass_count=glass_count,
                percentage_of_goal=round(percentage, 1)
            ))
        
        return create_success_response(
            data=summaries,
            message=f"Hydration history for the last {days} days retrieved successfully"
        )
        
    except Exception as e:
        return ErrorHandler.handle_database_error(e, "get hydration history")

@router.delete("/today")
async def reset_today_hydration(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Reset today's hydration data"""
    try:
        today = date.today()
        
        # Find and delete today's entry
        today_intake = db.query(WaterIntake).filter(
            WaterIntake.user_id == current_user.id,
            func.date(WaterIntake.date) == today
        ).first()
        
        if today_intake:
            db.delete(today_intake)
            db.commit()
            return create_success_response(
                message="Today's hydration data reset successfully"
            )
        else:
            return {"message": "No hydration data found for today"}
            
    except Exception as e:
        return ErrorHandler.handle_database_error(e, "reset hydration data")