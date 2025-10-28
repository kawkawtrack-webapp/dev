#!/usr/bin/env python3
"""
Simple Mock Data Generator
Creates basic mock data for testing
"""
import random
from datetime import datetime, timedelta
from db.database import SessionLocal
from models import *

db = SessionLocal()

print("Creating mock data...")

# Get users
users = db.query(User).all()
print(f"Found {len(users)} users")

for user in users:
    print(f"\nProcessing {user.username}...")
    
    # Create nutrition goal
    goal = NutritionGoal(
        user_id=user.id,
        target_calories=2000,
        target_protein=150,
        target_carbohydrates=200,
        target_fat=70,
        target_fiber=25,
        target_sodium=2300,
        target_water=2.5,
        is_active=True,
        created_at=datetime.now()
    )
    db.add(goal)
    
    # Create meals for last 14 days
    for day in range(14):
        date = datetime.now() - timedelta(days=day)
        
        # Create a meal
        meal = Meal(
            user_id=user.id,
            scan_timestamp=date,
            meal_type=random.choice(['breakfast', 'lunch', 'dinner', 'snack']),
            total_calories=random.uniform(300, 800),
            total_weight=random.uniform(200, 600),
            confidence_score=random.uniform(0.85, 0.99),
            notes=f"Meal on {date.strftime('%Y-%m-%d')}"
        )
        db.add(meal)
        db.flush()
        
        # Add 1-2 food items
        for i in range(random.randint(1, 2)):
            food = FoodItem(
                meal_id=meal.id,
                food_name=random.choice(['Chicken Rice', 'Nasi Lemak', 'Salad', 'Fish']),
                confidence=random.uniform(0.85, 0.99),
                serving_size=1,
                serving_unit='serving',
                estimated_weight=random.uniform(150, 400)
            )
            db.add(food)
    
    # Create health metrics
    for day in range(0, 14, 2):
        date = datetime.now() - timedelta(days=day)
        metric = UserHealthMetric(
            user_id=user.id,
            date=date,
            weight=user.weight + random.uniform(-2, 2),
            body_fat_percentage=random.uniform(15, 25),
            heart_rate=random.randint(60, 80),
            sleep_hours=random.uniform(6, 9),
            stress_level=random.randint(1, 10),
            energy_level=random.randint(1, 10),
            created_at=date
        )
        db.add(metric)
    
    # Create mood tracking
    for day in range(0, 14, 3):
        date = datetime.now() - timedelta(days=day)
        mood = MoodTracking(
            user_id=user.id,
            date=date,
            mood=random.choice(['happy', 'calm', 'energetic', 'tired']),
            mood_score=random.randint(1, 10),
            energy_level=random.randint(1, 10),
            stress_level=random.randint(1, 10),
            sleep_quality=random.randint(1, 10),
            notes="Daily mood check",
            created_at=date
        )
        db.add(mood)
    
    # Create water intake
    for day in range(14):
        date = datetime.now() - timedelta(days=day)
        for i in range(random.randint(4, 8)):
            water = WaterIntake(
                user_id=user.id,
                date=date,
                amount_ml=random.choice([250, 350, 500]),
                created_at=date + timedelta(hours=random.randint(6, 20))
            )
            db.add(water)
    
    # Create exercise
    for day in range(0, 14, 2):
        date = datetime.now() - timedelta(days=day)
        exercise = ExerciseActivity(
            user_id=user.id,
            date=date,
            exercise_type=random.choice(['running', 'walking', 'cycling', 'yoga']),
            duration_minutes=random.randint(20, 60),
            calories_burned=random.uniform(150, 500),
            intensity=random.choice(['low', 'medium', 'high']),
            notes="Great workout!",
            created_at=date
        )
        db.add(exercise)
    
    print(f"  - Created nutrition goal")
    print(f"  - Created 14 days of meals")
    print(f"  - Created health metrics")
    print(f"  - Created mood tracking")
    print(f"  - Created water intake logs")
    print(f"  - Created exercise activities")

db.commit()
db.close()

print("\n[OK] All mock data created successfully!")
print("\nStatistics:")
print(f"  Meals: {SessionLocal().query(Meal).count()}")
print(f"  Food Items: {SessionLocal().query(FoodItem).count()}")
print(f"  Health Metrics: {SessionLocal().query(UserHealthMetric).count()}")
print(f"  Mood Entries: {SessionLocal().query(MoodTracking).count()}")
print(f"  Water Logs: {SessionLocal().query(WaterIntake).count()}")
print(f"  Exercises: {SessionLocal().query(ExerciseActivity).count()}")
