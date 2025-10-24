from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Dict, Any
import json

from db.database import get_db
from models import User, Meal, Badge, NutritionData, FoodItem, MealImage

router = APIRouter(prefix="/demo", tags=["demo"])

@router.get("/user/{user_id}")
async def get_demo_user_data(user_id: int, db: Session = Depends(get_db)):
    """
    Get comprehensive demo user data including profile, meals, badges, and nutrition data.
    This endpoint serves demo data for authenticated demo users.
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Get user meals with nutrition data
    meals = db.query(Meal).filter(Meal.user_id == user_id).all()
    meals_data = []
    
    for meal in meals:
        food_items = db.query(FoodItem).filter(FoodItem.meal_id == meal.id).all()
        nutrition_data = db.query(NutritionData).filter(NutritionData.meal_id == meal.id).first()
        meal_images = db.query(MealImage).filter(MealImage.meal_id == meal.id).all()
        
        meal_data = {
            "id": meal.id,
            "name": meal.name,
            "type": meal.type,
            "date": meal.date.isoformat(),
            "time": meal.time.isoformat() if meal.time else None,
            "calories": meal.calories,
            "notes": meal.notes,
            "food_items": [
                {
                    "id": item.id,
                    "name": item.name,
                    "quantity": item.quantity,
                    "unit": item.unit,
                    "calories": item.calories,
                    "protein": item.protein,
                    "carbs": item.carbs,
                    "fat": item.fat
                }
                for item in food_items
            ],
            "nutrition_data": {
                "calories": nutrition_data.calories,
                "protein": nutrition_data.protein,
                "carbs": nutrition_data.carbs,
                "fat": nutrition_data.fat,
                "fiber": nutrition_data.fiber,
                "sugar": nutrition_data.sugar,
                "sodium": nutrition_data.sodium
            } if nutrition_data else None,
            "images": [
                {
                    "id": img.id,
                    "image_url": img.image_url,
                    "uploaded_at": img.uploaded_at.isoformat()
                }
                for img in meal_images
            ]
        }
        meals_data.append(meal_data)
    
    # Get all badges (badges are not user-specific in current model)
    badges = db.query(Badge).all()
    badges_data = [
        {
            "id": badge.id,
            "name": badge.name,
            "description": badge.description,
            "icon": badge.icon,
            "category": badge.category,
            "rarity": badge.rarity,
            "progress": badge.progress,
            "total": badge.total,
            "unlocked": badge.unlocked
        }
        for badge in badges
    ]
    
    # Return comprehensive user data
    return {
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "date_of_birth": user.date_of_birth.isoformat() if user.date_of_birth else None,
            "gender": user.gender,
            "height": user.height,
            "weight": user.weight,
            "activity_level": user.activity_level,
            "health_goals": user.health_goals,
            "dietary_preferences": user.dietary_preferences,
            "allergies": user.allergies,
            "medical_conditions": user.medical_conditions,
            "avatar_url": user.avatar_url,
            "preferred_language": user.preferred_language,
            "timezone": user.timezone,
            "created_at": user.created_at.isoformat(),
            "last_login": user.last_login.isoformat() if user.last_login else None
        },
        "meals": meals_data,
        "badges": badges_data,
        "total_meals": len(meals_data),
        "total_badges": len(badges_data)
    }

@router.post("/seed-demo-data")
async def seed_demo_user_data(db: Session = Depends(get_db)):
    """
    Seed the database with comprehensive demo user data.
    This creates a demo user with meals, badges, and nutrition data.
    """
    # Check if demo user already exists
    demo_user = db.query(User).filter(User.username == "demo_user").first()
    
    if demo_user:
        # Count existing meals and badges for the demo user
        existing_meals = db.query(Meal).filter(Meal.user_id == demo_user.id).count()
        existing_badges = db.query(Badge).count()  # Badges are not user-specific in current model
        
        # Return existing demo user ID with counts
        return {
            "message": "Demo user already exists", 
            "user_id": demo_user.id,
            "meals_created": existing_meals,
            "badges_created": existing_badges
        }
    
    # Create demo user with proper bcrypt hash for "demo123"
    from routers.auth import get_password_hash
    demo_password_hash = get_password_hash("demo123")
    
    from datetime import datetime, date
    
    demo_user = User(
        username="demo_user",
        email="demo@kawkawtrack.com",
        hashed_password=demo_password_hash,  # Proper hash for "demo123"
        first_name="Demo",
        last_name="User",
        date_of_birth=datetime(1990, 1, 1, 0, 0, 0),
        gender="female",
        height=165.0,
        weight=60.0,
        activity_level="moderately_active",
        health_goals="weight_loss,muscle_gain,energy_boost",
        dietary_preferences="vegetarian,gluten_free",
        allergies="nuts",
        medical_conditions="none",
        avatar_url="/images/demo-avatar.png",
        preferred_language="en",
        timezone="Asia/Kuala_Lumpur",
        pdpa_consent=True,
        pdpa_consent_date=datetime(2024, 1, 1, 0, 0, 0),
        marketing_consent=True,
        data_processing_consent=True,
        created_at=datetime(2024, 1, 1, 0, 0, 0),
        last_login=datetime(2024, 1, 15, 12, 0, 0)
    )
    
    db.add(demo_user)
    db.commit()
    db.refresh(demo_user)
    
    # Create sample meals
    sample_meals = [
        {
            "name": "Healthy Breakfast Bowl",
            "type": "breakfast",
            "date": "2024-01-15",
            "time": "08:00:00",
            "calories": 350,
            "notes": "Protein-rich breakfast with quinoa and berries",
            "food_items": [
                {"name": "Quinoa", "quantity": 100, "unit": "g", "calories": 120, "protein": 4.4, "carbs": 21.8, "fat": 1.9},
                {"name": "Greek Yogurt", "quantity": 150, "unit": "g", "calories": 90, "protein": 10, "carbs": 5, "fat": 0},
                {"name": "Mixed Berries", "quantity": 100, "unit": "g", "calories": 57, "protein": 0.7, "carbs": 14, "fat": 0.3}
            ],
            "nutrition": {"calories": 267, "protein": 15.1, "carbs": 40.8, "fat": 2.2, "fiber": 8, "sugar": 9, "sodium": 50}
        },
        {
            "name": "Grilled Chicken Salad",
            "type": "lunch",
            "date": "2024-01-15",
            "time": "12:30:00",
            "calories": 420,
            "notes": "High protein lunch with mixed greens",
            "food_items": [
                {"name": "Grilled Chicken Breast", "quantity": 150, "unit": "g", "calories": 165, "protein": 31, "carbs": 0, "fat": 3.6},
                {"name": "Mixed Greens", "quantity": 200, "unit": "g", "calories": 40, "protein": 4, "carbs": 8, "fat": 0.5},
                {"name": "Cherry Tomatoes", "quantity": 100, "unit": "g", "calories": 18, "protein": 0.9, "carbs": 3.9, "fat": 0.2},
                {"name": "Olive Oil Dressing", "quantity": 15, "unit": "ml", "calories": 124, "protein": 0, "carbs": 0, "fat": 14}
            ],
            "nutrition": {"calories": 347, "protein": 35.9, "carbs": 11.9, "fat": 18.3, "fiber": 5, "sugar": 4, "sodium": 200}
        },
        {
            "name": "Salmon with Vegetables",
            "type": "dinner",
            "date": "2024-01-15",
            "time": "19:00:00",
            "calories": 480,
            "notes": "Omega-3 rich dinner with steamed vegetables",
            "food_items": [
                {"name": "Salmon Fillet", "quantity": 200, "unit": "g", "calories": 208, "protein": 25.4, "carbs": 0, "fat": 12.4},
                {"name": "Broccoli", "quantity": 150, "unit": "g", "calories": 51, "protein": 3.7, "carbs": 10, "fat": 0.6},
                {"name": "Sweet Potato", "quantity": 150, "unit": "g", "calories": 129, "protein": 2.1, "carbs": 30, "fat": 0.1},
                {"name": "Olive Oil", "quantity": 10, "unit": "ml", "calories": 88, "protein": 0, "carbs": 0, "fat": 10}
            ],
            "nutrition": {"calories": 476, "protein": 31.2, "carbs": 40, "fat": 23.1, "fiber": 8, "sugar": 6, "sodium": 150}
        }
    ]
    
    # Create meals and related data
    for meal_data in sample_meals:
        # Parse date and time to create scan_timestamp
        meal_datetime = datetime.strptime(f"{meal_data['date']} {meal_data['time']}", "%Y-%m-%d %H:%M:%S")
        
        meal = Meal(
            user_id=demo_user.id,
            scan_timestamp=meal_datetime,
            confidence_score=0.95,
            total_calories=meal_data["calories"],
            total_weight=300.0,  # Estimated total weight in grams
            meal_type=meal_data["type"],
            notes=meal_data["notes"]
        )
        db.add(meal)
        db.commit()
        db.refresh(meal)
        
        # Create food items
        for item_data in meal_data["food_items"]:
            food_item = FoodItem(
                meal_id=meal.id,
                food_name=item_data["name"],
                food_id=f"demo_{item_data['name'].lower().replace(' ', '_')}",
                confidence=0.95,
                serving_size=item_data["quantity"],
                serving_unit=item_data["unit"],
                estimated_weight=item_data["quantity"]  # Assuming quantity is in grams
            )
            db.add(food_item)
            db.commit()
            db.refresh(food_item)
            
            # Create nutrition data for this food item
            nutrition = NutritionData(
                food_item_id=food_item.id,
                calories=item_data["calories"],
                protein=item_data["protein"],
                carbohydrates=item_data["carbs"],
                fat=item_data["fat"],
                serving_size=item_data["quantity"],
                serving_unit=item_data["unit"]
            )
            db.add(nutrition)
        
        db.commit()
    
    # Create sample badges
    sample_badges = [
        {
            "name": "First Meal",
            "description": "Congratulations on logging your first meal!",
            "icon": "🍽️",
            "category": "milestone",
            "rarity": "common",
            "progress": 1,
            "total": 1,
            "unlocked": 1
        },
        {
            "name": "Healthy Eater",
            "description": "Logged 3 healthy meals in one day",
            "icon": "🥗",
            "category": "achievement",
            "rarity": "uncommon",
            "progress": 3,
            "total": 3,
            "unlocked": 1
        },
        {
            "name": "Nutrition Master",
            "description": "Achieved balanced nutrition goals",
            "icon": "🏆",
            "category": "expertise",
            "rarity": "rare",
            "progress": 100,
            "total": 100,
            "unlocked": 1
        }
    ]
    
    for badge_data in sample_badges:
        badge = Badge(
            name=badge_data["name"],
            description=badge_data["description"],
            icon=badge_data["icon"],
            category=badge_data["category"],
            rarity=badge_data["rarity"],
            progress=badge_data["progress"],
            total=badge_data["total"],
            unlocked=badge_data["unlocked"]
        )
        db.add(badge)
    
    db.commit()
    
    return {
        "message": "Demo user data seeded successfully",
        "user_id": demo_user.id,
        "meals_created": len(sample_meals),
        "badges_created": len(sample_badges)
    }

@router.get("/nutrition-summary/{user_id}")
async def get_demo_nutrition_summary(user_id: int, db: Session = Depends(get_db)):
    """
    Get nutrition summary for demo user including daily, weekly, and monthly stats.
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Get nutrition data for the last 7 days
    from datetime import datetime, timedelta
    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)
    
    nutrition_data = db.query(NutritionData).join(FoodItem).join(Meal).filter(
        Meal.user_id == user_id,
        Meal.scan_timestamp >= start_date
    ).all()
    
    # Calculate daily averages
    daily_totals = {}
    for nutrition in nutrition_data:
        meal_date = nutrition.food_item.meal.scan_timestamp.date().isoformat()
        if meal_date not in daily_totals:
            daily_totals[meal_date] = {
                "calories": 0,
                "protein": 0,
                "carbs": 0,
                "fat": 0,
                "fiber": 0,
                "sugar": 0,
                "sodium": 0,
                "meal_count": 0
            }
        
        daily_totals[meal_date]["calories"] += nutrition.calories
        daily_totals[meal_date]["protein"] += nutrition.protein
        daily_totals[meal_date]["carbs"] += nutrition.carbs
        daily_totals[meal_date]["fat"] += nutrition.fat
        daily_totals[meal_date]["fiber"] += nutrition.fiber
        daily_totals[meal_date]["sugar"] += nutrition.sugar
        daily_totals[meal_date]["sodium"] += nutrition.sodium
        daily_totals[meal_date]["meal_count"] += 1
    
    # Calculate weekly averages
    total_days = len(daily_totals)
    if total_days > 0:
        weekly_averages = {
            "avg_calories": sum(day["calories"] for day in daily_totals.values()) / total_days,
            "avg_protein": sum(day["protein"] for day in daily_totals.values()) / total_days,
            "avg_carbs": sum(day["carbs"] for day in daily_totals.values()) / total_days,
            "avg_fat": sum(day["fat"] for day in daily_totals.values()) / total_days,
            "avg_fiber": sum(day["fiber"] for day in daily_totals.values()) / total_days,
            "avg_sugar": sum(day["sugar"] for day in daily_totals.values()) / total_days,
            "avg_sodium": sum(day["sodium"] for day in daily_totals.values()) / total_days,
            "total_meals": sum(day["meal_count"] for day in daily_totals.values())
        }
    else:
        weekly_averages = {
            "avg_calories": 0, "avg_protein": 0, "avg_carbs": 0, "avg_fat": 0,
            "avg_fiber": 0, "avg_sugar": 0, "avg_sodium": 0, "total_meals": 0
        }
    
    return {
        "user_id": user_id,
        "daily_totals": daily_totals,
        "weekly_averages": weekly_averages,
        "nutrition_goals": {
            "daily_calories": 2000,
            "daily_protein": 50,
            "daily_carbs": 250,
            "daily_fat": 65,
            "daily_fiber": 25,
            "daily_sugar": 50,
            "daily_sodium": 2300
        }
    }