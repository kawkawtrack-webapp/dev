from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from typing import List, Optional

from db.database import get_db
from models import (
    User, NutritionGoal, DailyNutritionSummary, Meal, FoodItem, NutritionData,
    NutritionGoalCreate, NutritionGoalResponse,
    DailyNutritionSummaryResponse
)
from routers.auth import get_current_user

router = APIRouter(prefix="/nutrition", tags=["nutrition"])

# Nutrition Goals Endpoints
@router.post("/goals", response_model=NutritionGoalResponse)
async def create_nutrition_goal(
    goal: NutritionGoalCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new nutrition goal"""
    
    # Check if there's already an active goal of the same type
    existing_goal = db.query(NutritionGoal).filter(
        NutritionGoal.user_id == current_user.id,
        NutritionGoal.goal_type == goal.goal_type,
        NutritionGoal.is_active == True
    ).first()
    
    if existing_goal:
        # Deactivate the existing goal
        existing_goal.is_active = False
        existing_goal.end_date = datetime.now().date()
    
    db_goal = NutritionGoal(
        user_id=current_user.id,
        **goal.dict()
    )
    db.add(db_goal)
    db.commit()
    db.refresh(db_goal)
    
    return db_goal

@router.get("/goals", response_model=List[NutritionGoalResponse])
async def get_nutrition_goals(
    active_only: bool = True,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get nutrition goals for the current user"""
    
    query = db.query(NutritionGoal).filter(
        NutritionGoal.user_id == current_user.id
    )
    
    if active_only:
        query = query.filter(NutritionGoal.is_active == True)
    
    goals = query.order_by(desc(NutritionGoal.created_at)).all()
    
    return goals

@router.get("/goals/{goal_id}", response_model=NutritionGoalResponse)
async def get_nutrition_goal(
    goal_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific nutrition goal"""
    
    goal = db.query(NutritionGoal).filter(
        NutritionGoal.id == goal_id,
        NutritionGoal.user_id == current_user.id
    ).first()
    
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Nutrition goal not found"
        )
    
    return goal

@router.put("/goals/{goal_id}", response_model=NutritionGoalResponse)
async def update_nutrition_goal(
    goal_id: int,
    goal_update: NutritionGoalCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a nutrition goal"""
    
    db_goal = db.query(NutritionGoal).filter(
        NutritionGoal.id == goal_id,
        NutritionGoal.user_id == current_user.id
    ).first()
    
    if not db_goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Nutrition goal not found"
        )
    
    for field, value in goal_update.dict(exclude_unset=True).items():
        setattr(db_goal, field, value)
    
    db.commit()
    db.refresh(db_goal)
    
    return db_goal

@router.delete("/goals/{goal_id}")
async def delete_nutrition_goal(
    goal_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a nutrition goal"""
    
    db_goal = db.query(NutritionGoal).filter(
        NutritionGoal.id == goal_id,
        NutritionGoal.user_id == current_user.id
    ).first()
    
    if not db_goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Nutrition goal not found"
        )
    
    db.delete(db_goal)
    db.commit()
    
    return {"message": "Nutrition goal deleted successfully"}

# Daily Nutrition Summary Endpoints
@router.get("/summary/today", response_model=Optional[DailyNutritionSummaryResponse])
async def get_today_nutrition_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get today's nutrition summary"""
    
    today = datetime.now().date()
    
    summary = db.query(DailyNutritionSummary).filter(
        DailyNutritionSummary.user_id == current_user.id,
        DailyNutritionSummary.date == today
    ).first()
    
    return summary

@router.get("/summary", response_model=List[DailyNutritionSummaryResponse])
async def get_nutrition_summaries(
    days: int = 7,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get nutrition summaries for specified days"""
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days-1)
    
    summaries = db.query(DailyNutritionSummary).filter(
        DailyNutritionSummary.user_id == current_user.id,
        DailyNutritionSummary.date >= start_date,
        DailyNutritionSummary.date <= end_date
    ).order_by(desc(DailyNutritionSummary.date)).all()
    
    return summaries

@router.post("/summary/calculate")
async def calculate_daily_nutrition_summary(
    date: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Calculate and store daily nutrition summary for a specific date"""
    
    if date:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
    else:
        target_date = datetime.now().date()
    
    # Get all meals for the target date
    meals = db.query(Meal).filter(
        Meal.user_id == current_user.id,
        func.date(Meal.created_at) == target_date
    ).all()
    
    # Calculate totals
    total_calories = 0
    total_protein = 0
    total_carbs = 0
    total_fat = 0
    total_fiber = 0
    total_sugar = 0
    total_sodium = 0
    
    for meal in meals:
        for food_item in meal.food_items:
            if food_item.nutrition_data:
                nutrition = food_item.nutrition_data
                # Calculate based on quantity
                quantity_factor = food_item.quantity / 100  # Assuming nutrition data is per 100g
                
                total_calories += (nutrition.calories or 0) * quantity_factor
                total_protein += (nutrition.protein or 0) * quantity_factor
                total_carbs += (nutrition.carbohydrates or 0) * quantity_factor
                total_fat += (nutrition.fat or 0) * quantity_factor
                total_fiber += (nutrition.fiber or 0) * quantity_factor
                total_sugar += (nutrition.sugar or 0) * quantity_factor
                total_sodium += (nutrition.sodium or 0) * quantity_factor
    
    # Check if summary already exists
    existing_summary = db.query(DailyNutritionSummary).filter(
        DailyNutritionSummary.user_id == current_user.id,
        DailyNutritionSummary.date == target_date
    ).first()
    
    if existing_summary:
        # Update existing summary
        existing_summary.total_calories = round(total_calories, 2)
        existing_summary.total_protein = round(total_protein, 2)
        existing_summary.total_carbohydrates = round(total_carbs, 2)
        existing_summary.total_fat = round(total_fat, 2)
        existing_summary.total_fiber = round(total_fiber, 2)
        existing_summary.total_sugar = round(total_sugar, 2)
        existing_summary.total_sodium = round(total_sodium, 2)
        existing_summary.meal_count = len(meals)
        
        db.commit()
        db.refresh(existing_summary)
        
        return existing_summary
    else:
        # Create new summary
        new_summary = DailyNutritionSummary(
            user_id=current_user.id,
            date=target_date,
            total_calories=round(total_calories, 2),
            total_protein=round(total_protein, 2),
            total_carbohydrates=round(total_carbs, 2),
            total_fat=round(total_fat, 2),
            total_fiber=round(total_fiber, 2),
            total_sugar=round(total_sugar, 2),
            total_sodium=round(total_sodium, 2),
            meal_count=len(meals)
        )
        
        db.add(new_summary)
        db.commit()
        db.refresh(new_summary)
        
        return new_summary

@router.get("/analytics/trends")
async def get_nutrition_trends(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get nutrition trends and analytics"""
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days-1)
    
    summaries = db.query(DailyNutritionSummary).filter(
        DailyNutritionSummary.user_id == current_user.id,
        DailyNutritionSummary.date >= start_date,
        DailyNutritionSummary.date <= end_date
    ).order_by(DailyNutritionSummary.date).all()
    
    if not summaries:
        return {
            "averages": {},
            "trends": [],
            "insights": "No nutrition data available for the selected period."
        }
    
    # Calculate averages
    avg_calories = sum(s.total_calories for s in summaries) / len(summaries)
    avg_protein = sum(s.total_protein for s in summaries) / len(summaries)
    avg_carbs = sum(s.total_carbohydrates for s in summaries) / len(summaries)
    avg_fat = sum(s.total_fat for s in summaries) / len(summaries)
    avg_fiber = sum(s.total_fiber for s in summaries) / len(summaries)
    
    # Calculate trends (simple comparison of first half vs second half)
    mid_point = len(summaries) // 2
    first_half = summaries[:mid_point]
    second_half = summaries[mid_point:]
    
    trends = {}
    if first_half and second_half:
        first_avg_calories = sum(s.total_calories for s in first_half) / len(first_half)
        second_avg_calories = sum(s.total_calories for s in second_half) / len(second_half)
        
        calorie_trend = "increasing" if second_avg_calories > first_avg_calories else "decreasing"
        trends["calories"] = {
            "direction": calorie_trend,
            "change_percent": round(((second_avg_calories - first_avg_calories) / first_avg_calories) * 100, 1)
        }
    
    # Generate insights
    insights = []
    if avg_calories < 1200:
        insights.append("Your calorie intake might be too low. Consider consulting a nutritionist.")
    elif avg_calories > 2500:
        insights.append("Your calorie intake is quite high. Consider portion control.")
    
    if avg_protein < 50:
        insights.append("Consider increasing protein intake for better muscle health.")
    
    if avg_fiber < 25:
        insights.append("Increase fiber intake with more fruits and vegetables.")
    
    return {
        "averages": {
            "calories": round(avg_calories, 1),
            "protein": round(avg_protein, 1),
            "carbohydrates": round(avg_carbs, 1),
            "fat": round(avg_fat, 1),
            "fiber": round(avg_fiber, 1)
        },
        "trends": trends,
        "insights": " ".join(insights) if insights else "Your nutrition looks balanced!",
        "period": {
            "start_date": start_date,
            "end_date": end_date,
            "days": days,
            "data_points": len(summaries)
        }
    }

@router.get("/goals/progress")
async def get_nutrition_goals_progress(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get progress towards active nutrition goals"""
    
    # Get active goals
    active_goals = db.query(NutritionGoal).filter(
        NutritionGoal.user_id == current_user.id,
        NutritionGoal.is_active == True
    ).all()
    
    # Get today's nutrition summary
    today = datetime.now().date()
    today_summary = db.query(DailyNutritionSummary).filter(
        DailyNutritionSummary.user_id == current_user.id,
        DailyNutritionSummary.date == today
    ).first()
    
    progress = []
    
    for goal in active_goals:
        goal_progress = {
            "goal_id": goal.id,
            "goal_type": goal.goal_type,
            "target_value": goal.target_value,
            "current_value": 0,
            "progress_percentage": 0,
            "status": "not_started"
        }
        
        if today_summary:
            # Map goal types to summary fields
            field_mapping = {
                "calories": "total_calories",
                "protein": "total_protein",
                "carbohydrates": "total_carbohydrates",
                "fat": "total_fat",
                "fiber": "total_fiber"
            }
            
            if goal.goal_type in field_mapping:
                current_value = getattr(today_summary, field_mapping[goal.goal_type], 0)
                goal_progress["current_value"] = current_value
                
                if goal.target_value > 0:
                    progress_percentage = (current_value / goal.target_value) * 100
                    goal_progress["progress_percentage"] = min(round(progress_percentage, 1), 100)
                    
                    if progress_percentage >= 100:
                        goal_progress["status"] = "achieved"
                    elif progress_percentage >= 50:
                        goal_progress["status"] = "on_track"
                    elif progress_percentage > 0:
                        goal_progress["status"] = "started"
        
        progress.append(goal_progress)
    
    return {
        "date": today,
        "goals_progress": progress,
        "summary": {
            "total_goals": len(active_goals),
            "achieved_goals": len([p for p in progress if p["status"] == "achieved"]),
            "on_track_goals": len([p for p in progress if p["status"] == "on_track"])
        }
    }