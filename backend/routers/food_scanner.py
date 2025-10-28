from fastapi import APIRouter, HTTPException, UploadFile, File, Form, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import requests
import os
from typing import Optional, List

from db.database import get_db
from models import (
    Meal, MealImage, FoodItem, NutritionData,
    MealResponse, MealScanResponse, MealScanRequest
)
from services.meal_recognition import MealRecognitionService
from services.gemini_meal_recognition import OpenRouterMealRecognitionService
from services.core.image_service import ImageService

router = APIRouter()

# Initialize services
try:
    # Try to use OpenRouter service first
    meal_recognition_service = OpenRouterMealRecognitionService()
    print("Using OpenRouter AI for meal recognition")
except Exception as e:
    # Fallback to FatSecret service
    meal_recognition_service = MealRecognitionService()
    print(f"Falling back to FatSecret service: {e}")

image_service = ImageService()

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
                    "image_url": product.get("image_url", "")
                }
            }
        else:
            return {
                "success": False,
                "message": "Product not found"
            }
            
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch product data: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")

@router.post("/scan-meal", response_model=MealScanResponse)
async def scan_meal(
    image: UploadFile = File(...),
    meal_type: Optional[str] = Form(None),
    notes: Optional[str] = Form(None),
    user_id: Optional[int] = Form(None),
    db: Session = Depends(get_db)
):
    """
    Upload and analyze a meal image
    """
    try:
        # Save uploaded image
        filename, file_path, file_size, dimensions = await image_service.save_image(image)
        
        # Create meal image record
        meal_image = MealImage(
            filename=filename,
            original_filename=image.filename or "unknown",
            file_path=file_path,
            file_size=file_size,
            content_type=image.content_type or "image/jpeg"
        )
        db.add(meal_image)
        db.flush()  # Get the ID
        
        # Get image data for analysis
        image_data = await image_service.get_image_data(file_path)
        if not image_data:
            raise HTTPException(status_code=500, detail="Failed to read uploaded image")
        
        # Analyze meal image
        analysis_result = meal_recognition_service.analyze_meal_image(image_data)
        
        if not analysis_result.get("success"):
            raise HTTPException(
                status_code=400, 
                detail=analysis_result.get("error", "Failed to analyze image")
            )
        
        # Handle different response formats (Enhanced AI vs FatSecret)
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
        else:
            # FatSecret response format (fallback)
            detected_foods = analysis_result.get("nutrition_data", [])
            confidence = analysis_result.get("confidence", 0.0)
            total_calories = analysis_result.get("total_calories", 0.0)
            health_score = 75  # Default health score for fallback
            health_analysis = {}
            health_insights = {}
            meal_context = {}
            analysis_notes = "Analysis completed using fallback service"
        
        # Create meal record
        meal = Meal(
            image_id=meal_image.id,
            user_id=user_id,
            confidence_score=confidence,
            total_calories=total_calories,
            meal_type=meal_type,
            notes=notes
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
                # FatSecret format
                food_name = food_data.get("food_name", "Unknown")
                estimated_weight = meal_recognition_service.estimate_portion_size(
                    image_data, food_name
                )
                nutrition_info = food_data
                food_confidence = 0.85
            
            total_weight += estimated_weight
            
            # Create food item
            food_item = FoodItem(
                meal_id=meal.id,
                food_name=food_name,
                food_id=food_data.get("food_id"),
                confidence=food_confidence,
                serving_size=100.0,  # Standardize to 100g
                serving_unit="g",
                estimated_weight=estimated_weight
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
                serving_unit="g"
            )
            db.add(nutrition)
        
        # Update meal with total weight
        meal.total_weight = total_weight
        
        # Commit all changes
        db.commit()
        
        # Refresh to get relationships
        db.refresh(meal)
        
        return MealScanResponse(
            success=True,
            message="Meal analyzed successfully",
            meal=MealResponse.from_orm(meal),
            health_analysis=health_analysis,
            health_insights=health_insights,
            meal_context=meal_context,
            enhanced_food_items=detected_foods,
            total_nutrition=total_nutrition,
            analysis_notes=analysis_notes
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
    db: Session = Depends(get_db)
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
        return {
            "success": True,
            "results": results
        }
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
        
        return {
            "success": True,
            "nutrition": nutrition_data
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get nutrition data: {str(e)}")