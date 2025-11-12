"""
FastAPI Router for Malaysian Nutrition Analysis
Comprehensive endpoints for meal analysis, recipe search, and mood-food mapping
Optimized for Malaysian cuisine with dual API integration
"""

from fastapi import APIRouter, Depends, HTTPException, File, UploadFile, Form, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
import json
import logging
from datetime import datetime

from database import get_db
from services.auth_service import get_current_user
from models import User
from services.nutrition.dual_api_service import dual_api_service
from services.ai_ml.gemini_malaysian_integration import gemini_malaysian_integration
from services.ai_ml.langchain_tools.nutrition_tools import get_nutrition_tool
from middleware.security import InputValidator
from utils.error_handlers import ErrorHandler, create_success_response

logger = logging.getLogger(__name__)

router = APIRouter()

# Pydantic models for request/response schemas
class NutritionAnalysisRequest(BaseModel):
    """Request model for nutrition analysis"""
    food_query: str = Field(..., description="Food item or ingredient to analyze")
    prefer_api: Optional[str] = Field(default=None, description="Preferred API: 'edamam' or 'spoonacular'")
    portion_size: Optional[float] = Field(default=100.0, description="Portion size in grams")
    include_malaysian_context: Optional[bool] = Field(default=True, description="Include Malaysian cultural context")

class RecipeSearchRequest(BaseModel):
    """Request model for recipe search"""
    query: str = Field(..., description="Recipe search query")
    cuisine: Optional[str] = Field(default="malaysian", description="Cuisine type")
    dietary_restrictions: Optional[List[str]] = Field(default=None, description="Dietary restrictions")
    max_results: Optional[int] = Field(default=5, description="Maximum number of results")
    include_nutrition: Optional[bool] = Field(default=True, description="Include nutritional information")

class MoodFoodAnalysisRequest(BaseModel):
    """Request model for mood-food analysis"""
    current_mood: str = Field(..., description="Current emotional state")
    food_preferences: Optional[List[str]] = Field(default=None, description="Preferred food items")
    dietary_restrictions: Optional[List[str]] = Field(default=None, description="Dietary restrictions")
    spice_tolerance: Optional[str] = Field(default="medium", description="Spice tolerance level")

class MealPlanningRequest(BaseModel):
    """Request model for meal planning"""
    query: str = Field(..., description="Meal planning requirements")
    duration_days: Optional[int] = Field(default=7, description="Duration in days")
    meals_per_day: Optional[int] = Field(default=3, description="Number of meals per day")
    calories_per_day: Optional[int] = Field(default=2000, description="Target calories per day")
    cuisine_preference: Optional[str] = Field(default="malaysian", description="Preferred cuisine")
    dietary_restrictions: Optional[List[str]] = Field(default=None, description="Dietary restrictions")

@router.post("/analyze-nutrition")
async def analyze_nutrition(
    request: NutritionAnalysisRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Analyze nutritional content with Malaysian context
    
    - Uses dual API approach (Edamam + Spoonacular)
    - Includes Malaysian cultural context
    - Maps local ingredient names
    - Provides traditional wisdom
    """
    try:
        logger.info(f"Nutrition analysis request: {request.food_query} by user {current_user.id}")
        
        # Validate input
        is_valid, error_message = InputValidator.validate_string(request.food_query, "food_query")
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_message)
        
        # Get nutrition analysis
        result = await dual_api_service.analyze_nutrition(
            request.food_query, 
            request.prefer_api
        )
        
        if not result.get("success"):
            return ErrorHandler.handle_external_service_error("nutrition analysis", result.get("error"))
        
        # Add Malaysian context if requested
        if request.include_malaysian_context:
            malaysian_context = await _add_malaysian_nutrition_context(
                result["data"], 
                request.food_query
            )
            result["malaysian_context"] = malaysian_context
        
        # Adjust for portion size
        if request.portion_size != 100.0 and "nutrition_per_100g" in result.get("data", {}):
            factor = request.portion_size / 100.0
            original_nutrition = result["data"]["nutrition_per_100g"]
            result["data"]["nutrition_for_portion"] = {
                nutrient: round(value * factor, 2) 
                for nutrient, value in original_nutrition.items()
            }
            result["data"]["portion_size"] = request.portion_size
        
        # Log user preference
        await _log_user_nutrition_preference(current_user.id, request.food_query, result)
        
        return create_success_response(
            data=result,
            message=f"Nutrition analysis completed for {request.food_query}"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Nutrition analysis error: {str(e)}")
        return ErrorHandler.handle_internal_server_error("nutrition analysis", e)

@router.post("/analyze-meal-image")
async def analyze_meal_image(
    file: UploadFile = File(...),
    include_malaysian_context: bool = Form(default=True),
    text_query: Optional[str] = Form(default=None),
    current_user: User = Depends(get_current_user)
):
    """
    Analyze meal image with Malaysian cultural context
    
    - Uses Gemini Vision with Malaysian expertise
    - Identifies local dishes and ingredients
    - Provides cultural significance
    - Maps to nutritional data
    """
    try:
        logger.info(f"Meal image analysis request by user {current_user.id}")
        
        # Validate file
        is_valid, error_message = InputValidator.validate_file_upload(file)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_message)
        
        # Read image data
        image_data = await file.read()
        
        # Analyze with Malaysian context
        analysis_result = await gemini_malaysian_integration.analyze_meal_with_malaysian_context(
            image_data=image_data,
            text_query=text_query,
            user_preferences=await _get_user_preferences(current_user.id)
        )
        
        if not analysis_result.get("success"):
            return ErrorHandler.handle_external_service_error("meal image analysis", analysis_result.get("error"))
        
        # Get nutritional data for identified foods
        if analysis_result["analysis"].get("identified_foods"):
            nutrition_analysis = await _get_comprehensive_nutrition(
                analysis_result["analysis"]["identified_foods"]
            )
            analysis_result["nutrition"] = nutrition_analysis
        
        # Log analysis
        await _log_meal_analysis(current_user.id, analysis_result)
        
        return create_success_response(
            data=analysis_result,
            message="Meal image analysis completed with Malaysian context"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Meal image analysis error: {str(e)}")
        return ErrorHandler.handle_internal_server_error("meal image analysis", e)

@router.post("/search-recipes")
async def search_recipes(
    request: RecipeSearchRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Search recipes with Malaysian cuisine filters
    
    - Supports multiple dietary restrictions (halal, vegetarian)
    - Includes Malaysian regional specialties
    - Provides nutritional information
    - Cultural context for traditional dishes
    """
    try:
        logger.info(f"Recipe search request: {request.query} by user {current_user.id}")
        
        # Validate input
        is_valid, error_message = InputValidator.validate_string(request.query, "query")
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_message)
        
        # Search recipes
        result = await dual_api_service.search_recipes(
            request.query,
            request.cuisine,
            request.dietary_restrictions
        )
        
        if not result.get("success"):
            return ErrorHandler.handle_external_service_error("recipe search", result.get("error"))
        
        # Add Malaysian context to recipes
        if result.get("recipes"):
            for recipe in result["recipes"]:
                recipe["malaysian_context"] = await _add_recipe_malaysian_context(recipe)
                
                # Add nutrition if requested
                if request.include_nutrition:
                    recipe["nutrition"] = await _get_recipe_nutrition(recipe)
        
        # Log search preference
        await _log_recipe_search_preference(current_user.id, request.query, request.cuisine)
        
        return create_success_response(
            data=result,
            message=f"Found {len(result.get('recipes', []))} recipes for {request.query}"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Recipe search error: {str(e)}")
        return ErrorHandler.handle_internal_server_error("recipe search", e)

@router.post("/analyze-mood-food-connection")
async def analyze_mood_food_connection(
    request: MoodFoodAnalysisRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Analyze connection between mood and food preferences
    
    - Maps emotions to appropriate Malaysian dishes
    - Considers cultural comfort foods
    - Provides mood-appropriate recommendations
    - Includes dietary restrictions
    """
    try:
        logger.info(f"Mood-food analysis request: {request.current_mood} by user {current_user.id}")
        
        # Validate mood
        valid_moods = ["happy", "sad", "stressed", "energetic", "angry", "anxious", "neutral"]
        if request.current_mood.lower() not in valid_moods:
            raise HTTPException(
                status_code=400, 
                detail=f"Invalid mood. Valid moods: {', '.join(valid_moods)}"
            )
        
        # Analyze mood-food connection
        analysis_result = await gemini_malaysian_integration.analyze_food_mood_connection(
            current_mood=request.current_mood,
            food_preferences=request.food_preferences,
            dietary_restrictions=request.dietary_restrictions
        )
        
        if not analysis_result.get("success"):
            return ErrorHandler.handle_external_service_error("mood-food analysis", analysis_result.get("error"))
        
        # Get nutritional data for recommended dishes
        if analysis_result.get("malaysian_recommendations"):
            for recommendation in analysis_result["malaysian_recommendations"]:
                if recommendation.get("name"):
                    nutrition_result = await dual_api_service.analyze_nutrition(recommendation["name"])
                    recommendation["nutrition"] = nutrition_result.get("data") if nutrition_result.get("success") else None
        
        # Log mood analysis
        await _log_mood_analysis(current_user.id, request.current_mood, analysis_result)
        
        return create_success_response(
            data=analysis_result,
            message=f"Mood-food analysis completed for {request.current_mood}"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Mood-food analysis error: {str(e)}")
        return ErrorHandler.handle_internal_server_error("mood-food analysis", e)

@router.post("/create-meal-plan")
async def create_meal_plan(
    request: MealPlanningRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Create personalized Malaysian meal plan
    
    - Considers cultural preferences
    - Balances nutrition for Malaysian diet
    - Includes regional specialties
    - Respects dietary restrictions
    """
    try:
        logger.info(f"Meal planning request by user {current_user.id}")
        
        # Validate input
        is_valid, error_message = InputValidator.validate_string(request.query, "query")
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_message)
        
        # Get meal planning tool
        meal_planning_tool = get_nutrition_tool("meal_planning")
        
        if meal_planning_tool:
            result = await meal_planning_tool._arun(request.query)
            
            if not result.get("success"):
                return ErrorHandler.handle_external_service_error("meal planning", result.get("error"))
            
            # Enhance with Malaysian context
            meal_plan = result.get("meal_plan", {})
            if meal_plan.get("meals"):
                for day_meals in meal_plan["meals"]:
                    for meal in day_meals.get("daily_meals", []):
                        meal["malaysian_context"] = await _add_meal_malaysian_context(meal)
                        
                        # Get detailed nutrition
                        if meal.get("dish"):
                            nutrition_result = await dual_api_service.analyze_nutrition(meal["dish"])
                            meal["detailed_nutrition"] = nutrition_result.get("data") if nutrition_result.get("success") else None
            
            # Log meal plan
            await _log_meal_plan(current_user.id, meal_plan)
            
            return create_success_response(
                data=result,
                message=f"Created {request.duration_days}-day Malaysian meal plan"
            )
        
        else:
            return ErrorHandler.handle_internal_server_error("meal planning", "Meal planning tool not available")
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Meal planning error: {str(e)}")
        return ErrorHandler.handle_internal_server_error("meal planning", e)

@router.get("/malaysian-food-lookup/{food_name}")
async def malaysian_food_lookup(
    food_name: str,
    include_variations: bool = True,
    current_user: User = Depends(get_current_user)
):
    """
    Lookup Malaysian food information from local database
    
    - Provides cultural context
    - Includes regional variations
    - Traditional preparation methods
    - Health benefits and considerations
    """
    try:
        logger.info(f"Malaysian food lookup: {food_name} by user {current_user.id}")
        
        # Get Malaysian food lookup tool
        lookup_tool = get_nutrition_tool("malaysian_food_lookup")
        
        if lookup_tool:
            result = await lookup_tool._arun(food_name, include_variations)
            
            if not result.get("success"):
                return ErrorHandler.handle_not_found_error("Malaysian food", food_name)
            
            # Log lookup
            await _log_malaysian_food_lookup(current_user.id, food_name, result)
            
            return create_success_response(
                data=result,
                message=f"Found information for {food_name}"
            )
        
        else:
            return ErrorHandler.handle_internal_server_error("Malaysian food lookup", "Lookup tool not available")
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Malaysian food lookup error: {str(e)}")
        return ErrorHandler.handle_internal_server_error("Malaysian food lookup", e)

@router.get("/api-status")
async def get_api_status(
    current_user: User = Depends(get_current_user)
):
    """
    Get current API status and rate limit information
    
    - Shows Edamam and Spoonacular availability
    - Rate limit remaining counts
    - Cache statistics
    - Malaysian dishes cache status
    """
    try:
        status = dual_api_service.get_api_status()
        
        return create_success_response(
            data=status,
            message="API status retrieved successfully"
        )
        
    except Exception as e:
        logger.error(f"API status error: {str(e)}")
        return ErrorHandler.handle_internal_server_error("API status", e)

@router.get("/user-preferences")
async def get_user_preferences(
    current_user: User = Depends(get_current_user)
):
    """
    Get user's Malaysian cuisine preferences
    
    - Dietary restrictions
    - Spice tolerance
    - Regional preferences
    - Cultural considerations
    """
    try:
        preferences = await _get_user_preferences(current_user.id)
        
        return create_success_response(
            data=preferences,
            message="User preferences retrieved successfully"
        )
        
    except Exception as e:
        logger.error(f"Get user preferences error: {str(e)}")
        return ErrorHandler.handle_internal_server_error("get user preferences", e)

@router.post("/user-preferences")
async def update_user_preferences(
    preferences: Dict[str, Any],
    current_user: User = Depends(get_current_user)
):
    """
    Update user's Malaysian cuisine preferences
    
    - Save dietary restrictions
    - Store spice tolerance
    - Remember regional preferences
    - Update cultural considerations
    """
    try:
        await _update_user_preferences(current_user.id, preferences)
        
        return create_success_response(
            data=preferences,
            message="User preferences updated successfully"
        )
        
    except Exception as e:
        logger.error(f"Update user preferences error: {str(e)}")
        return ErrorHandler.handle_internal_server_error("update user preferences", e)

# Helper functions
async def _add_malaysian_nutrition_context(nutrition_data: Dict, food_query: str) -> Dict[str, Any]:
    """Add Malaysian cultural context to nutrition data"""
    context = {
        "local_ingredients": [],
        "cultural_significance": "unknown",
        "traditional_preparation": "unknown",
        "health_considerations": [],
        "regional_variations": []
    }
    
    # Map to Malaysian ingredients
    malaysian_mapping = {
        "rice": "nasi",
        "coconut milk": "santan",
        "chili": "cili",
        "shrimp paste": "belacan",
        "fermented soybean": "tempeh",
        "water spinach": "kangkung"
    }
    
    for ingredient in nutrition_data.get("ingredients", []):
        for english, malay in malaysian_mapping.items():
            if english.lower() in ingredient.lower():
                context["local_ingredients"].append({
                    "english": english,
                    "malay": malay,
                    "context": ingredient
                })
    
    return context

async def _add_recipe_malaysian_context(recipe: Dict) -> Dict[str, Any]:
    """Add Malaysian cultural context to recipe"""
    context = {
        "halal_status": "unknown",
        "regional_popularity": [],
        "festive_suitability": [],
        "traditional_pairings": [],
        "malaysian_variations": []
    }
    
    # Check for non-halal ingredients
    ingredients = [ing.lower() for ing in recipe.get("ingredients", [])]
    non_halal = ["pork", "bacon", "ham", "alcohol"]
    
    if not any(ing in ingredients for ing in non_halal):
        context["halal_status"] = "likely_halal"
    
    # Add regional popularity based on title
    title = recipe.get("title", "").lower()
    regional_mapping = {
        "penang": ["char kway teow", "assam laksa"],
        "kelantan": ["nasi kerabu", "ayam percik"],
        "sabah": ["hinava", "manok pansoh"],
        "sarawak": ["kolo mee", "sarawak laksa"]
    }
    
    for region, dishes in regional_mapping.items():
        if any(dish in title for dish in dishes):
            context["regional_popularity"].append(region)
    
    return context

async def _add_meal_malaysian_context(meal: Dict) -> Dict[str, Any]:
    """Add Malaysian cultural context to meal"""
    context = {
        "meal_timing_appropriateness": "appropriate",
        "cultural_etiquette": [],
        "traditional_accompaniments": [],
        "serving_suggestions": []
    }
    
    # Add traditional accompaniments based on dish
    dish = meal.get("dish", "").lower()
    accompaniments = {
        "nasi lemak": ["sambal", "ikan bilis", "timun"],
        "char kway teow": ["pickled_chilies", "chinese_tea"],
        "laksa": ["spoon", "lime", "chili_sauce"],
        "rendang": ["rice", "cucumber", "kerabu"]
    }
    
    for main_dish, sides in accompaniments.items():
        if main_dish in dish:
            context["traditional_accompaniments"] = sides
    
    return context

async def _get_comprehensive_nutrition(foods: List[str]) -> Dict[str, Any]:
    """Get comprehensive nutritional analysis for multiple foods"""
    nutrition_tool = get_nutrition_tool("ingredient_analysis")
    
    if nutrition_tool:
        result = await nutrition_tool._arun(foods, combine_nutrition=True)
        return result if result.get("success") else {}
    
    return {}

async def _get_recipe_nutrition(recipe: Dict) -> Dict[str, Any]:
    """Get nutritional information for recipe"""
    ingredients = recipe.get("ingredients", [])
    if not ingredients:
        return {}
    
    nutrition_tool = get_nutrition_tool("ingredient_analysis")
    
    if nutrition_tool:
        result = await nutrition_tool._arun(ingredients, combine_nutrition=True)
        return result if result.get("success") else {}
    
    return {}

# Database logging functions (simplified implementations)
async def _log_user_nutrition_preference(user_id: int, food_query: str, result: Dict):
    """Log user nutrition analysis preferences"""
    # Implementation would save to database
    pass

async def _log_meal_analysis(user_id: int, analysis_result: Dict):
    """Log meal analysis for user"""
    # Implementation would save to database
    pass

async def _log_recipe_search_preference(user_id: int, query: str, cuisine: str):
    """Log recipe search preferences"""
    # Implementation would save to database
    pass

async def _log_mood_analysis(user_id: int, mood: str, analysis_result: Dict):
    """Log mood analysis for user"""
    # Implementation would save to database
    pass

async def _log_meal_plan(user_id: int, meal_plan: Dict):
    """Log meal plan for user"""
    # Implementation would save to database
    pass

async def _log_malaysian_food_lookup(user_id: int, food_name: str, result: Dict):
    """Log Malaysian food lookup"""
    # Implementation would save to database
    pass

async def _get_user_preferences(user_id: int) -> Dict[str, Any]:
    """Get user preferences from database"""
    # Implementation would retrieve from database
    return {
        "dietary_restrictions": [],
        "spice_tolerance": "medium",
        "cuisine_preference": "malaysian",
        "regional_preferences": [],
        "cultural_considerations": []
    }

async def _update_user_preferences(user_id: int, preferences: Dict[str, Any]):
    """Update user preferences in database"""
    # Implementation would update database
    pass