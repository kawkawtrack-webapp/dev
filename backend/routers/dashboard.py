from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from typing import List, Optional
import json

import models
from models import DashboardSummary, User
from db.database import get_db
from services.core.jwt_service import get_current_user

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/summary", response_model=DashboardSummary)
def get_dashboard_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get comprehensive dashboard summary for the current user"""
    
    today = datetime.now().date()
    
    # Get today's nutrition summary
    today_nutrition = db.query(DailyNutritionSummary).filter(
        DailyNutritionSummary.user_id == current_user.id,
        func.date(DailyNutritionSummary.date) == today
    ).first()
    
    # If no summary for today, create default values
    if not today_nutrition:
        daily_calories = 0.0
        daily_protein = 0.0
        daily_carbs = 0.0
        daily_fat = 0.0
        water_intake = 0.0
    else:
        daily_calories = today_nutrition.total_calories or 0.0
        daily_protein = today_nutrition.total_protein or 0.0
        daily_carbs = today_nutrition.total_carbohydrates or 0.0
        daily_fat = today_nutrition.total_fat or 0.0
        water_intake = today_nutrition.water_intake or 0.0
    
    # Get today's mood data
    today_mood = db.query(MoodTracking).filter(
        MoodTracking.user_id == current_user.id,
        func.date(MoodTracking.timestamp) == today
    ).order_by(desc(MoodTracking.timestamp)).first()
    
    mood_score = today_mood.mood_score if today_mood else None
    energy_level = today_mood.energy_level if today_mood else None
    
    # Get recent meals (last 5)
    recent_meals = db.query(Meal).filter(
        Meal.user_id == current_user.id
    ).order_by(desc(Meal.meal_time)).limit(5).all()
    
    # Get active badges
    active_badges = db.query(UserBadge).join(Badge).filter(
        UserBadge.user_id == current_user.id,
        UserBadge.is_active == True
    ).order_by(desc(UserBadge.earned_at)).limit(5).all()
    
    # Get latest health metrics
    latest_health_metric = db.query(UserHealthMetric).filter(
        UserHealthMetric.user_id == current_user.id
    ).order_by(desc(UserHealthMetric.date)).first()
    
    return DashboardSummary(
        daily_calories=daily_calories,
        daily_protein=daily_protein,
        daily_carbs=daily_carbs,
        daily_fat=daily_fat,
        water_intake=water_intake,
        mood_score=mood_score,
        energy_level=energy_level,
        recent_meals=recent_meals,
        active_badges=active_badges,
        health_metrics=latest_health_metric
    )

@router.get("/nutrition/weekly")
async def get_weekly_nutrition(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get nutrition data for the last 7 days"""
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=6)
    
    weekly_data = db.query(DailyNutritionSummary).filter(
        DailyNutritionSummary.user_id == current_user.id,
        func.date(DailyNutritionSummary.date) >= start_date,
        func.date(DailyNutritionSummary.date) <= end_date
    ).order_by(DailyNutritionSummary.date).all()
    
    return {
        "weekly_nutrition": weekly_data,
        "period": {
            "start_date": start_date,
            "end_date": end_date
        }
    }

@router.get("/health-metrics/recent")
async def get_recent_health_metrics(
    days: int = 7,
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
    ).order_by(UserHealthMetric.date).all()
    
    return {
        "health_metrics": health_metrics,
        "period": {
            "start_date": start_date,
            "end_date": end_date,
            "days": days
        }
    }

@router.get("/mood/weekly")
async def get_weekly_mood_data(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get mood tracking data for the last 7 days"""
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)
    
    mood_data = db.query(MoodTracking).filter(
        MoodTracking.user_id == current_user.id,
        MoodTracking.timestamp >= start_date,
        MoodTracking.timestamp <= end_date
    ).order_by(MoodTracking.timestamp).all()
    
    # Calculate averages
    if mood_data:
        avg_mood = sum(m.mood_score for m in mood_data) / len(mood_data)
        avg_energy = sum(m.energy_level for m in mood_data if m.energy_level) / len([m for m in mood_data if m.energy_level])
        avg_stress = sum(m.stress_level for m in mood_data if m.stress_level) / len([m for m in mood_data if m.stress_level])
    else:
        avg_mood = avg_energy = avg_stress = 0
    
    return {
        "mood_entries": mood_data,
        "averages": {
            "mood_score": round(avg_mood, 1),
            "energy_level": round(avg_energy, 1),
            "stress_level": round(avg_stress, 1)
        },
        "period": {
            "start_date": start_date,
            "end_date": end_date
        }
    }

@router.get("/water-intake/today")
async def get_today_water_intake(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get today's water intake data"""
    
    today = datetime.now().date()
    
    water_entries = db.query(WaterIntake).filter(
        WaterIntake.user_id == current_user.id,
        func.date(WaterIntake.timestamp) == today
    ).order_by(WaterIntake.timestamp).all()
    
    total_intake = sum(entry.amount for entry in water_entries)
    
    # Get user's water goal
    nutrition_goal = db.query(NutritionGoal).filter(
        NutritionGoal.user_id == current_user.id,
        NutritionGoal.is_active == True
    ).first()
    
    target_water = nutrition_goal.target_water * 1000 if nutrition_goal and nutrition_goal.target_water else 2000  # Convert L to mL
    
    return {
        "water_entries": water_entries,
        "total_intake_ml": total_intake,
        "target_ml": target_water,
        "progress_percentage": min(100, (total_intake / target_water) * 100) if target_water > 0 else 0,
        "date": today
    }

@router.get("/exercise/recent")
async def get_recent_exercise(
    days: int = 7,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get exercise activities for the specified number of days"""
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days-1)
    
    exercises = db.query(ExerciseActivity).filter(
        ExerciseActivity.user_id == current_user.id,
        func.date(ExerciseActivity.date) >= start_date,
        func.date(ExerciseActivity.date) <= end_date
    ).order_by(desc(ExerciseActivity.date)).all()
    
    # Calculate totals
    total_duration = sum(ex.duration_minutes for ex in exercises)
    total_calories = sum(ex.calories_burned for ex in exercises if ex.calories_burned)
    
    return {
        "exercises": exercises,
        "totals": {
            "duration_minutes": total_duration,
            "calories_burned": total_calories,
            "activity_count": len(exercises)
        },
        "period": {
            "start_date": start_date,
            "end_date": end_date,
            "days": days
        }
    }

@router.get("/badges/earned")
async def get_earned_badges(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all badges earned by the user"""
    
    user_badges = db.query(UserBadge).join(Badge).filter(
        UserBadge.user_id == current_user.id
    ).order_by(desc(UserBadge.earned_at)).all()
    
    return {
        "earned_badges": user_badges,
        "total_count": len(user_badges),
        "total_points": sum(ub.badge.points for ub in user_badges if ub.badge.points)
    }

@router.get("/analytics/nutrition-trends")
async def get_nutrition_trends(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get nutrition trends over specified period"""
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days-1)
    
    nutrition_data = db.query(DailyNutritionSummary).filter(
        DailyNutritionSummary.user_id == current_user.id,
        func.date(DailyNutritionSummary.date) >= start_date,
        func.date(DailyNutritionSummary.date) <= end_date
    ).order_by(DailyNutritionSummary.date).all()
    
    # Calculate averages
    if nutrition_data:
        avg_calories = sum(n.total_calories for n in nutrition_data) / len(nutrition_data)
        avg_protein = sum(n.total_protein for n in nutrition_data) / len(nutrition_data)
        avg_carbs = sum(n.total_carbohydrates for n in nutrition_data) / len(nutrition_data)
        avg_fat = sum(n.total_fat for n in nutrition_data) / len(nutrition_data)
    else:
        avg_calories = avg_protein = avg_carbs = avg_fat = 0
    
    return {
        "nutrition_data": nutrition_data,
        "averages": {
            "calories": round(avg_calories, 1),
            "protein": round(avg_protein, 1),
            "carbohydrates": round(avg_carbs, 1),
            "fat": round(avg_fat, 1)
        },
        "period": {
            "start_date": start_date,
            "end_date": end_date,
            "days": days
        }
    }

@router.get("/goals/progress")
async def get_goals_progress(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get progress towards nutrition goals"""
    
    # Get active nutrition goals
    nutrition_goal = db.query(NutritionGoal).filter(
        NutritionGoal.user_id == current_user.id,
        NutritionGoal.is_active == True
    ).first()
    
    if not nutrition_goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No active nutrition goals found"
        )
    
    # Get today's nutrition
    today = datetime.now().date()
    today_nutrition = db.query(DailyNutritionSummary).filter(
        DailyNutritionSummary.user_id == current_user.id,
        func.date(DailyNutritionSummary.date) == today
    ).first()
    
    if not today_nutrition:
        # Return goals with 0 progress
        return {
            "goals": nutrition_goal,
            "current_progress": {
                "calories": 0,
                "protein": 0,
                "carbohydrates": 0,
                "fat": 0,
                "water": 0
            },
            "progress_percentages": {
                "calories": 0,
                "protein": 0,
                "carbohydrates": 0,
                "fat": 0,
                "water": 0
            }
        }
    
    # Calculate progress percentages
    progress_percentages = {
        "calories": min(100, (today_nutrition.total_calories / nutrition_goal.target_calories) * 100) if nutrition_goal.target_calories > 0 else 0,
        "protein": min(100, (today_nutrition.total_protein / nutrition_goal.target_protein) * 100) if nutrition_goal.target_protein > 0 else 0,
        "carbohydrates": min(100, (today_nutrition.total_carbohydrates / nutrition_goal.target_carbohydrates) * 100) if nutrition_goal.target_carbohydrates > 0 else 0,
        "fat": min(100, (today_nutrition.total_fat / nutrition_goal.target_fat) * 100) if nutrition_goal.target_fat > 0 else 0,
        "water": min(100, (today_nutrition.water_intake / nutrition_goal.target_water) * 100) if nutrition_goal.target_water and nutrition_goal.target_water > 0 else 0
    }
    
    return {
        "goals": nutrition_goal,
        "current_progress": {
            "calories": today_nutrition.total_calories,
            "protein": today_nutrition.total_protein,
            "carbohydrates": today_nutrition.total_carbohydrates,
            "fat": today_nutrition.total_fat,
            "water": today_nutrition.water_intake or 0
        },
        "progress_percentages": progress_percentages,
        "date": today
    }

@router.get("/mood_logs_paginated")
def get_mood_logs_paginated(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    page: int = 1,
):
    """Get mood logs for the specified page"""
    
    mood_logs = db.query(MoodTracking).filter(
        MoodTracking.user_id == current_user.id,
        func.date(MoodTracking.timestamp) == today
    ).order_by(desc(MoodTracking.timestamp)).all()
    
    return {
        "mood_logs": mood_logs,
        "page": page
    }

@router.get("/mood_distribution_chart")
def get_mood_distribution_chart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get mood distribution chart"""
    
    mood_data = db.query(MoodTracking).filter(
        MoodTracking.user_id == current_user.id,
        func.date(MoodTracking.timestamp) == today
    ).order_by(desc(MoodTracking.timestamp)).all()
    
    return {
        "mood_entries": mood_data,
        "period": {
            "start_date": start_date,
            "end_date": end_date
        }
    }

@router.get("/mood_summary_statistics")
def get_mood_summary_statistics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get mood summary statistics"""
    
    mood_data = db.query(MoodTracking).filter(
        MoodTracking.user_id == current_user.id,
        func.date(MoodTracking.timestamp) == today
    ).order_by(desc(MoodTracking.timestamp)).all()
    
    return {
        "mood_entries": mood_data,
        "period": {
            "start_date": start_date,
            "end_date": end_date
        }
    }

@router.get("/mood_calendar")
def get_mood_calendar(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get mood calendar"""
    
    mood_data = db.query(MoodTracking).filter(
        MoodTracking.user_id == current_user.id,
        func.date(MoodTracking.timestamp) == today
    ).order_by(desc(MoodTracking.timestamp)).all()
    
    return {
        "mood_entries": mood_data,
        "period": {
            "start_date": start_date,
            "end_date": end_date
        }
    }

@router.get("/recent_mood_entries")
def get_recent_mood_entries(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get recent mood entries"""
    
    mood_data = db.query(MoodTracking).filter(
        MoodTracking.user_id == current_user.id,
        func.date(MoodTracking.timestamp) == today
    ).order_by(desc(MoodTracking.timestamp)).all()
    
    return {
        "mood_entries": mood_data,
        "period": {
            "start_date": start_date,
            "end_date": end_date
        }
    }