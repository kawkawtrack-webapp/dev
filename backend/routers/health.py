from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from typing import List, Optional

import models
from db.database import get_db
from services.core.jwt_service import get_current_user
from models import User, UserHealthMetric, UserHealthMetricResponse, UserHealthMetricCreate, MoodTrackingResponse, MoodTrackingCreate, WaterIntakeResponse, WaterIntakeCreate, ExerciseActivityResponse, ExerciseActivityCreate
from services.core.jwt_service import get_current_user

router = APIRouter(prefix="/health", tags=["health"])

# Health Metrics Endpoints
@router.post("/metrics", response_model=UserHealthMetricResponse)
async def create_health_metric(
    health_metric: UserHealthMetricCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new health metric entry"""
    
    db_health_metric = UserHealthMetric(
        user_id=current_user.id,
        **health_metric.dict()
    )
    db.add(db_health_metric)
    db.commit()
    db.refresh(db_health_metric)
    
    return db_health_metric

@router.get("/metrics", response_model=List[UserHealthMetricResponse])
async def get_health_metrics(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get health metrics for the specified number of days"""
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days-1)
    
    health_metrics = db.query(UserHealthMetric).filter(
        UserHealthMetric.user_id == current_user.id,
        func.date(UserHealthMetric.date) >= start_date,
        func.date(UserHealthMetric.date) <= end_date
    ).order_by(desc(UserHealthMetric.date)).all()
    
    return health_metrics

@router.get("/metrics/latest", response_model=Optional[UserHealthMetricResponse])
async def get_latest_health_metric(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get the most recent health metric entry"""
    
    latest_metric = db.query(UserHealthMetric).filter(
        UserHealthMetric.user_id == current_user.id
    ).order_by(desc(UserHealthMetric.date)).first()
    
    return latest_metric

@router.put("/metrics/{metric_id}", response_model=UserHealthMetricResponse)
async def update_health_metric(
    metric_id: int,
    health_metric: UserHealthMetricCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a health metric entry"""
    
    db_metric = db.query(UserHealthMetric).filter(
        UserHealthMetric.id == metric_id,
        UserHealthMetric.user_id == current_user.id
    ).first()
    
    if not db_metric:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Health metric not found"
        )
    
    for field, value in health_metric.dict(exclude_unset=True).items():
        setattr(db_metric, field, value)
    
    db.commit()
    db.refresh(db_metric)
    
    return db_metric

# Mood Tracking Endpoints
@router.post("/mood", response_model=MoodTrackingResponse)
async def create_mood_entry(
    mood_entry: MoodTrackingCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new mood tracking entry"""
    
    db_mood = MoodTracking(
        user_id=current_user.id,
        **mood_entry.dict()
    )
    db.add(db_mood)
    db.commit()
    db.refresh(db_mood)
    
    return db_mood

@router.get("/mood", response_model=List[MoodTrackingResponse])
async def get_mood_entries(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get mood tracking entries for the specified number of days"""
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    mood_entries = db.query(MoodTracking).filter(
        MoodTracking.user_id == current_user.id,
        MoodTracking.timestamp >= start_date,
        MoodTracking.timestamp <= end_date
    ).order_by(desc(MoodTracking.timestamp)).all()
    
    return mood_entries

@router.get("/mood/analytics")
async def get_mood_analytics(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get mood analytics and insights"""
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    mood_entries = db.query(MoodTracking).filter(
        MoodTracking.user_id == current_user.id,
        MoodTracking.timestamp >= start_date,
        MoodTracking.timestamp <= end_date
    ).all()
    
    if not mood_entries:
        return {
            "averages": {"mood_score": 0, "energy_level": 0, "stress_level": 0, "sleep_quality": 0},
            "trends": [],
            "insights": "No mood data available for the selected period."
        }
    
    # Calculate averages
    avg_mood = sum(m.mood_score for m in mood_entries) / len(mood_entries)
    avg_energy = sum(m.energy_level for m in mood_entries if m.energy_level) / len([m for m in mood_entries if m.energy_level]) if any(m.energy_level for m in mood_entries) else 0
    avg_stress = sum(m.stress_level for m in mood_entries if m.stress_level) / len([m for m in mood_entries if m.stress_level]) if any(m.stress_level for m in mood_entries) else 0
    avg_sleep = sum(m.sleep_quality for m in mood_entries if m.sleep_quality) / len([m for m in mood_entries if m.sleep_quality]) if any(m.sleep_quality for m in mood_entries) else 0
    
    # Generate insights
    insights = []
    if avg_mood >= 7:
        insights.append("Your mood has been consistently positive!")
    elif avg_mood <= 4:
        insights.append("Consider activities that boost your mood.")
    
    if avg_energy >= 7:
        insights.append("Great energy levels maintained!")
    elif avg_energy <= 4:
        insights.append("Focus on activities that increase energy.")
    
    if avg_stress >= 7:
        insights.append("High stress levels detected. Consider stress management techniques.")
    
    return {
        "averages": {
            "mood_score": round(avg_mood, 1),
            "energy_level": round(avg_energy, 1),
            "stress_level": round(avg_stress, 1),
            "sleep_quality": round(avg_sleep, 1)
        },
        "total_entries": len(mood_entries),
        "insights": " ".join(insights) if insights else "Keep tracking your mood for personalized insights!",
        "period": {"start_date": start_date, "end_date": end_date, "days": days}
    }

# Water Intake Endpoints
@router.post("/water", response_model=WaterIntakeResponse)
async def log_water_intake(
    water_entry: WaterIntakeCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Log water intake"""
    
    db_water = WaterIntake(
        user_id=current_user.id,
        **water_entry.dict()
    )
    db.add(db_water)
    db.commit()
    db.refresh(db_water)
    
    return db_water

@router.get("/water/today")
async def get_today_water_intake(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get today's water intake summary"""
    
    today = datetime.now().date()
    
    water_entries = db.query(WaterIntake).filter(
        WaterIntake.user_id == current_user.id,
        func.date(WaterIntake.timestamp) == today
    ).order_by(WaterIntake.timestamp).all()
    
    total_intake = sum(entry.amount for entry in water_entries)
    
    return {
        "entries": water_entries,
        "total_ml": total_intake,
        "total_glasses": round(total_intake / 250, 1),  # Assuming 250ml per glass
        "date": today
    }

@router.get("/water", response_model=List[WaterIntakeResponse])
async def get_water_intake_history(
    days: int = 7,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get water intake history for specified days"""
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    water_entries = db.query(WaterIntake).filter(
        WaterIntake.user_id == current_user.id,
        WaterIntake.timestamp >= start_date,
        WaterIntake.timestamp <= end_date
    ).order_by(desc(WaterIntake.timestamp)).all()
    
    return water_entries

# Exercise Activity Endpoints
@router.post("/exercise", response_model=ExerciseActivityResponse)
async def log_exercise_activity(
    exercise: ExerciseActivityCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Log an exercise activity"""
    
    db_exercise = ExerciseActivity(
        user_id=current_user.id,
        **exercise.dict()
    )
    db.add(db_exercise)
    db.commit()
    db.refresh(db_exercise)
    
    return db_exercise

@router.get("/exercise", response_model=List[ExerciseActivityResponse])
async def get_exercise_activities(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get exercise activities for specified days"""
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days-1)
    
    exercises = db.query(ExerciseActivity).filter(
        ExerciseActivity.user_id == current_user.id,
        func.date(ExerciseActivity.date) >= start_date,
        func.date(ExerciseActivity.date) <= end_date
    ).order_by(desc(ExerciseActivity.date)).all()
    
    return exercises

@router.get("/exercise/summary")
async def get_exercise_summary(
    days: int = 7,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get exercise summary for specified period"""
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days-1)
    
    exercises = db.query(ExerciseActivity).filter(
        ExerciseActivity.user_id == current_user.id,
        func.date(ExerciseActivity.date) >= start_date,
        func.date(ExerciseActivity.date) <= end_date
    ).all()
    
    # Calculate totals by activity type
    activity_summary = {}
    total_duration = 0
    total_calories = 0
    
    for exercise in exercises:
        activity_type = exercise.activity_type
        if activity_type not in activity_summary:
            activity_summary[activity_type] = {
                "count": 0,
                "total_duration": 0,
                "total_calories": 0
            }
        
        activity_summary[activity_type]["count"] += 1
        activity_summary[activity_type]["total_duration"] += exercise.duration_minutes
        activity_summary[activity_type]["total_calories"] += exercise.calories_burned or 0
        
        total_duration += exercise.duration_minutes
        total_calories += exercise.calories_burned or 0
    
    return {
        "summary": {
            "total_activities": len(exercises),
            "total_duration_minutes": total_duration,
            "total_calories_burned": total_calories,
            "average_duration": round(total_duration / len(exercises), 1) if exercises else 0
        },
        "by_activity_type": activity_summary,
        "period": {
            "start_date": start_date,
            "end_date": end_date,
            "days": days
        }
    }

@router.put("/exercise/{exercise_id}", response_model=ExerciseActivityResponse)
async def update_exercise_activity(
    exercise_id: int,
    exercise: ExerciseActivityCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update an exercise activity"""
    
    db_exercise = db.query(ExerciseActivity).filter(
        ExerciseActivity.id == exercise_id,
        ExerciseActivity.user_id == current_user.id
    ).first()
    
    if not db_exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exercise activity not found"
        )
    
    for field, value in exercise.dict(exclude_unset=True).items():
        setattr(db_exercise, field, value)
    
    db.commit()
    db.refresh(db_exercise)
    
    return db_exercise

@router.delete("/exercise/{exercise_id}")
async def delete_exercise_activity(
    exercise_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete an exercise activity"""
    
    db_exercise = db.query(ExerciseActivity).filter(
        ExerciseActivity.id == exercise_id,
        ExerciseActivity.user_id == current_user.id
    ).first()
    
    if not db_exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exercise activity not found"
        )
    
    db.delete(db_exercise)
    db.commit()
    
    return {"message": "Exercise activity deleted successfully"}