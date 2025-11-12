#!/usr/bin/env python3
"""
Comprehensive Mock Data Generator for KawKawTrack
Creates 15 diverse users with realistic profiles and comprehensive data
"""

import os
import sys
import random
from datetime import datetime, timedelta, date
from decimal import Decimal
import json

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.orm import sessionmaker
from database import engine
from models import (
    User, Badge, UserBadge, Meal, UserHealthMetric, 
    NutritionGoal, DailyNutritionSummary, MoodTracking, 
    WaterIntake, ExerciseLog, SleepTracking
)
from passlib.context import CryptContext

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Hash password using bcrypt"""
    return pwd_context.hash(password)

# Diverse user profiles
USER_PROFILES = [
    {
        "username": "alex_chen",
        "email": "alex.chen@email.com",
        "first_name": "Alex",
        "last_name": "Chen",
        "date_of_birth": datetime(1992, 3, 15),
        "gender": "male",
        "phone_number": "+60123456789",
        "height": 175.0,
        "weight": 72.0,
        "activity_level": "active",
        "health_goals": "muscle_gain,fitness",
        "dietary_preferences": "balanced",
        "allergies": "none",
        "medical_conditions": "none"
    },
    {
        "username": "sarah_johnson",
        "email": "sarah.johnson@email.com",
        "first_name": "Sarah",
        "last_name": "Johnson",
        "date_of_birth": datetime(1988, 7, 22),
        "gender": "female",
        "phone_number": "+60123456790",
        "height": 165.0,
        "weight": 58.0,
        "activity_level": "moderate",
        "health_goals": "weight_loss,wellness",
        "dietary_preferences": "vegetarian",
        "allergies": "nuts",
        "medical_conditions": "none"
    },
    {
        "username": "raj_patel",
        "email": "raj.patel@email.com",
        "first_name": "Raj",
        "last_name": "Patel",
        "date_of_birth": datetime(1985, 11, 8),
        "gender": "male",
        "phone_number": "+60123456791",
        "height": 170.0,
        "weight": 78.0,
        "activity_level": "low",
        "health_goals": "weight_loss,health",
        "dietary_preferences": "vegetarian",
        "allergies": "dairy",
        "medical_conditions": "diabetes"
    },
    {
        "username": "maria_garcia",
        "email": "maria.garcia@email.com",
        "first_name": "Maria",
        "last_name": "Garcia",
        "date_of_birth": datetime(1995, 2, 14),
        "gender": "female",
        "phone_number": "+60123456792",
        "height": 160.0,
        "weight": 55.0,
        "activity_level": "very_active",
        "health_goals": "fitness,muscle_gain",
        "dietary_preferences": "keto",
        "allergies": "gluten",
        "medical_conditions": "none"
    },
    {
        "username": "david_kim",
        "email": "david.kim@email.com",
        "first_name": "David",
        "last_name": "Kim",
        "date_of_birth": datetime(1990, 9, 30),
        "gender": "male",
        "phone_number": "+60123456793",
        "height": 178.0,
        "weight": 75.0,
        "activity_level": "active",
        "health_goals": "maintenance,wellness",
        "dietary_preferences": "balanced",
        "allergies": "shellfish",
        "medical_conditions": "none"
    },
    {
        "username": "emma_wilson",
        "email": "emma.wilson@email.com",
        "first_name": "Emma",
        "last_name": "Wilson",
        "date_of_birth": datetime(1993, 6, 18),
        "gender": "female",
        "phone_number": "+60123456794",
        "height": 168.0,
        "weight": 62.0,
        "activity_level": "moderate",
        "health_goals": "wellness,fitness",
        "dietary_preferences": "mediterranean",
        "allergies": "none",
        "medical_conditions": "none"
    },
    {
        "username": "james_brown",
        "email": "james.brown@email.com",
        "first_name": "James",
        "last_name": "Brown",
        "date_of_birth": datetime(1987, 12, 5),
        "gender": "male",
        "phone_number": "+60123456795",
        "height": 182.0,
        "weight": 85.0,
        "activity_level": "very_active",
        "health_goals": "muscle_gain,strength",
        "dietary_preferences": "high_protein",
        "allergies": "none",
        "medical_conditions": "none"
    },
    {
        "username": "lisa_tan",
        "email": "lisa.tan@email.com",
        "first_name": "Lisa",
        "last_name": "Tan",
        "date_of_birth": datetime(1991, 4, 12),
        "gender": "female",
        "phone_number": "+60123456796",
        "height": 162.0,
        "weight": 52.0,
        "activity_level": "low",
        "health_goals": "weight_gain,health",
        "dietary_preferences": "balanced",
        "allergies": "eggs",
        "medical_conditions": "anemia"
    },
    {
        "username": "michael_lee",
        "email": "michael.lee@email.com",
        "first_name": "Michael",
        "last_name": "Lee",
        "date_of_birth": datetime(1989, 8, 25),
        "gender": "male",
        "phone_number": "+60123456797",
        "height": 176.0,
        "weight": 70.0,
        "activity_level": "active",
        "health_goals": "fitness,endurance",
        "dietary_preferences": "paleo",
        "allergies": "soy",
        "medical_conditions": "none"
    },
    {
        "username": "anna_rodriguez",
        "email": "anna.rodriguez@email.com",
        "first_name": "Anna",
        "last_name": "Rodriguez",
        "date_of_birth": datetime(1994, 1, 7),
        "gender": "female",
        "phone_number": "+60123456798",
        "height": 158.0,
        "weight": 50.0,
        "activity_level": "moderate",
        "health_goals": "weight_gain,wellness",
        "dietary_preferences": "vegan",
        "allergies": "none",
        "medical_conditions": "none"
    },
    {
        "username": "robert_singh",
        "email": "robert.singh@email.com",
        "first_name": "Robert",
        "last_name": "Singh",
        "date_of_birth": datetime(1986, 10, 16),
        "gender": "male",
        "phone_number": "+60123456799",
        "height": 174.0,
        "weight": 80.0,
        "activity_level": "low",
        "health_goals": "weight_loss,health",
        "dietary_preferences": "low_carb",
        "allergies": "none",
        "medical_conditions": "hypertension"
    },
    {
        "username": "sophie_martin",
        "email": "sophie.martin@email.com",
        "first_name": "Sophie",
        "last_name": "Martin",
        "date_of_birth": datetime(1996, 5, 3),
        "gender": "female",
        "phone_number": "+60123456800",
        "height": 166.0,
        "weight": 60.0,
        "activity_level": "very_active",
        "health_goals": "fitness,competition",
        "dietary_preferences": "high_protein",
        "allergies": "lactose",
        "medical_conditions": "none"
    },
    {
        "username": "kevin_wong",
        "email": "kevin.wong@email.com",
        "first_name": "Kevin",
        "last_name": "Wong",
        "date_of_birth": datetime(1992, 9, 11),
        "gender": "male",
        "phone_number": "+60123456801",
        "height": 172.0,
        "weight": 68.0,
        "activity_level": "moderate",
        "health_goals": "maintenance,wellness",
        "dietary_preferences": "balanced",
        "allergies": "none",
        "medical_conditions": "none"
    },
    {
        "username": "nina_petrov",
        "email": "nina.petrov@email.com",
        "first_name": "Nina",
        "last_name": "Petrov",
        "date_of_birth": datetime(1990, 12, 28),
        "gender": "female",
        "phone_number": "+60123456802",
        "height": 164.0,
        "weight": 56.0,
        "activity_level": "active",
        "health_goals": "wellness,flexibility",
        "dietary_preferences": "mediterranean",
        "allergies": "none",
        "medical_conditions": "none"
    },
    {
        "username": "carlos_santos",
        "email": "carlos.santos@email.com",
        "first_name": "Carlos",
        "last_name": "Santos",
        "date_of_birth": datetime(1988, 3, 20),
        "gender": "male",
        "phone_number": "+60123456803",
        "height": 180.0,
        "weight": 82.0,
        "activity_level": "active",
        "health_goals": "muscle_gain,strength",
        "dietary_preferences": "balanced",
        "allergies": "none",
        "medical_conditions": "none"
    }
]

# Malaysian food items for realistic meal data
MALAYSIAN_FOODS = [
    {"name": "Nasi Lemak", "calories": 450, "protein": 12, "carbs": 65, "fat": 18},
    {"name": "Char Kway Teow", "calories": 520, "protein": 15, "carbs": 58, "fat": 25},
    {"name": "Rendang Beef", "calories": 380, "protein": 28, "carbs": 8, "fat": 26},
    {"name": "Laksa", "calories": 420, "protein": 18, "carbs": 45, "fat": 20},
    {"name": "Satay Chicken", "calories": 280, "protein": 25, "carbs": 5, "fat": 18},
    {"name": "Roti Canai", "calories": 300, "protein": 8, "carbs": 35, "fat": 15},
    {"name": "Mee Goreng", "calories": 480, "protein": 16, "carbs": 55, "fat": 22},
    {"name": "Teh Tarik", "calories": 120, "protein": 3, "carbs": 18, "fat": 4},
    {"name": "Cendol", "calories": 250, "protein": 2, "carbs": 45, "fat": 8},
    {"name": "Ayam Penyet", "calories": 350, "protein": 30, "carbs": 12, "fat": 20}
]

def create_user(session, profile):
    """Create a user with the given profile"""
    user = User(
        username=profile["username"],
        email=profile["email"],
        hashed_password=hash_password("password123"),
        first_name=profile["first_name"],
        last_name=profile["last_name"],
        date_of_birth=profile["date_of_birth"],
        gender=profile["gender"],
        phone_number=profile["phone_number"],
        height=profile["height"],
        weight=profile["weight"],
        activity_level=profile["activity_level"],
        health_goals=profile["health_goals"],
        dietary_preferences=profile["dietary_preferences"],
        allergies=profile["allergies"],
        medical_conditions=profile["medical_conditions"],
        avatar_url=f"https://api.dicebear.com/7.x/avataaars/svg?seed={profile['username']}",
        pdpa_consent=True,
        pdpa_consent_date=datetime.now(),
        marketing_consent=random.choice([True, False]),
        data_processing_consent=True,
        is_active=True,
        is_verified=True,
        created_at=datetime.now() - timedelta(days=random.randint(30, 365))
    )
    
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def create_nutrition_goals(session, user):
    """Create nutrition goals for a user"""
    # Calculate BMR and daily calorie needs
    if user.gender == "male":
        bmr = 88.362 + (13.397 * user.weight) + (4.799 * user.height) - (5.677 * ((datetime.now() - user.date_of_birth).days / 365.25))
    else:
        bmr = 447.593 + (9.247 * user.weight) + (3.098 * user.height) - (4.330 * ((datetime.now() - user.date_of_birth).days / 365.25))
    
    activity_multipliers = {
        "low": 1.2,
        "moderate": 1.55,
        "active": 1.725,
        "very_active": 1.9
    }
    
    daily_calories = int(bmr * activity_multipliers.get(user.activity_level, 1.55))
    
    # Adjust based on goals
    if "weight_loss" in user.health_goals:
        daily_calories -= 300
    elif "weight_gain" in user.health_goals:
        daily_calories += 300
    elif "muscle_gain" in user.health_goals:
        daily_calories += 200
    
    # Create multiple nutrition goals (calories, protein, carbs, fat)
    goals_data = [
        {"goal_type": "daily_calories", "target_value": daily_calories, "unit": "kcal"},
        {"goal_type": "daily_protein", "target_value": int(user.weight * 1.6), "unit": "g"},
        {"goal_type": "daily_carbs", "target_value": int(daily_calories * 0.45 / 4), "unit": "g"},
        {"goal_type": "daily_fat", "target_value": int(daily_calories * 0.25 / 9), "unit": "g"},
        {"goal_type": "daily_fiber", "target_value": 25, "unit": "g"},
        {"goal_type": "daily_sodium", "target_value": 2300, "unit": "mg"}
    ]
    
    for goal_data in goals_data:
        goal = NutritionGoal(
            user_id=user.id,
            goal_type=goal_data["goal_type"],
            target_value=goal_data["target_value"],
            unit=goal_data["unit"],
            is_active=True,
            created_at=datetime.now() - timedelta(days=random.randint(1, 30))
        )
        session.add(goal)
    
    session.commit()
    return goals_data

def create_meals_and_nutrition(session, user, days=30):
    """Create meals and daily nutrition summaries for a user"""
    for i in range(days):
        meal_date = date.today() - timedelta(days=i)
        
        # Create 2-4 meals per day
        num_meals = random.randint(2, 4)
        daily_calories = 0
        daily_protein = 0
        daily_carbs = 0
        daily_fat = 0
        
        for meal_num in range(num_meals):
            food_item = random.choice(MALAYSIAN_FOODS)
            portion_size = random.uniform(0.7, 1.5)  # Vary portion sizes
            
            meal = Meal(
                user_id=user.id,
                food_name=food_item["name"],
                calories=int(food_item["calories"] * portion_size),
                protein=round(food_item["protein"] * portion_size, 1),
                carbs=round(food_item["carbs"] * portion_size, 1),
                fat=round(food_item["fat"] * portion_size, 1),
                fiber=round(random.uniform(2, 8) * portion_size, 1),
                sugar=round(random.uniform(5, 15) * portion_size, 1),
                sodium=round(random.uniform(200, 800) * portion_size, 1),
                meal_date=meal_date,
                meal_type=["breakfast", "lunch", "dinner", "snack"][meal_num % 4],
                quantity=round(portion_size, 1),
                unit="serving",
                created_at=datetime.combine(meal_date, datetime.min.time()) + timedelta(hours=random.randint(6, 22))
            )
            
            session.add(meal)
            
            daily_calories += meal.calories
            daily_protein += meal.protein
            daily_carbs += meal.carbs
            daily_fat += meal.fat
        
        # Create daily nutrition summary
        summary = DailyNutritionSummary(
            user_id=user.id,
            date=meal_date,
            total_calories=daily_calories,
            total_protein=daily_protein,
            total_carbs=daily_carbs,
            total_fat=daily_fat,
            total_fiber=round(random.uniform(15, 35), 1),
            total_sugar=round(random.uniform(20, 60), 1),
            total_sodium=round(random.uniform(1500, 3000), 1),
            created_at=datetime.combine(meal_date, datetime.min.time()) + timedelta(hours=23, minutes=59)
        )
        
        session.add(summary)
    
    session.commit()

def create_health_metrics(session, user, days=30):
    """Create health metrics for a user"""
    base_weight = user.weight
    
    for i in range(days):
        metric_date = datetime.now() - timedelta(days=i)
        
        # Weight tracking with realistic variation
        weight_variation = random.uniform(-0.5, 0.5)
        if "weight_loss" in user.health_goals:
            weight_trend = -0.1 * (days - i) / days  # Gradual weight loss
        elif "weight_gain" in user.health_goals:
            weight_trend = 0.1 * (days - i) / days  # Gradual weight gain
        else:
            weight_trend = 0
        
        current_weight = base_weight + weight_trend + weight_variation
        
        weight_metric = UserHealthMetric(
            user_id=user.id,
            metric_type="weight",
            value=round(current_weight, 1),
            unit="kg",
            recorded_at=metric_date
        )
        session.add(weight_metric)
        
        # BMI calculation
        bmi = current_weight / ((user.height / 100) ** 2)
        bmi_metric = UserHealthMetric(
            user_id=user.id,
            metric_type="bmi",
            value=round(bmi, 1),
            unit="kg/m²",
            recorded_at=metric_date
        )
        session.add(bmi_metric)
        
        # Body fat percentage (estimated)
        if user.gender == "male":
            body_fat = random.uniform(10, 25)
        else:
            body_fat = random.uniform(16, 30)
        
        body_fat_metric = UserHealthMetric(
            user_id=user.id,
            metric_type="body_fat",
            value=round(body_fat, 1),
            unit="%",
            recorded_at=metric_date
        )
        session.add(body_fat_metric)
    
    session.commit()

def create_mood_tracking(session, user, days=30):
    """Create mood tracking data for a user"""
    mood_tags_options = [
        ["happy", "energetic"],
        ["calm", "peaceful"],
        ["stressed", "anxious"],
        ["motivated", "focused"],
        ["tired", "sluggish"],
        ["excited", "optimistic"],
        ["neutral"],
        ["sad", "low"],
        ["angry", "frustrated"],
        ["content", "satisfied"]
    ]
    
    for i in range(days):
        if random.random() < 0.8:  # 80% chance of mood entry
            mood_date = datetime.now() - timedelta(days=i)
            
            mood = MoodTracking(
                user_id=user.id,
                mood_score=random.randint(1, 10),
                mood_tags=json.dumps(random.choice(mood_tags_options)),
                notes=random.choice([
                    "Feeling great today!",
                    "Had a good workout",
                    "Stressful day at work",
                    "Enjoyed time with family",
                    "Feeling motivated",
                    "",
                    "Need more sleep",
                    "Ate well today"
                ]),
                recorded_at=mood_date
            )
            session.add(mood)
    
    session.commit()

def create_water_intake(session, user, days=30):
    """Create water intake tracking for a user"""
    for i in range(days):
        if random.random() < 0.9:  # 90% chance of water tracking
            water_date = date.today() - timedelta(days=i)
            
            # Base water intake varies by activity level
            base_intake = {
                "low": 2000,
                "moderate": 2500,
                "active": 3000,
                "very_active": 3500
            }.get(user.activity_level, 2500)
            
            daily_intake = base_intake + random.randint(-500, 500)
            
            water = WaterIntake(
                user_id=user.id,
                amount_ml=daily_intake,
                date=water_date,
                recorded_at=datetime.combine(water_date, datetime.min.time()) + timedelta(hours=random.randint(18, 23))
            )
            session.add(water)
    
    session.commit()

def create_exercise_logs(session, user, days=30):
    """Create exercise logs for a user"""
    exercise_types = [
        {"name": "Running", "calories_per_min": 10},
        {"name": "Cycling", "calories_per_min": 8},
        {"name": "Swimming", "calories_per_min": 12},
        {"name": "Weight Training", "calories_per_min": 6},
        {"name": "Yoga", "calories_per_min": 3},
        {"name": "Walking", "calories_per_min": 4},
        {"name": "HIIT", "calories_per_min": 15},
        {"name": "Basketball", "calories_per_min": 9},
        {"name": "Tennis", "calories_per_min": 8},
        {"name": "Dancing", "calories_per_min": 5}
    ]
    
    # Exercise frequency based on activity level
    exercise_frequency = {
        "low": 0.2,
        "moderate": 0.4,
        "active": 0.6,
        "very_active": 0.8
    }.get(user.activity_level, 0.4)
    
    for i in range(days):
        if random.random() < exercise_frequency:
            exercise_date = date.today() - timedelta(days=i)
            exercise = random.choice(exercise_types)
            duration = random.randint(20, 90)  # 20-90 minutes
            
            exercise_log = ExerciseLog(
                user_id=user.id,
                exercise_type=exercise["name"],
                duration_minutes=duration,
                calories_burned=duration * exercise["calories_per_min"],
                intensity=random.choice(["low", "moderate", "high"]),
                exercise_date=exercise_date,
                notes=random.choice([
                    "Great workout!",
                    "Felt strong today",
                    "Challenging but good",
                    "Easy pace",
                    "",
                    "Personal best!",
                    "Need to push harder next time"
                ]),
                recorded_at=datetime.combine(exercise_date, datetime.min.time()) + timedelta(hours=random.randint(6, 20))
            )
            session.add(exercise_log)
    
    session.commit()

def create_sleep_tracking(session, user, days=30):
    """Create sleep tracking data for a user"""
    for i in range(days):
        if random.random() < 0.85:  # 85% chance of sleep tracking
            sleep_date = date.today() - timedelta(days=i)
            
            # Sleep duration varies by person and day
            base_sleep = random.uniform(6.5, 9.0)
            sleep_hours = round(base_sleep + random.uniform(-0.5, 0.5), 1)
            
            # Quality score correlates somewhat with duration
            if sleep_hours >= 8:
                quality_base = random.randint(7, 10)
            elif sleep_hours >= 7:
                quality_base = random.randint(6, 9)
            else:
                quality_base = random.randint(4, 7)
            
            # Create proper datetime objects for bedtime and wake_time
            bedtime_hour = random.randint(21, 23)
            bedtime_minute = random.randint(0, 59)
            wake_hour = random.randint(6, 9)
            wake_minute = random.randint(0, 59)
            
            bedtime_dt = datetime.combine(sleep_date, datetime.min.time().replace(hour=bedtime_hour, minute=bedtime_minute))
            wake_time_dt = datetime.combine(sleep_date + timedelta(days=1), datetime.min.time().replace(hour=wake_hour, minute=wake_minute))
            
            sleep = SleepTracking(
                user_id=user.id,
                duration_hours=sleep_hours,
                quality_score=quality_base,
                sleep_date=sleep_date,
                bedtime=bedtime_dt,
                wake_time=wake_time_dt,
                notes=random.choice([
                    "Slept well",
                    "Woke up refreshed",
                    "Had trouble falling asleep",
                    "Woke up several times",
                    "",
                    "Deep sleep",
                    "Restless night",
                    "Perfect sleep"
                ]),
                recorded_at=datetime.combine(sleep_date, datetime.min.time()) + timedelta(hours=random.randint(7, 10))
            )
            session.add(sleep)
    
    session.commit()

def create_badges_and_achievements(session, user):
    """Create badges and user achievements"""
    # Check if badges exist, if not create them
    existing_badges = session.query(Badge).all()
    
    if not existing_badges:
        # Create system badges
        badge_data = [
            {
                "name": "First Steps",
                "description": "Completed your first meal log"
            },
            {
                "name": "Hydration Hero",
                "description": "Tracked water intake for 7 consecutive days"
            },
            {
                "name": "Fitness Enthusiast",
                "description": "Completed 10 workout sessions"
            },
            {
                "name": "Sleep Champion",
                "description": "Maintained good sleep schedule for a week"
            },
            {
                "name": "Mood Tracker",
                "description": "Logged mood for 14 consecutive days"
            }
        ]
        
        for badge_info in badge_data:
            badge = Badge(
                name=badge_info["name"],
                description=badge_info["description"]
            )
            session.add(badge)
        
        session.commit()
        existing_badges = session.query(Badge).all()
    
    # Award random badges to users
    num_badges_to_award = random.randint(1, 3)
    awarded_badges = random.sample(existing_badges, min(num_badges_to_award, len(existing_badges)))
    
    for badge in awarded_badges:
        user_badge = UserBadge(
            user_id=user.id,
            badge_id=badge.id,
            awarded_at=datetime.now() - timedelta(days=random.randint(1, 30))
        )
        session.add(user_badge)
    
    session.commit()

def main():
    """Main function to create all mock data"""
    print("🚀 Creating comprehensive mock data for 15 users...")
    
    # Create session
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = SessionLocal()
    
    try:
        created_users = []
        
        for i, profile in enumerate(USER_PROFILES, 1):
            print(f"\n👤 Creating user {i}/15: {profile['username']}")
            
            # Check if user already exists
            existing_user = session.query(User).filter(User.username == profile["username"]).first()
            if existing_user:
                print(f"   ⚠️  User {profile['username']} already exists, skipping...")
                continue
            
            # Create user
            user = create_user(session, profile)
            created_users.append(user)
            print(f"   ✅ Created user: {user.username} (ID: {user.id})")
            
            # Create nutrition goals
            create_nutrition_goals(session, user)
            print(f"   📊 Created nutrition goals")
            
            # Create comprehensive data
            print(f"   🍽️  Creating meals and nutrition data...")
            create_meals_and_nutrition(session, user, days=30)
            
            print(f"   📈 Creating health metrics...")
            create_health_metrics(session, user, days=30)
            
            print(f"   😊 Creating mood tracking...")
            create_mood_tracking(session, user, days=30)
            
            print(f"   💧 Creating water intake...")
            create_water_intake(session, user, days=30)
            
            print(f"   🏃 Creating exercise logs...")
            create_exercise_logs(session, user, days=30)
            
            print(f"   😴 Creating sleep tracking...")
            create_sleep_tracking(session, user, days=30)
            
            print(f"   🏆 Creating badges and achievements...")
            create_badges_and_achievements(session, user)
            
            print(f"   ✅ Completed user {profile['username']}")
        
        print(f"\n🎉 Successfully created {len(created_users)} users with comprehensive mock data!")
        print("\n📊 Summary:")
        print(f"   • Users: {len(created_users)}")
        print(f"   • Meals: ~{len(created_users) * 30 * 3} entries")
        print(f"   • Health metrics: ~{len(created_users) * 30 * 3} entries")
        print(f"   • Mood tracking: ~{len(created_users) * 24} entries")
        print(f"   • Water intake: ~{len(created_users) * 27} entries")
        print(f"   • Exercise logs: ~{len(created_users) * 12} entries")
        print(f"   • Sleep tracking: ~{len(created_users) * 25} entries")
        
        print("\n🔐 Login credentials for all users:")
        print("   Username: [any username above]")
        print("   Password: password123")
        
    except Exception as e:
        print(f"❌ Error creating mock data: {e}")
        session.rollback()
        raise
    finally:
        session.close()

if __name__ == "__main__":
    main()