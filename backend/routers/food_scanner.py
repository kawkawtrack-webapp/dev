from fastapi import APIRouter, HTTPException, UploadFile, File, Form, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import requests
import os
from typing import Optional, List
from datetime import datetime

from db.database import get_db
from models import (
    Meal,
    MealImage,
    FoodItem,
    NutritionData,
    MealResponse,
    MealScanResponse,
    MealScanRequest,
)
from services.ai_ml.gemini_meal_recognition import GeminiMealRecognitionService
from services.core.image_service import ImageService
from services.nutrition.unified_nutrition_service import UnifiedNutritionService
from services.core.jwt_service import get_current_user
from utils.meal_time_detector import (
    detect_meal_time_from_timestamp,
    get_meal_time_display_info,
)

import models

router = APIRouter()

# Initialize services
meal_recognition_service = GeminiMealRecognitionService()

image_service = ImageService()
unified_nutrition = UnifiedNutritionService()


@router.get("/product/{barcode}")
async def get_product_info(barcode: str):
    """
    Get product information from Open Food Facts API
    """
    try:
        url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        if data.get("status") == 1:
            product = data.get("product", {})
            return {
                "success": True,
                "product": {
                    "name": product.get("product_name", "Unknown"),
                    "brand": product.get("brands", "Unknown"),
                    "categories": product.get("categories", ""),
                    "ingredients": product.get("ingredients_text", ""),
                    "nutrition": product.get("nutriments", {}),
                    "image_url": product.get("image_url", ""),
                },
            }
        else:
            return {"success": False, "message": "Product not found"}

    except requests.RequestException as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch product data: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")


@router.post("/scan-meal", response_model=MealScanResponse)
async def scan_meal(
    image: UploadFile = File(...),
    meal_type: Optional[str] = Form(None),
    timestamp: Optional[str] = Form(None),
    notes: Optional[str] = Form(None),
    user_id: Optional[int] = Form(None),
    db: Session = Depends(get_db),
):
    """
    Upload and analyze a meal image with automatic meal time detection
    """
    try:
        # Parse timestamp and detect meal time if not provided
        meal_timestamp = None
        if timestamp:
            try:
                meal_timestamp = datetime.fromisoformat(
                    timestamp.replace("Z", "+00:00")
                )
            except ValueError:
                # Try parsing without timezone info
                try:
                    meal_timestamp = datetime.fromisoformat(timestamp)
                except ValueError:
                    meal_timestamp = datetime.now()
        else:
            meal_timestamp = datetime.now()

        # Auto-detect meal type if not provided
        original_meal_type = meal_type
        if not meal_type:
            meal_type = detect_meal_time_from_timestamp(meal_timestamp)

        # Get meal time display info for enhanced response
        meal_time_info = get_meal_time_display_info(meal_type)
        # Save uploaded image
        filename, file_path, file_size, dimensions = await image_service.save_image(
            image
        )

        # Create meal image record
        meal_image = MealImage(
            filename=filename,
            original_filename=image.filename or "unknown",
            file_path=file_path,
            file_size=file_size,
            content_type=image.content_type or "image/jpeg",
        )
        db.add(meal_image)
        db.flush()  # Get the ID

        # Get image data for analysis
        image_data = await image_service.get_image_data(file_path)
        if not image_data:
            raise HTTPException(status_code=500, detail="Failed to read uploaded image")

        # Analyze meal image
        print(
            f"🔍 Starting meal analysis for user_id: {user_id}, meal_type: {meal_type}"
        )
        analysis_result = meal_recognition_service.analyze_meal_image(image_data)
        print(
            f"✅ Analysis completed, success: {analysis_result.get('success', False)}"
        )

        if not analysis_result.get("success"):
            raise HTTPException(
                status_code=400,
                detail=analysis_result.get("error", "Failed to analyze image"),
            )

        if "analysis" in analysis_result:
            # Enhanced AI response format
            analysis = analysis_result["analysis"]
            detected_foods = analysis.get("detected_foods", [])
            total_nutrition = analysis.get("total_nutrition", {})
            health_analysis = analysis.get("health_analysis", {})
            health_insights = analysis.get("health_insights", {})
            meal_context = analysis.get("meal_context", {})
            confidence = analysis.get("confidence", 0.0)
            total_calories = total_nutrition.get("calories", 0.0)
            health_score = health_analysis.get("health_score", 75)
            analysis_notes = analysis.get("analysis_notes", "")

        # Create meal record with timestamp
        meal = Meal(
            image_id=meal_image.id,
            user_id=user_id,
            scan_timestamp=meal_timestamp,
            confidence_score=confidence,
            total_calories=total_calories,
            meal_type=meal_type,
            notes=notes,
        )
        db.add(meal)
        db.flush()  # Get the ID

        # Create food items and nutrition data
        total_weight = 0.0

        for food_data in detected_foods:
            # Handle different data formats
            if "nutrition" in food_data:
                # Gemini format
                food_name = food_data.get("name", "Unknown")
                estimated_weight = food_data.get("estimated_portion_grams", 100.0)
                nutrition_info = food_data.get("nutrition", {})
                food_confidence = food_data.get("confidence", 0.85)
            else:
                # If not in Gemini format, skip this item
                continue

            total_weight += estimated_weight

            # Create food item
            food_item = FoodItem(
                meal_id=meal.id,
                food_name=food_name,
                food_id=food_data.get("food_id"),
                confidence=food_confidence,
                serving_size=100.0,  # Standardize to 100g
                serving_unit="g",
                estimated_weight=estimated_weight,
            )
            db.add(food_item)
            db.flush()  # Get the ID

            # Create nutrition data
            nutrition = NutritionData(
                food_item_id=food_item.id,
                calories=nutrition_info.get("calories", 0.0),
                protein=nutrition_info.get("protein", 0.0),
                carbohydrates=nutrition_info.get("carbohydrates", 0.0),
                fat=nutrition_info.get("fat", 0.0),
                fiber=nutrition_info.get("fiber", 0.0),
                sugar=nutrition_info.get("sugar", 0.0),
                sodium=nutrition_info.get("sodium", 0.0),
                serving_size=100.0,  # Standardize to 100g
                serving_unit="g",
            )
            db.add(nutrition)

        # Update meal with total weight
        meal.total_weight = total_weight

        # Commit all changes
        db.commit()

        # Refresh to get relationships
        db.refresh(meal)

        # Enhance meal context with meal time information
        enhanced_meal_context = meal_context.copy() if meal_context else {}
        enhanced_meal_context.update(
            {
                "meal_type": meal_type,
                "meal_time_info": meal_time_info,
                "timestamp": meal_timestamp.isoformat(),
                "auto_detected": not bool(
                    original_meal_type
                ),  # True if meal_type was auto-detected
                "timezone": "Asia/Kuala_Lumpur",
            }
        )

        return MealScanResponse(
            success=True,
            message="Meal analyzed successfully",
            meal=MealResponse.from_orm(meal),
            health_analysis=health_analysis,
            health_insights=health_insights,
            meal_context=enhanced_meal_context,
            enhanced_food_items=detected_foods,
            total_nutrition=total_nutrition,
            analysis_notes=analysis_notes,
        )

    except HTTPException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to process meal: {str(e)}")


@router.get("/meals", response_model=List[MealResponse])
async def get_meals(
    user_id: Optional[int] = None,
    limit: int = 20,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    """
    Get list of scanned meals
    """
    query = db.query(Meal)

    if user_id:
        query = query.filter(Meal.user_id == user_id)

    meals = query.offset(offset).limit(limit).all()
    return [MealResponse.from_orm(meal) for meal in meals]


@router.get("/meals/{meal_id}", response_model=MealResponse)
async def get_meal(meal_id: int, db: Session = Depends(get_db)):
    """
    Get specific meal details
    """
    meal = db.query(Meal).filter(Meal.id == meal_id).first()

    if not meal:
        raise HTTPException(status_code=404, detail="Meal not found")

    return MealResponse.from_orm(meal)


@router.delete("/meals/{meal_id}")
async def delete_meal(meal_id: int, db: Session = Depends(get_db)):
    """
    Delete a meal record
    """
    meal = db.query(Meal).filter(Meal.id == meal_id).first()

    if not meal:
        raise HTTPException(status_code=404, detail="Meal not found")

    # Delete associated image file
    if meal.image and meal.image.file_path:
        image_service.delete_image(meal.image.file_path)

    # Delete from database (cascade will handle related records)
    db.delete(meal)
    db.commit()

    return {"success": True, "message": "Meal deleted successfully"}


@router.get("/images/{filename}")
async def get_image(filename: str):
    """
    Serve meal images
    """
    file_path = os.path.join(image_service.upload_dir, filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Image not found")

    return FileResponse(file_path)


@router.post("/search-food")
async def search_food(query: str):
    """
    Search for food items
    """
    try:
        results = meal_recognition_service.search_food(query)
        return {"success": True, "results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")


@router.get("/food/{food_id}/nutrition")
async def get_food_nutrition(food_id: str):
    """
    Get nutrition information for a specific food
    """
    try:
        # For demo, we'll use the food name as search query
        nutrition_data = meal_recognition_service.get_food_nutrition(food_id)

        if not nutrition_data:
            raise HTTPException(status_code=404, detail="Food not found")

        return {"success": True, "nutrition": nutrition_data}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to get nutrition data: {str(e)}"
        )


# ============================================
# NEW ENDPOINTS - Multi-API Nutrition Search
# ============================================


@router.post("/search-nutrition")
async def search_nutrition(
    query: str,
    barcode: Optional[str] = None,
    food_type: str = "generic",
    portion_grams: Optional[float] = None,
):
    """
    Search for nutrition data across multiple sources

    Args:
        query: Food name to search
        barcode: Optional barcode for packaged foods
        food_type: Type of food (packaged, fresh, generic, restaurant)
        portion_grams: Optional portion size in grams

    Returns:
        Nutrition data from best available source
    """
    try:
        if portion_grams:
            result = unified_nutrition.get_detailed_nutrition(
                food_name=query, portion_grams=portion_grams
            )
        else:
            result = unified_nutrition.get_nutrition_data(
                food_name=query, barcode=barcode, food_type=food_type
            )

        if result:
            return {"success": True, "data": result}
        else:
            return {
                "success": False,
                "message": "No nutrition data found for this food",
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")





@router.post("/compare-foods")
async def compare_foods(food_names: List[str]):
    """
    Compare nutrition data for multiple foods

    Args:
        food_names: List of food names to compare

    Returns:
        Nutrition comparison data
    """
    try:
        results = unified_nutrition.compare_foods(food_names)

        if not results:
            return {
                "success": False,
                "message": "No nutrition data found for any of the foods",
            }

        return {"success": True, "count": len(results), "comparison": results}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Comparison failed: {str(e)}")


@router.get("/barcode/{barcode}")
async def lookup_barcode(barcode: str):
    """
    Look up product by barcode using Open Food Facts

    Args:
        barcode: Product barcode (EAN-13, UPC, etc.)

    Returns:
        Product information including nutrition data
    """
    try:
        result = unified_nutrition.get_nutrition_data(
            food_name="",  # Not needed for barcode lookup
            barcode=barcode,
            food_type="packaged",
        )

        if result:
            return {"success": True, "product": result}
        else:
            return {
                "success": False,
                "message": f"No product found for barcode: {barcode}",
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Barcode lookup failed: {str(e)}")


# ============================================
# MALAYSIAN FOOD ENDPOINTS
# ============================================


@router.get("/malaysian/search/{query}")
async def search_malaysian_foods(query: str, limit: int = 10):
    """
    Search Malaysian food databases (MyNutriWeb + DietMate)

    Args:
        query: Search query (supports Malay and English)
        limit: Maximum number of results

    Returns:
        Malaysian food nutrition data
    """
    try:
        result = unified_nutrition.get_nutrition_data(
            food_name=query, food_type="malaysian", prefer_malaysian=True
        )

        if result:
            return {"success": True, "data": result}
        else:
            return {
                "success": False,
                "message": f"No Malaysian food data found for: {query}",
            }

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Malaysian food search failed: {str(e)}"
        )


@router.get("/malaysian/recommendations")
async def get_malaysian_meal_recommendations(
    meal_type: str = "lunch", dietary_preference: str = "balanced"
):
    """
    Get Malaysian meal recommendations

    Args:
        meal_type: breakfast, lunch, dinner, snack
        dietary_preference: balanced, low-carb, high-protein, vegetarian

    Returns:
        List of recommended Malaysian meals
    """
    try:
        from services.dietmate_service import DietMateService

        dietmate = DietMateService()

        recommendations = dietmate.get_meal_recommendations(
            meal_type=meal_type, dietary_preference=dietary_preference
        )

        return {
            "success": True,
            "meal_type": meal_type,
            "dietary_preference": dietary_preference,
            "recommendations": recommendations,
        }

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to get recommendations: {str(e)}"
        )


@router.put("/meals/{meal_id}/meal-time")
async def update_meal_time(
    meal_id: int,
    meal_type: str,
    timestamp: Optional[str] = None,
    db: Session = Depends(get_db),
):
    """
    Update meal time for an existing meal
    """
    try:
        # Find the meal
        meal = db.query(Meal).filter(Meal.id == meal_id).first()
        if not meal:
            raise HTTPException(status_code=404, detail="Meal not found")

        # Parse timestamp if provided
        if timestamp:
            try:
                meal_timestamp = datetime.fromisoformat(
                    timestamp.replace("Z", "+00:00")
                )
            except ValueError:
                try:
                    meal_timestamp = datetime.fromisoformat(timestamp)
                except ValueError:
                    raise HTTPException(
                        status_code=400, detail="Invalid timestamp format"
                    )
        else:
            meal_timestamp = meal.scan_timestamp

        # Validate meal type
        from utils.meal_time_detector import meal_time_detector

        if not meal_time_detector.is_valid_meal_type(meal_type):
            raise HTTPException(status_code=400, detail="Invalid meal type")

        # Update meal
        meal.meal_type = meal_type
        if timestamp:
            meal.scan_timestamp = meal_timestamp

        db.commit()
        db.refresh(meal)

        # Get meal time display info
        meal_time_info = get_meal_time_display_info(meal_type)

        return {
            "success": True,
            "message": "Meal time updated successfully",
            "meal": MealResponse.from_orm(meal),
            "meal_time_info": meal_time_info,
        }

    except HTTPException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500, detail=f"Failed to update meal time: {str(e)}"
        )


@router.get("/meal-times")
async def get_available_meal_times():
    """
    Get all available meal times with their display information
    """
    from utils.meal_time_detector import meal_time_detector

    meal_types = meal_time_detector.get_all_meal_types()
    meal_times_info = []

    for meal_type in meal_types:
        info = get_meal_time_display_info(meal_type)
        meal_times_info.append(
            {
                "value": meal_type,
                "label": info["display_name"],
                "emoji": info["emoji"],
                "description": info["description"],
                "typical_time": info["typical_time"],
            }
        )

    return {"success": True, "meal_times": meal_times_info}


@router.get("/malaysian/popular")
async def get_popular_malaysian_foods():
    """
    Get list of popular Malaysian foods with nutrition data

    Returns:
        List of popular Malaysian foods
    """
    try:
        from services.nutrition.mynutriweb_service import MyNutriWebService

        mynutriweb = MyNutriWebService()

        popular_foods = [
            "Nasi Lemak",
            "Roti Canai",
            "Rendang",
            "Char Kway Teow",
            "Laksa",
            "Satay",
            "Nasi Goreng",
            "Mee Goreng",
            "Teh Tarik",
        ]

        results = []
        for food_name in popular_foods:
            foods = mynutriweb.search_foods(food_name, limit=1)
            if foods:
                results.append(foods[0])

        return {"success": True, "count": len(results), "popular_foods": results}

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to get popular foods: {str(e)}"
        )