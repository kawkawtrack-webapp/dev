#!/usr/bin/env python3
"""
Comprehensive Mock Data Generator
Creates realistic mock data for all KawKaw Track features:
- Meals and food items
- Health metrics
- Nutrition goals
- Mood tracking
- Water intake
- Exercise activities
- Badges and achievements
- Daily nutrition summaries
"""

import sys
import random
from datetime import datetime, timedelta
from db.database import SessionLocal, engine
from models import (
    Base,
    User,
    Meal,
    FoodItem,
    NutritionData,
    MealImage,
    UserHealthMetric,
    NutritionGoal,
    DailyNutritionSummary,
    MoodTracking,
    WaterIntake,
    ExerciseActivity,
    Badge,
    UserBadge,
    UserPreference,
)


# ============================================================================
# MOCK DATA CONSTANTS
# ============================================================================

MEAL_TYPES = ["breakfast", "lunch", "dinner", "snack"]

FOOD_ITEMS_LIBRARY = {
    "breakfast": [
        {"name": "Nasi Lemak", "calories": 450, "protein": 12, "carbs": 65, "fat": 18},
        {"name": "Roti Canai", "calories": 300, "protein": 8, "carbs": 45, "fat": 12},
        {"name": "Oatmeal", "calories": 150, "protein": 5, "carbs": 27, "fat": 3},
        {
            "name": "Scrambled Eggs",
            "calories": 140,
            "protein": 12,
            "carbs": 2,
            "fat": 10,
        },
        {
            "name": "Toast with Butter",
            "calories": 180,
            "protein": 4,
            "carbs": 25,
            "fat": 8,
        },
        {"name": "Banana", "calories": 105, "protein": 1, "carbs": 27, "fat": 0.3},
        {
            "name": "Coffee with Milk",
            "calories": 50,
            "protein": 3,
            "carbs": 6,
            "fat": 2,
        },
    ],
    "lunch": [
        {
            "name": "Chicken Rice",
            "calories": 550,
            "protein": 35,
            "carbs": 65,
            "fat": 15,
        },
        {"name": "Nasi Goreng", "calories": 600, "protein": 20, "carbs": 80, "fat": 20},
        {
            "name": "Mixed Vegetables",
            "calories": 100,
            "protein": 4,
            "carbs": 20,
            "fat": 1,
        },
        {"name": "Grilled Fish", "calories": 250, "protein": 40, "carbs": 0, "fat": 8},
        {"name": "Salad", "calories": 150, "protein": 3, "carbs": 15, "fat": 10},
        {"name": "White Rice", "calories": 200, "protein": 4, "carbs": 45, "fat": 0.5},
    ],
    "dinner": [
        {
            "name": "Beef Rendang",
            "calories": 450,
            "protein": 35,
            "carbs": 15,
            "fat": 28,
        },
        {
            "name": "Steamed Vegetables",
            "calories": 80,
            "protein": 3,
            "carbs": 15,
            "fat": 1,
        },
        {"name": "Brown Rice", "calories": 220, "protein": 5, "carbs": 45, "fat": 2},
        {
            "name": "Tofu Stir Fry",
            "calories": 200,
            "protein": 15,
            "carbs": 12,
            "fat": 12,
        },
        {"name": "Chicken Soup", "calories": 180, "protein": 20, "carbs": 10, "fat": 6},
        {
            "name": "Grilled Salmon",
            "calories": 350,
            "protein": 40,
            "carbs": 0,
            "fat": 20,
        },
    ],
    "snack": [
        {"name": "Apple", "calories": 95, "protein": 0.5, "carbs": 25, "fat": 0.3},
        {
            "name": "Almonds (handful)",
            "calories": 160,
            "protein": 6,
            "carbs": 6,
            "fat": 14,
        },
        {"name": "Yogurt", "calories": 120, "protein": 10, "carbs": 15, "fat": 3},
        {"name": "Protein Bar", "calories": 200, "protein": 15, "carbs": 25, "fat": 6},
        {"name": "Green Tea", "calories": 2, "protein": 0, "carbs": 0, "fat": 0},
    ],
}

MOODS = [
    "happy",
    "sad",
    "stressed",
    "anxious",
    "calm",
    "energetic",
    "tired",
    "motivated",
    "frustrated",
    "content",
]

MOOD_NOTES = [
    "Feeling great after morning workout!",
    "Bit stressed with work deadlines",
    "Relaxed after meditation session",
    "Tired but satisfied with today's progress",
    "Energized and ready to tackle the day",
    "A bit anxious about upcoming presentation",
    "Calm and peaceful after yoga",
    "Motivated to reach my fitness goals",
    "Frustrated with slow progress",
    "Content with my healthy choices today",
]

EXERCISE_TYPES = [
    "running",
    "walking",
    "cycling",
    "swimming",
    "yoga",
    "weight_training",
    "hiit",
    "pilates",
    "dancing",
    "sports",
]

EXERCISE_DETAILS = {
    "running": {"calories_per_min": 10, "intensity": "high"},
    "walking": {"calories_per_min": 4, "intensity": "low"},
    "cycling": {"calories_per_min": 8, "intensity": "medium"},
    "swimming": {"calories_per_min": 11, "intensity": "high"},
    "yoga": {"calories_per_min": 3, "intensity": "low"},
    "weight_training": {"calories_per_min": 6, "intensity": "medium"},
    "hiit": {"calories_per_min": 12, "intensity": "high"},
    "pilates": {"calories_per_min": 4, "intensity": "medium"},
    "dancing": {"calories_per_min": 7, "intensity": "medium"},
    "sports": {"calories_per_min": 9, "intensity": "high"},
}

BADGE_DATA = [
    {
        "name": "First Meal",
        "description": "Logged your first meal",
        "icon": "first_meal",
        "category": "milestone",
        "rarity": "common",
        "progress": 0,
        "total": 1,
    },
    {
        "name": "Week Warrior",
        "description": "Logged meals for 7 consecutive days",
        "icon": "week_warrior",
        "category": "streak",
        "rarity": "rare",
        "progress": 0,
        "total": 7,
    },
    {
        "name": "Hydration Hero",
        "description": "Met daily water goal for 7 days",
        "icon": "hydration_hero",
        "category": "water",
        "rarity": "rare",
        "progress": 0,
        "total": 7,
    },
    {
        "name": "Fitness Fanatic",
        "description": "Completed 10 workouts",
        "icon": "fitness_fanatic",
        "category": "exercise",
        "rarity": "epic",
        "progress": 0,
        "total": 10,
    },
    {
        "name": "Mindful Eater",
        "description": "Logged mood with meals 20 times",
        "icon": "mindful_eater",
        "category": "mood",
        "rarity": "rare",
        "progress": 0,
        "total": 20,
    },
    {
        "name": "Goal Crusher",
        "description": "Met nutrition goals for 5 days",
        "icon": "goal_crusher",
        "category": "nutrition",
        "rarity": "epic",
        "progress": 0,
        "total": 5,
    },
    {
        "name": "Early Bird",
        "description": "Logged breakfast before 8 AM for 7 days",
        "icon": "early_bird",
        "category": "consistency",
        "rarity": "common",
        "progress": 0,
        "total": 7,
    },
    {
        "name": "Balanced Life",
        "description": "Maintained all health metrics for 30 days",
        "icon": "balanced_life",
        "category": "milestone",
        "rarity": "legendary",
        "progress": 0,
        "total": 30,
    },
    {
        "name": "Social Butterfly",
        "description": "Shared 5 meals with community",
        "icon": "social_butterfly",
        "category": "social",
        "rarity": "common",
        "progress": 0,
        "total": 5,
    },
    {
        "name": "Health Champion",
        "description": "Reached 1000 total points",
        "icon": "health_champion",
        "category": "milestone",
        "rarity": "legendary",
        "progress": 0,
        "total": 1000,
    },
]


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================


def random_date_in_last_n_days(days=30):
    """Generate a random date within the last N days"""
    return datetime.now() - timedelta(
        days=random.randint(0, days),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59),
    )


def calculate_daily_nutrition_target(user):
    """Calculate daily nutrition targets based on user profile"""
    # Basic BMR calculation (Mifflin-St Jeor)
    if user.gender == "male":
        bmr = 10 * user.weight + 6.25 * user.height - 5 * 30 + 5
    else:
        bmr = 10 * user.weight + 6.25 * user.height - 5 * 30 - 161

    # Activity multiplier
    activity_multipliers = {
        "sedentary": 1.2,
        "lightly_active": 1.375,
        "moderately_active": 1.55,
        "very_active": 1.725,
        "extremely_active": 1.9,
    }

    multiplier = activity_multipliers.get(user.activity_level, 1.5)
    target_calories = bmr * multiplier

    # Adjust based on goals
    if "weight_loss" in user.health_goals:
        target_calories *= 0.85
    elif "weight_gain" in user.health_goals or "muscle_gain" in user.health_goals:
        target_calories *= 1.15

    # Macros (rough estimates)
    target_protein = user.weight * 1.8  # g
    target_carbs = target_calories * 0.4 / 4  # g
    target_fat = target_calories * 0.3 / 9  # g

    return {
        "calories": target_calories,
        "protein": target_protein,
        "carbs": target_carbs,
        "fat": target_fat,
        "fiber": 25,
        "sodium": 2300,
        "water": 2.5,  # liters
    }


# ============================================================================
# MOCK DATA GENERATORS
# ============================================================================


def create_badges(db):
    """Create achievement badges"""
    print("\n" + "=" * 70)
    print("Creating Badges".center(70))
    print("=" * 70)

    created = 0
    for badge_data in BADGE_DATA:
        existing = db.query(Badge).filter(Badge.name == badge_data["name"]).first()
        if existing:
            continue

        badge = Badge(
            name=badge_data["name"],
            description=badge_data["description"],
            icon=badge_data["icon"],
            category=badge_data["category"],
            rarity=badge_data["rarity"],
            progress=badge_data["progress"],
            total=badge_data["total"],
            unlocked=0,
        )
        db.add(badge)
        created += 1

    db.commit()
    print(f"[OK] Created {created} badges")
    return db.query(Badge).all()


def create_nutrition_goals(db, user):
    """Create nutrition goals for a user"""
    targets = calculate_daily_nutrition_target(user)

    goal = NutritionGoal(
        user_id=user.id,
        target_calories=targets["calories"],
        target_protein=targets["protein"],
        target_carbohydrates=targets["carbs"],
        target_fat=targets["fat"],
        target_fiber=targets["fiber"],
        target_sodium=targets["sodium"],
        target_water=targets["water"],
        is_active=True,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )
    db.add(goal)
    return goal


def create_meals_for_user(db, user, days=30):
    """Create meal history for a user"""
    meals_created = 0

    for day in range(days):
        date = datetime.now() - timedelta(days=day)

        # Random number of meals per day (2-4)
        num_meals = random.randint(2, 4)
        meal_types_today = random.sample(MEAL_TYPES, num_meals)

        for meal_type in meal_types_today:
            # Create meal
            meal_time = date.replace(
                hour=random.randint(7, 20), minute=random.randint(0, 59)
            )

            # Select 1-3 food items
            num_foods = random.randint(1, 3)
            foods = random.sample(FOOD_ITEMS_LIBRARY[meal_type], num_foods)

            total_calories = sum(f["calories"] for f in foods)
            total_protein = sum(f["protein"] for f in foods)
            total_carbs = sum(f["carbs"] for f in foods)
            total_fat = sum(f["fat"] for f in foods)

            meal = Meal(
                user_id=user.id,
                meal_name=f"{meal_type.capitalize()}",
                meal_type=meal_type,
                total_calories=total_calories,
                total_protein=total_protein,
                total_carbs=total_carbs,
                total_fat=total_fat,
                total_fiber=random.uniform(2, 8),
                total_sugar=random.uniform(5, 20),
                total_sodium=random.uniform(200, 800),
                scan_date=meal_time,
                created_at=meal_time,
                updated_at=meal_time,
            )
            db.add(meal)
            db.flush()

            # Add food items
            for food in foods:
                food_item = FoodItem(
                    meal_id=meal.id,
                    food_name=food["name"],
                    quantity=1,
                    unit="serving",
                    calories_per_unit=food["calories"],
                    protein_per_unit=food["protein"],
                    carbs_per_unit=food["carbs"],
                    fat_per_unit=food["fat"],
                    fiber_per_unit=random.uniform(1, 4),
                    sugar_per_unit=random.uniform(2, 10),
                    sodium_per_unit=random.uniform(100, 400),
                    confidence_score=random.uniform(0.85, 0.99),
                    created_at=meal_time,
                )
                db.add(food_item)

            meals_created += 1

    db.commit()
    return meals_created


def create_health_metrics_for_user(db, user, days=30):
    """Create health metrics history for a user"""
    metrics_created = 0
    base_weight = user.weight

    for day in range(days):
        # Not every day - random 50% chance
        if random.random() < 0.5:
            continue

        date = datetime.now() - timedelta(days=day)

        # Gradually changing weight
        weight_change = (days - day) * random.uniform(-0.1, 0.1)
        current_weight = base_weight + weight_change

        metric = UserHealthMetric(
            user_id=user.id,
            date=date,
            weight=round(current_weight, 1),
            body_fat_percentage=random.uniform(15, 30),
            muscle_mass=round(current_weight * random.uniform(0.3, 0.45), 1),
            water_percentage=random.uniform(50, 65),
            bone_mass=random.uniform(2, 4),
            bmr=1400 + random.randint(-100, 100),
            visceral_fat=random.randint(1, 12),
            blood_pressure_systolic=random.randint(110, 130),
            blood_pressure_diastolic=random.randint(70, 85),
            heart_rate=random.randint(60, 80),
            sleep_hours=random.uniform(5, 9),
            stress_level=random.randint(1, 10),
            energy_level=random.randint(1, 10),
            notes="Daily health check",
            created_at=date,
        )
        db.add(metric)
        metrics_created += 1

    db.commit()
    return metrics_created


def create_mood_tracking_for_user(db, user, days=30):
    """Create mood tracking history for a user"""
    moods_created = 0

    for day in range(days):
        # Random 60% chance per day
        if random.random() < 0.4:
            continue

        date = datetime.now() - timedelta(days=day)

        mood = MoodTracking(
            user_id=user.id,
            date=date,
            mood=random.choice(MOODS),
            mood_score=random.randint(1, 10),
            energy_level=random.randint(1, 10),
            stress_level=random.randint(1, 10),
            sleep_quality=random.randint(1, 10),
            notes=random.choice(MOOD_NOTES),
            created_at=date,
        )
        db.add(mood)
        moods_created += 1

    db.commit()
    return moods_created


def create_water_intake_for_user(db, user, days=30):
    """Create water intake history for a user"""
    water_created = 0

    for day in range(days):
        # Most days
        if random.random() < 0.2:
            continue

        date = datetime.now() - timedelta(days=day)

        # Multiple entries per day
        num_entries = random.randint(4, 8)
        for _ in range(num_entries):
            water = WaterIntake(
                user_id=user.id,
                date=date,
                amount_ml=random.choice([200, 250, 300, 350, 500]),
                created_at=date
                + timedelta(hours=random.randint(6, 22), minutes=random.randint(0, 59)),
            )
            db.add(water)
            water_created += 1

    db.commit()
    return water_created


def create_exercise_for_user(db, user, days=30):
    """Create exercise activity history for a user"""
    exercise_created = 0

    for day in range(days):
        # Random 40% chance per day
        if random.random() < 0.6:
            continue

        date = datetime.now() - timedelta(days=day)

        # 1-2 exercises per day
        num_exercises = random.randint(1, 2)
        for _ in range(num_exercises):
            exercise_type = random.choice(EXERCISE_TYPES)
            duration = random.randint(15, 90)
            details = EXERCISE_DETAILS[exercise_type]

            exercise = ExerciseActivity(
                user_id=user.id,
                date=date,
                exercise_type=exercise_type,
                duration_minutes=duration,
                calories_burned=duration * details["calories_per_min"],
                intensity=details["intensity"],
                notes=f"Great {exercise_type} session!",
                created_at=date
                + timedelta(hours=random.randint(6, 20), minutes=random.randint(0, 59)),
            )
            db.add(exercise)
            exercise_created += 1

    db.commit()
    return exercise_created


def create_daily_summaries_for_user(db, user, days=30):
    """Create daily nutrition summaries for a user"""
    summaries_created = 0

    for day in range(days):
        date = (datetime.now() - timedelta(days=day)).date()

        # Get meals for this day
        day_start = datetime.combine(date, datetime.min.time())
        day_end = datetime.combine(date, datetime.max.time())

        meals = (
            db.query(Meal)
            .filter(
                Meal.user_id == user.id,
                Meal.scan_date >= day_start,
                Meal.scan_date <= day_end,
            )
            .all()
        )

        if not meals:
            continue

        total_calories = sum(m.total_calories or 0 for m in meals)
        total_protein = sum(m.total_protein or 0 for m in meals)
        total_carbs = sum(m.total_carbs or 0 for m in meals)
        total_fat = sum(m.total_fat or 0 for m in meals)

        summary = DailyNutritionSummary(
            user_id=user.id,
            date=day_start,
            total_calories=total_calories,
            total_protein=total_protein,
            total_carbs=total_carbs,
            total_fat=total_fat,
            total_fiber=sum(m.total_fiber or 0 for m in meals),
            total_sugar=sum(m.total_sugar or 0 for m in meals),
            total_sodium=sum(m.total_sodium or 0 for m in meals),
            meals_logged=len(meals),
            created_at=day_start,
        )
        db.add(summary)
        summaries_created += 1

    db.commit()
    return summaries_created


def assign_badges_to_user(db, user, badges):
    """Assign random badges to user"""
    assigned = 0

    # Assign 2-5 random badges
    num_badges = random.randint(2, 5)
    user_badges = random.sample(badges, num_badges)

    for badge in user_badges:
        existing = (
            db.query(UserBadge)
            .filter(UserBadge.user_id == user.id, UserBadge.badge_id == badge.id)
            .first()
        )

        if existing:
            continue

        user_badge = UserBadge(
            user_id=user.id,
            badge_id=badge.id,
            earned_date=random_date_in_last_n_days(30),
            created_at=datetime.now(),
        )
        db.add(user_badge)
        assigned += 1

    db.commit()
    return assigned


def create_user_preferences(db, user):
    """Create user preferences"""
    pref = UserPreference(
        user_id=user.id,
        theme="light",
        notifications_enabled=True,
        email_notifications=random.choice([True, False]),
        push_notifications=True,
        weekly_report=True,
        measurement_system="metric",
        language="en",
        timezone="Asia/Kuala_Lumpur",
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )
    db.add(pref)
    db.commit()


# ============================================================================
# MAIN FUNCTION
# ============================================================================


def main():
    """Main function to create all mock data"""
    print("\n" + "=" * 70)
    print("KawKaw Track - Comprehensive Mock Data Generator".center(70))
    print("=" * 70)
    print()

    db = SessionLocal()

    try:
        # Ensure tables exist
        Base.metadata.create_all(bind=engine)

        # Get all users
        users = db.query(User).all()
        if not users:
            print("[ERROR] No users found in database!")
            print("   Run: python create_mock_users.py first")
            return

        print(f"Found {len(users)} users in database\n")

        # Create badges (shared across all users)
        badges = create_badges(db)

        # Process each user
        for i, user in enumerate(users, 1):
            print(f"\n{'=' * 70}")
            print(f"Processing User {i}/{len(users)}: {user.username}".center(70))
            print("=" * 70)

            # Create nutrition goals
            print("\n[1/8] Creating nutrition goals...")
            create_nutrition_goals(db, user)
            print("[OK] Nutrition goals created")

            # Create meals
            print("\n[2/8] Creating meal history (30 days)...")
            meals_count = create_meals_for_user(db, user, days=30)
            print(f"[OK] Created {meals_count} meals")

            # Create health metrics
            print("\n[3/8] Creating health metrics...")
            metrics_count = create_health_metrics_for_user(db, user, days=30)
            print(f"[OK] Created {metrics_count} health metrics")

            # Create mood tracking
            print("\n[4/8] Creating mood tracking...")
            moods_count = create_mood_tracking_for_user(db, user, days=30)
            print(f"[OK] Created {moods_count} mood entries")

            # Create water intake
            print("\n[5/8] Creating water intake logs...")
            water_count = create_water_intake_for_user(db, user, days=30)
            print(f"[OK] Created {water_count} water intake entries")

            # Create exercise activities
            print("\n[6/8] Creating exercise activities...")
            exercise_count = create_exercise_for_user(db, user, days=30)
            print(f"[OK] Created {exercise_count} exercise activities")

            # Create daily summaries
            print("\n[7/8] Creating daily nutrition summaries...")
            summaries_count = create_daily_summaries_for_user(db, user, days=30)
            print(f"[OK] Created {summaries_count} daily summaries")

            # Assign badges
            print("\n[8/8] Assigning badges...")
            badges_count = assign_badges_to_user(db, user, badges)
            print(f"[OK] Assigned {badges_count} badges")

            # Create user preferences
            create_user_preferences(db, user)
            print("[OK] User preferences created")

        # Final summary
        print("\n" + "=" * 70)
        print("SUMMARY".center(70))
        print("=" * 70)

        total_meals = db.query(Meal).count()
        total_food_items = db.query(FoodItem).count()
        total_health_metrics = db.query(UserHealthMetric).count()
        total_moods = db.query(MoodTracking).count()
        total_water = db.query(WaterIntake).count()
        total_exercise = db.query(ExerciseActivity).count()
        total_badges = db.query(Badge).count()
        total_user_badges = db.query(UserBadge).count()
        total_summaries = db.query(DailyNutritionSummary).count()

        print(f"\n{'Meals:':<30} {total_meals}")
        print(f"{'Food Items:':<30} {total_food_items}")
        print(f"{'Health Metrics:':<30} {total_health_metrics}")
        print(f"{'Mood Entries:':<30} {total_moods}")
        print(f"{'Water Intake Logs:':<30} {total_water}")
        print(f"{'Exercise Activities:':<30} {total_exercise}")
        print(f"{'Daily Summaries:':<30} {total_summaries}")
        print(f"{'Total Badges:':<30} {total_badges}")
        print(f"{'User Badge Assignments:':<30} {total_user_badges}")

        print("\n" + "=" * 70)
        print("[OK] SUCCESS! All mock data created successfully!".center(70))
        print("=" * 70)
        print()
        print("The database now contains comprehensive mock data for:")
        print("  • Meals and nutrition tracking")
        print("  • Health metrics and body composition")
        print("  • Mood and emotional wellness")
        print("  • Water intake and hydration")
        print("  • Exercise and physical activity")
        print("  • Achievements and badges")
        print("  • Daily nutrition summaries")
        print()
        print("You can now:")
        print("  1. Start the backend: cd backend && python main.py")
        print("  2. Test the API: http://localhost:8000/docs")
        print("  3. Query the data through your frontend")
        print()

    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback

        traceback.print_exc()
        db.rollback()
        sys.exit(1)

    finally:
        db.close()


if __name__ == "__main__":
    main()
