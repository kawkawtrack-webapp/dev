#!/usr/bin/env python3
"""
Script to create shaidan@kkt.com user and populate comprehensive mock data
"""

import sys
sys.path.append('.')

from database import get_db
from models import *
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from datetime import datetime, timedelta
import random
import json

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def create_shaidan_user(db: Session):
    """Create the shaidan@kkt.com user"""
    print("👤 Creating user: shaidan@kkt.com")
    
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == "shaidan@kkt.com").first()
    if existing_user:
        print("⚠️  User shaidan@kkt.com already exists, updating...")
        user = existing_user
    else:
        user = User(
            username="shaidan",
            email="shaidan@kkt.com",
            hashed_password=hash_password("password123"),  # Default password
            first_name="Shaidan",
            last_name="KKT",
            gender="prefer_not_to_say",
            height=170.0,  # cm
            weight=70.0,   # kg
            activity_level="moderately_active",
            health_goals="maintain_weight",
            dietary_preferences="none",
            allergies=json.dumps(["none"]),
            medical_conditions=json.dumps(["none"]),
            preferred_language="en",
            timezone="Asia/Kuala_Lumpur",
            pdpa_consent=True,
            pdpa_consent_date=datetime.now(),
            marketing_consent=True,
            data_processing_consent=True,
            is_active=True,
            is_verified=True,
            is_demo_user=False,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    
    print(f"✅ User created/updated: {user.username} (ID: {user.id})")
    return user

def create_nutrition_goals(db: Session, user_id: int):
    """Create nutrition goals for the user"""
    print("🎯 Creating nutrition goals...")
    
    # Define nutrition goals
    goals_data = [
        {"goal_type": "daily_calories", "target_value": 2000, "unit": "kcal"},
        {"goal_type": "protein", "target_value": 150, "unit": "g"},
        {"goal_type": "carbs", "target_value": 250, "unit": "g"},
        {"goal_type": "fat", "target_value": 67, "unit": "g"},
        {"goal_type": "fiber", "target_value": 25, "unit": "g"},
        {"goal_type": "sugar", "target_value": 50, "unit": "g"},
        {"goal_type": "sodium", "target_value": 2300, "unit": "mg"}
    ]
    
    created_goals = []
    for goal_data in goals_data:
        # Check if goal already exists
        existing_goal = db.query(NutritionGoal).filter(
            NutritionGoal.user_id == user_id,
            NutritionGoal.goal_type == goal_data["goal_type"]
        ).first()
        
        if existing_goal:
            continue
        
        goal = NutritionGoal(
            user_id=user_id,
            goal_type=goal_data["goal_type"],
            target_value=goal_data["target_value"],
            unit=goal_data["unit"],
            is_active=True,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        db.add(goal)
        created_goals.append(goal)
    
    db.commit()
    print(f"✅ Nutrition goals created: {len(created_goals)} goals")
    return created_goals

def create_user_health_metrics(db: Session, user_id: int):
    """Create health metrics for the user"""
    print("📊 Creating health metrics...")
    
    # Define metric types
    metric_types = [
        {"type": "weight", "base_value": 70.0, "unit": "kg", "variation": 2},
        {"type": "body_fat_percentage", "base_value": 15.0, "unit": "%", "variation": 2},
        {"type": "muscle_mass", "base_value": 55.0, "unit": "kg", "variation": 1},
        {"type": "bmi", "base_value": 24.0, "unit": "kg/m²", "variation": 1}
    ]
    
    # Create metrics for the last 30 days
    base_date = datetime.now() - timedelta(days=30)
    
    for i in range(30):
        date = base_date + timedelta(days=i)
        
        for metric_info in metric_types:
            # Check if metric already exists for this date and type
            existing_metric = db.query(UserHealthMetric).filter(
                UserHealthMetric.user_id == user_id,
                UserHealthMetric.metric_type == metric_info["type"],
                UserHealthMetric.recorded_at >= date.date(),
                UserHealthMetric.recorded_at < (date + timedelta(days=1)).date()
            ).first()
            
            if existing_metric:
                continue
            
            value = metric_info["base_value"] + random.uniform(-metric_info["variation"], metric_info["variation"])
            
            metric = UserHealthMetric(
                user_id=user_id,
                metric_type=metric_info["type"],
                value=value,
                unit=metric_info["unit"],
                recorded_at=date,
                notes=f"Daily {metric_info['type']} measurement"
            )
            db.add(metric)
    
    db.commit()
    print("✅ Health metrics created for 30 days")

def create_meals_and_nutrition(db: Session, user_id: int):
    """Create meals and nutrition data"""
    print("🍽️ Creating meals and nutrition data...")
    
    meal_types = ["breakfast", "lunch", "dinner", "snack"]
    food_items = [
        {"name": "Nasi Lemak", "calories": 450, "protein": 12, "carbs": 65, "fat": 18},
        {"name": "Chicken Rice", "calories": 400, "protein": 25, "carbs": 55, "fat": 10},
        {"name": "Roti Canai", "calories": 300, "protein": 8, "carbs": 40, "fat": 12},
        {"name": "Mee Goreng", "calories": 380, "protein": 15, "carbs": 50, "fat": 14},
        {"name": "Satay", "calories": 200, "protein": 20, "carbs": 5, "fat": 12},
        {"name": "Laksa", "calories": 420, "protein": 18, "carbs": 45, "fat": 20},
        {"name": "Char Kway Teow", "calories": 500, "protein": 20, "carbs": 60, "fat": 22},
        {"name": "Banana", "calories": 105, "protein": 1, "carbs": 27, "fat": 0.3},
        {"name": "Apple", "calories": 95, "protein": 0.5, "carbs": 25, "fat": 0.3},
        {"name": "Greek Yogurt", "calories": 130, "protein": 15, "carbs": 9, "fat": 5}
    ]
    
    # Create meals for the last 14 days
    base_date = datetime.now() - timedelta(days=14)
    
    for day in range(14):
        date = base_date + timedelta(days=day)
        
        # Create 3-4 meals per day
        for meal_num in range(random.randint(3, 4)):
            meal_type = meal_types[meal_num % len(meal_types)]
            food_item = random.choice(food_items)
            
            # Check if meal already exists
            existing_meal = db.query(Meal).filter(
                Meal.user_id == user_id,
                Meal.meal_type == meal_type,
                Meal.meal_date >= date.date(),
                Meal.meal_date < (date + timedelta(days=1)).date()
            ).first()
            
            if existing_meal:
                continue
            
            meal = Meal(
                user_id=user_id,
                meal_type=meal_type,
                food_name=food_item["name"],
                quantity=1.0,
                unit="serving",
                calories=food_item["calories"],
                protein=food_item["protein"],
                carbs=food_item["carbs"],
                fat=food_item["fat"],
                fiber=random.uniform(2, 8),
                sugar=random.uniform(5, 15),
                sodium=random.uniform(200, 800),
                meal_date=date,
                created_at=date
            )
            db.add(meal)
    
    db.commit()
    print("✅ Meals and nutrition data created for 14 days")

def create_daily_nutrition_summaries(db: Session, user_id: int):
    """Create daily nutrition summaries"""
    print("📈 Creating daily nutrition summaries...")
    
    base_date = datetime.now() - timedelta(days=14)
    
    for day in range(14):
        date = base_date + timedelta(days=day)
        
        # Check if summary already exists
        existing_summary = db.query(DailyNutritionSummary).filter(
            DailyNutritionSummary.user_id == user_id,
            DailyNutritionSummary.date == date.date()
        ).first()
        
        if existing_summary:
            continue
        
        # Calculate totals from meals for this day
        daily_meals = db.query(Meal).filter(
            Meal.user_id == user_id,
            Meal.meal_date >= date.date(),
            Meal.meal_date < (date + timedelta(days=1)).date()
        ).all()
        
        total_calories = sum(meal.calories or 0 for meal in daily_meals)
        total_protein = sum(meal.protein or 0 for meal in daily_meals)
        total_carbs = sum(meal.carbs or 0 for meal in daily_meals)
        total_fat = sum(meal.fat or 0 for meal in daily_meals)
        
        summary = DailyNutritionSummary(
            user_id=user_id,
            date=date.date(),
            total_calories=total_calories,
            total_protein=total_protein,
            total_carbs=total_carbs,
            total_fat=total_fat,
            total_fiber=random.uniform(20, 30),
            total_sugar=random.uniform(40, 60),
            total_sodium=random.uniform(1500, 2500),
            created_at=date,
            updated_at=date
        )
        db.add(summary)
    
    db.commit()
    print("✅ Daily nutrition summaries created for 14 days")

def create_exercise_logs(db: Session, user_id: int):
    """Create exercise logs"""
    print("🏃 Creating exercise logs...")
    
    exercises = [
        {"name": "Running", "calories_per_min": 10},
        {"name": "Cycling", "calories_per_min": 8},
        {"name": "Swimming", "calories_per_min": 12},
        {"name": "Weight Training", "calories_per_min": 6},
        {"name": "Yoga", "calories_per_min": 3},
        {"name": "Walking", "calories_per_min": 4},
        {"name": "Basketball", "calories_per_min": 9},
        {"name": "Tennis", "calories_per_min": 8}
    ]
    
    base_date = datetime.now() - timedelta(days=14)
    
    for day in range(14):
        # Not every day has exercise
        if random.random() < 0.7:  # 70% chance of exercise
            date = base_date + timedelta(days=day)
            exercise = random.choice(exercises)
            duration = random.randint(20, 90)  # minutes
            
            # Check if exercise already exists
            existing_exercise = db.query(ExerciseLog).filter(
                ExerciseLog.user_id == user_id,
                ExerciseLog.exercise_date == date.date()
            ).first()
            
            if existing_exercise:
                continue
            
            exercise_log = ExerciseLog(
                user_id=user_id,
                exercise_type=exercise["name"],
                duration_minutes=duration,
                calories_burned=duration * exercise["calories_per_min"],
                intensity="moderate",
                notes=f"Great {exercise['name'].lower()} session!",
                exercise_date=date,
                recorded_at=date
            )
            db.add(exercise_log)
    
    db.commit()
    print("✅ Exercise logs created for 14 days")

def create_mood_tracking(db: Session, user_id: int):
    """Create mood tracking data"""
    print("😊 Creating mood tracking data...")
    
    mood_tags_options = [
        ["happy", "energetic"],
        ["calm", "relaxed"],
        ["stressed", "anxious"],
        ["tired", "sleepy"],
        ["motivated", "productive"],
        ["sad", "down"],
        ["excited", "enthusiastic"]
    ]
    
    mood_notes = [
        "Feeling great today!",
        "Had a good workout",
        "Stressed about work",
        "Relaxing day",
        "Productive morning",
        "Tired but satisfied",
        "Energetic and motivated"
    ]
    
    base_date = datetime.now() - timedelta(days=14)
    
    for day in range(14):
        date = base_date + timedelta(days=day)
        
        # Check if mood already exists
        existing_mood = db.query(MoodTracking).filter(
            MoodTracking.user_id == user_id,
            MoodTracking.recorded_at >= date.date(),
            MoodTracking.recorded_at < (date + timedelta(days=1)).date()
        ).first()
        
        if existing_mood:
            continue
        
        mood = MoodTracking(
            user_id=user_id,
            mood_score=random.randint(1, 10),
            mood_tags=json.dumps(random.choice(mood_tags_options)),
            energy_level=random.randint(1, 10),
            stress_level=random.randint(1, 10),
            sleep_quality=random.randint(1, 10),
            notes=random.choice(mood_notes),
            recorded_at=date
        )
        db.add(mood)
    
    db.commit()
    print("✅ Mood tracking data created for 14 days")

def create_sleep_tracking(db: Session, user_id: int):
    """Create sleep tracking data"""
    print("😴 Creating sleep tracking data...")
    
    base_date = datetime.now() - timedelta(days=14)
    
    for day in range(14):
        date = base_date + timedelta(days=day)
        
        # Check if sleep data already exists
        existing_sleep = db.query(SleepTracking).filter(
            SleepTracking.user_id == user_id,
            SleepTracking.sleep_date == date.date()
        ).first()
        
        if existing_sleep:
            continue
        
        bedtime = date.replace(hour=22, minute=random.randint(0, 59))
        wake_time = (date + timedelta(days=1)).replace(hour=random.randint(6, 8), minute=random.randint(0, 59))
        duration = (wake_time - bedtime).total_seconds() / 3600  # hours
        
        sleep = SleepTracking(
            user_id=user_id,
            bedtime=bedtime,
            wake_time=wake_time,
            duration_hours=duration,
            quality_score=random.randint(1, 10),
            notes=f"Slept for {duration:.1f} hours",
            sleep_date=date,
            recorded_at=date
        )
        db.add(sleep)
    
    db.commit()
    print("✅ Sleep tracking data created for 14 days")

def create_water_intake(db: Session, user_id: int):
    """Create water intake data"""
    print("💧 Creating water intake data...")
    
    base_date = datetime.now() - timedelta(days=14)
    
    for day in range(14):
        date = base_date + timedelta(days=day)
        
        # Check if water intake already exists
        existing_water = db.query(WaterIntake).filter(
            WaterIntake.user_id == user_id,
            WaterIntake.date == date.date()
        ).first()
        
        if existing_water:
            continue
        
        water = WaterIntake(
            user_id=user_id,
            amount_ml=random.randint(1500, 3000),  # 1.5L to 3L
            date=date,
            recorded_at=date
        )
        db.add(water)
    
    db.commit()
    print("✅ Water intake data created for 14 days")

def create_badges_and_user_badges(db: Session, user_id: int):
    """Create badges and assign some to user"""
    print("🏆 Creating badges and user achievements...")
    
    # Create badges if they don't exist with proper database schema
    badge_data = [
        {
            "name": "First Meal",
            "description": "Logged your first meal",
            "icon_url": "🍽️",
            "category": "nutrition",
            "criteria": "Log first meal",
            "points": 10,
            "is_active": True
        },
        {
            "name": "Week Warrior",
            "description": "Logged meals for 7 consecutive days",
            "icon_url": "⚔️",
            "category": "consistency",
            "criteria": "7 consecutive days of meal logging",
            "points": 50,
            "is_active": True
        },
        {
            "name": "Hydration Hero",
            "description": "Drank 2L+ water for 5 days",
            "icon_url": "💧",
            "category": "hydration",
            "criteria": "Drink 2L+ water for 5 days",
            "points": 30,
            "is_active": True
        },
        {
            "name": "Exercise Enthusiast",
            "description": "Completed 10 workouts",
            "icon_url": "🏃",
            "category": "fitness",
            "criteria": "Complete 10 workouts",
            "points": 40,
            "is_active": True
        },
        {
            "name": "Sleep Champion",
            "description": "Got 8+ hours sleep for 7 days",
            "icon_url": "😴",
            "category": "sleep",
            "criteria": "Get 8+ hours sleep for 7 days",
            "points": 35,
            "is_active": True
        },
        {
            "name": "Mood Master",
            "description": "Tracked mood for 14 consecutive days",
            "icon_url": "😊",
            "category": "wellness",
            "criteria": "Track mood for 14 consecutive days",
            "points": 45,
            "is_active": True
        }
    ]
    
    created_badges = []
    for badge_info in badge_data:
        existing_badge = db.query(Badge).filter(Badge.name == badge_info["name"]).first()
        if not existing_badge:
            # Create badge using raw SQL since the model doesn't match the schema
            from sqlalchemy import text
            result = db.execute(text("""
                INSERT INTO badges (name, description, icon_url, category, criteria, points, is_active, created_at)
                VALUES (:name, :description, :icon_url, :category, :criteria, :points, :is_active, :created_at)
                RETURNING id
            """), {
                "name": badge_info["name"],
                "description": badge_info["description"],
                "icon_url": badge_info["icon_url"],
                "category": badge_info["category"],
                "criteria": badge_info["criteria"],
                "points": badge_info["points"],
                "is_active": badge_info["is_active"],
                "created_at": datetime.now()
            })
            badge_id = result.scalar()
            db.commit()
            
            # Create a mock badge object for consistency
            class MockBadge:
                def __init__(self, id):
                    self.id = id
            created_badges.append(MockBadge(badge_id))
        else:
            created_badges.append(existing_badge)
    
    # Assign some badges to user
    for badge in created_badges[:3]:  # Give first 3 badges
        existing_user_badge = db.query(UserBadge).filter(
            UserBadge.user_id == user_id,
            UserBadge.badge_id == badge.id
        ).first()
        
        if not existing_user_badge:
            user_badge = UserBadge(
                user_id=user_id,
                badge_id=badge.id,
                awarded_at=datetime.now() - timedelta(days=random.randint(1, 10))
            )
            db.add(user_badge)
    
    db.commit()
    print("✅ Badges and user achievements created")

def main():
    """Main function to create user and all mock data"""
    print("🚀 Starting user creation and mock data population...")
    print("=" * 60)
    
    try:
        db = next(get_db())
        
        # 1. Create the user
        user = create_shaidan_user(db)
        user_id = user.id
        
        # 2. Create all related data
        create_nutrition_goals(db, user_id)
        create_user_health_metrics(db, user_id)
        create_meals_and_nutrition(db, user_id)
        create_daily_nutrition_summaries(db, user_id)
        create_exercise_logs(db, user_id)
        create_mood_tracking(db, user_id)
        create_sleep_tracking(db, user_id)
        create_water_intake(db, user_id)
        create_badges_and_user_badges(db, user_id)
        
        db.close()
        
        print("=" * 60)
        print("🎉 SUCCESS! User and mock data created successfully!")
        print(f"👤 User: shaidan@kkt.com (password: password123)")
        print(f"🆔 User ID: {user_id}")
        print("📊 Mock data includes:")
        print("   • Nutrition goals")
        print("   • 30 days of health metrics")
        print("   • 14 days of meals and nutrition")
        print("   • Daily nutrition summaries")
        print("   • Exercise logs")
        print("   • Mood tracking")
        print("   • Sleep tracking")
        print("   • Water intake")
        print("   • Badges and achievements")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()