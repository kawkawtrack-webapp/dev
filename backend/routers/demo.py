
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from models import User
from scripts.seed_db import seed_database

router = APIRouter()

@router.post("/seed-demo-data")
async def seed_demo_data(db: Session = Depends(get_db)):
    """
    Seeds the database with demo data.
    """
    try:
        if seed_database():
            # Retrieve the demo user after seeding
            demo_user = db.query(User).filter(User.username == "demo_user").first()
            if demo_user:
                return {"message": "Demo data seeded successfully", "user_id": demo_user.id}
            else:
                raise HTTPException(status_code=404, detail="Demo user not found after seeding")
        else:
            # Check if the demo user already exists
            demo_user = db.query(User).filter(User.username == "demo_user").first()
            if demo_user:
                return {"message": "Demo user already exists", "user_id": demo_user.id}
            else:
                raise HTTPException(status_code=500, detail="Failed to seed demo data and demo user does not exist")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")

@router.get("/user/{user_id}")
async def get_demo_user(user_id: int, db: Session = Depends(get_db)):
    """
    Retrieves the demo user's data.
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # This is a simplified representation. In a real application, you would
    # query and structure all the related data as shown in the AuthContext.
    return {
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "avatar_url": user.avatar_url,
            "date_of_birth": user.date_of_birth.isoformat() if user.date_of_birth else None,
            "gender": user.gender,
            "height": user.height,
            "weight": user.weight,
            "activity_level": user.activity_level,
            "health_goals": user.health_goals,
            "dietary_preferences": user.dietary_preferences,
            "allergies": user.allergies,
            "medical_conditions": user.medical_conditions,
            "preferred_language": "en-US", # Example
            "timezone": "Asia/Singapore", # Example
        },
        "meals": [], # Populate with actual meal data
        "badges": [], # Populate with actual badge data
        "total_meals": 0,
        "total_badges": 0,
    }
