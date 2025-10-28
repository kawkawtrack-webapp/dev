#!/usr/bin/env python3
"""
Database seeding script
Run this to populate the database with sample data for testing
"""

import os
import sys
from datetime import datetime, timedelta
from sqlalchemy.orm import sessionmaker
from db.database import engine
from models import (
    User, Badge, Meal, MealImage, FoodItem, NutritionData,
    UserHealthMetric, NutritionGoal, DailyNutritionSummary,
    MoodTracking, WaterIntake, ExerciseActivity, UserBadge, UserPreference
)
import hashlib

def hash_password(password: str) -> str:
    # Simple hash for demo purposes - in production, use proper bcrypt
    return hashlib.sha256(password.encode()).hexdigest()

def seed_database():
    """Populate database with sample data"""
    print("Seeding database with sample data...")
    
    # Create session
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        # Create sample user
        sample_user = User(
            username="demo_user",
            email="demo@kkt.com",
            hashed_password=hash_password("demo123"),
            first_name="Demo",
            last_name="User",
            date_of_birth=datetime(1990, 5, 15),
            gender="male",
            phone_number="+1234567890",
            height=175.0,
            weight=70.0,
            activity_level="moderate",
            health_goals="weight_loss,muscle_gain",
            dietary_preferences="balanced",
            allergies="none",
            medical_conditions="none",
            avatar_url="https://example.com/avatar.jpg",
            pdpa_consent=True,
            pdpa_consent_date=datetime.now(),
            marketing_consent=True,
            data_processing_consent=True,
            is_active=True,
            is_verified=True
        )
        db.add(sample_user)
        db.commit()
        db.refresh(sample_user)
        
        # Create user preferences
        user_prefs = UserPreference(
            user_id=sample_user.id,
            theme="light",
            notifications_enabled=True,
            meal_reminders=True,
            water_reminders=True,
            weekly_reports=True,
            data_sharing=False,
            measurement_units="metric",
            first_day_of_week="monday"
        )
        db.add(user_prefs)
        
        # Create nutrition goals
        nutrition_goal = NutritionGoal(
            user_id=sample_user.id,
            target_calories=2000.0,
            target_protein=150.0,
            target_carbohydrates=250.0,
            target_fat=67.0,
            target_fiber=25.0,
            target_sodium=2300.0,
            target_water=2.5
        )
        db.add(nutrition_goal)
        
        # Create sample health metrics for the last 7 days
        for i in range(7):
            date = datetime.now() - timedelta(days=i)
            health_metric = UserHealthMetric(
                user_id=sample_user.id,
                date=date,
                weight=70.0 - (i * 0.1),  # Gradual weight loss
                body_fat_percentage=15.0 + (i * 0.1),
                muscle_mass=55.0 + (i * 0.05),
                water_percentage=60.0,
                bmr=1800.0,
                heart_rate=72 + (i % 5),
                sleep_hours=7.5 + (i % 2),
                stress_level=3 + (i % 4),
                energy_level=7 + (i % 3)
            )
            db.add(health_metric)
        
        # Create sample mood tracking for the last 7 days
        moods = ["happy", "energetic", "calm", "focused", "relaxed", "motivated", "content"]
        for i in range(7):
            timestamp = datetime.now() - timedelta(days=i, hours=i*2)
            mood_entry = MoodTracking(
                user_id=sample_user.id,
                timestamp=timestamp,
                mood_score=7 + (i % 3),
                energy_level=6 + (i % 4),
                stress_level=3 + (i % 3),
                sleep_quality=7 + (i % 2),
                mood_tags=f'["{moods[i]}"]',
                trigger_factors='["exercise", "good_food"]',
                context="morning" if i % 2 == 0 else "evening"
            )
            db.add(mood_entry)
        
        # Create sample water intake for today
        for i in range(6):  # 6 glasses throughout the day
            water_entry = WaterIntake(
                user_id=sample_user.id,
                timestamp=datetime.now() - timedelta(hours=i*2),
                amount=250.0,  # 250ml per glass
                source="water",
                temperature="room"
            )
            db.add(water_entry)
        
        # Create sample exercise activities
        exercises = [
            {"name": "Morning Run", "type": "cardio", "duration": 30, "calories": 300, "intensity": "moderate"},
            {"name": "Weight Training", "type": "strength", "duration": 45, "calories": 250, "intensity": "high"},
            {"name": "Yoga Session", "type": "flexibility", "duration": 60, "calories": 150, "intensity": "low"},
            {"name": "Cycling", "type": "cardio", "duration": 40, "calories": 350, "intensity": "moderate"},
        ]
        
        for i, exercise in enumerate(exercises):
            exercise_entry = ExerciseActivity(
                user_id=sample_user.id,
                activity_name=exercise["name"],
                activity_type=exercise["type"],
                duration_minutes=exercise["duration"],
                calories_burned=exercise["calories"],
                intensity=exercise["intensity"],
                date=datetime.now() - timedelta(days=i)
            )
            db.add(exercise_entry)
        
        # Create sample badges
        badges_data = [
            {"name": "First Meal", "description": "Logged your first meal", "icon": "🍽️", "category": "milestone"},
            {"name": "Week Warrior", "description": "Logged meals for 7 consecutive days", "icon": "🗓️", "category": "consistency"},
            {"name": "Hydration Hero", "description": "Met daily water goal for 5 days", "icon": "💧", "category": "health"},
            {"name": "Fitness Fanatic", "description": "Completed 10 workouts", "icon": "💪", "category": "exercise"},
            {"name": "Mood Master", "description": "Tracked mood for 30 days", "icon": "😊", "category": "wellness"},
        ]
        
        for badge_data in badges_data:
            badge = Badge(
                name=badge_data["name"],
                description=badge_data["description"],
                icon=badge_data["icon"],
                category=badge_data["category"],
                rarity="common",
                progress=0,
                total=100,
                unlocked=0
            )
            db.add(badge)
            db.commit()
            db.refresh(badge)
            
            # Award first 3 badges to user
            if badge.id <= 3:
                user_badge = UserBadge(
                    user_id=sample_user.id,
                    badge_id=badge.id,
                    earned_at=datetime.now() - timedelta(days=badge.id),
                    progress=1.0,
                    is_active=True
                )
                db.add(user_badge)
        
        # Create sample daily nutrition summaries
        for i in range(7):
            date = datetime.now() - timedelta(days=i)
            daily_summary = DailyNutritionSummary(
                user_id=sample_user.id,
                date=date,
                total_calories=1800 + (i * 50),
                total_protein=120 + (i * 5),
                total_carbohydrates=200 + (i * 10),
                total_fat=60 + (i * 2),
                total_fiber=20 + (i * 1),
                total_sodium=2000 + (i * 50),
                water_intake=2.0 + (i * 0.2),
                meal_count=3 + (i % 2)
            )
            db.add(daily_summary)
        
        # Create sample food items
        food_items_data = [
            {"name": "Grilled Chicken Breast", "brand": "Fresh", "serving_size": "100g", "calories_per_serving": 165},
            {"name": "Brown Rice", "brand": "Organic", "serving_size": "100g", "calories_per_serving": 111},
            {"name": "Broccoli", "brand": "Fresh", "serving_size": "100g", "calories_per_serving": 34},
            {"name": "Salmon Fillet", "brand": "Fresh", "serving_size": "100g", "calories_per_serving": 208},
            {"name": "Sweet Potato", "brand": "Organic", "serving_size": "100g", "calories_per_serving": 86},
        ]
        
        for food_data in food_items_data:
            food_item = FoodItem(
                name=food_data["name"],
                brand=food_data["brand"],
                serving_size=food_data["serving_size"],
                calories_per_serving=food_data["calories_per_serving"],
                is_verified=True
            )
            db.add(food_item)
            db.commit()
            db.refresh(food_item)
            
            # Create nutrition data for each food item
            nutrition_data = NutritionData(
                food_item_id=food_item.id,
                protein=food_data["calories_per_serving"] * 0.3 / 4,  # Rough estimate
                carbohydrates=food_data["calories_per_serving"] * 0.4 / 4,
                fat=food_data["calories_per_serving"] * 0.3 / 9,
                fiber=2.0,
                sugar=1.0,
                sodium=100.0,
                cholesterol=0.0,
                vitamin_a=0.0,
                vitamin_c=0.0,
                calcium=0.0,
                iron=0.0
            )
            db.add(nutrition_data)
        
        # Create sample meals
        meal_types = ["breakfast", "lunch", "dinner", "snack"]
        for i in range(4):
            meal = Meal(
                user_id=sample_user.id,
                meal_type=meal_types[i],
                meal_name=f"Sample {meal_types[i].title()}",
                total_calories=400 + (i * 100),
                total_protein=20 + (i * 5),
                total_carbohydrates=40 + (i * 10),
                total_fat=15 + (i * 3),
                meal_time=datetime.now() - timedelta(hours=i*4),
                notes=f"Delicious {meal_types[i]} meal"
            )
            db.add(meal)
        
        db.commit()
        print("✅ Database seeded successfully!")
        print(f"Created sample user: {sample_user.username} (ID: {sample_user.id})")
        print("Sample data includes:")
        print("  - User profile and preferences")
        print("  - 7 days of health metrics")
        print("  - 7 days of mood tracking")
        print("  - Daily water intake records")
        print("  - Exercise activities")
        print("  - Nutrition goals and summaries")
        print("  - Sample badges and achievements")
        print("  - Sample food items and meals")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
        return False
    finally:
        db.close()
    
    return True

def main():
    """Main function for seeding database"""
    return seed_database()

if __name__ == "__main__":
    seed_database()