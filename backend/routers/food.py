from fastapi import APIRouter, Depends, HTTPException, File, UploadFile, Form
from sqlalchemy.orm import Session
import os
import tempfile
from datetime import datetime
from typing import Optional, Dict, Any

from models import User
from database import get_db
from services.nutrition.composite_meal_service import CompositeMealService
from services.ai_ml.malaysian_meal_scanner import malaysian_meal_scanner
from services.auth_service import get_current_user
from middleware.security import InputValidator
from utils.error_handlers import ErrorHandler, create_success_response

router = APIRouter()

@router.post("/scan-meal")
async def scan_meal(
    file: UploadFile = File(...),
    user_id: Optional[str] = Form(default=None),
    notes: Optional[str] = Form(default=None),
    timestamp: Optional[str] = Form(default=None),
    current_user: User = Depends(get_current_user)
):
    """Enhanced meal scanner with Malaysian cultural context and AI analysis"""
    import asyncio
    
    try:
        # Validate file upload
        is_valid, error_message = InputValidator.validate_file_upload(file)
        if not is_valid:
            raise HTTPException(
                status_code=400,
                detail=error_message
            )
        
        # Read image data with timeout
        try:
            image_data = await asyncio.wait_for(
                file.read(),
                timeout=60.0  # 60 seconds timeout
            )
        except asyncio.TimeoutError:
            raise HTTPException(
                status_code=408,
                detail="Image upload timed out. Please try with a smaller image."
            )
        
        # Build user context for Malaysian meal scanner
        user_context = {
            "user_id": user_id or str(current_user.id),
            "dietary_restrictions": current_user.dietary_restrictions if hasattr(current_user, 'dietary_restrictions') else [],
            "health_goals": current_user.health_goals if hasattr(current_user, 'health_goals') else [],
            "spice_tolerance": getattr(current_user, 'spice_tolerance', 'medium'),
            "cultural_preferences": getattr(current_user, 'cultural_preferences', 'malaysian'),
            "timestamp": timestamp or datetime.now().isoformat(),
            "notes": notes or "Scanned via enhanced meal scanner"
        }
        
        # Use Malaysian meal scanner for comprehensive analysis with timeout
        try:
            analysis_result = await asyncio.wait_for(
                malaysian_meal_scanner.scan_malaysian_meal_with_medical_safety(
                    image_data=image_data,
                    user_context=user_context
                ),
                timeout=120.0  # 2 minutes timeout for AI analysis
            )
        except asyncio.TimeoutError:
            raise HTTPException(
                status_code=408,
                detail="AI analysis timed out. Please try with a smaller or clearer image."
            )
        
        if not analysis_result.get("success"):
            raise HTTPException(
                status_code=500,
                detail=f"Meal analysis failed: {analysis_result.get('error', 'Unknown error')}"
            )
        
        # Format response for frontend compatibility
        formatted_result = _format_malaysian_analysis_for_frontend(analysis_result)
        
        return create_success_response(
            data=formatted_result,
            message="Enhanced meal analysis completed with Malaysian cultural context"
        )
                
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Use centralized error handler
        return ErrorHandler.handle_external_service_error("enhanced meal analysis", e)

def _format_malaysian_analysis_for_frontend(analysis: Dict[str, Any]) -> Dict[str, Any]:
    """Format Malaysian meal scanner analysis for frontend compatibility"""
    meal_analysis = analysis.get("meal_analysis", {})
    
    # Extract detected foods with enhanced Malaysian context
    detected_foods = []
    for dish in meal_analysis.get("identified_dishes", []):
        food_info = {
            "name": dish,
            "name_malay": _get_malay_name(dish),
            "is_malaysian_food": _is_malaysian_dish(dish),
            "confidence": meal_analysis.get("confidence_score", 0.8),
            "enhanced": True,
            "source": "malaysian_ai_scanner",
            "category": _get_food_category(dish),
            "spice_level": _get_spice_level(dish),
            "halal": _is_halal_dish(dish),
            "nutrition": _estimate_nutrition_for_dish(dish),
            "allergens": _get_allergens_for_dish(dish),
            "dietary_tags": _get_dietary_tags(dish),
            "estimated_portion_grams": 150  # Default portion estimate
        }
        detected_foods.append(food_info)
    
    # Add ingredients as separate food items if available
    for ingredient in meal_analysis.get("ingredients", []):
        if not any(ing["name"].lower() in ingredient.lower() for ing in detected_foods):
            ingredient_info = {
                "name": ingredient,
                "is_malaysian_food": _is_malaysian_ingredient(ingredient),
                "enhanced": True,
                "source": "malaysian_ingredient_analysis",
                "category": "ingredient",
                "nutrition": _estimate_nutrition_for_ingredient(ingredient),
                "allergens": _get_allergens_for_ingredient(ingredient),
                "dietary_tags": _get_dietary_tags_for_ingredient(ingredient)
            }
            detected_foods.append(ingredient_info)
    
    # Calculate total nutrition
    total_nutrition = _calculate_total_nutrition(detected_foods)
    
    # Generate health analysis
    health_analysis = _generate_health_analysis(total_nutrition, detected_foods, analysis)
    
    # Create meal context
    meal_context = {
        "meal_type": _detect_meal_type(meal_analysis),
        "auto_detected": True,
        "timestamp": analysis.get("timestamp"),
        "cultural_context": analysis.get("preparation_context", {}),
        "seasonal_context": analysis.get("seasonal_context", {}),
        "malaysian_context": True
    }
    
    # Generate health insights
    health_insights = _generate_health_insights(analysis, detected_foods, health_analysis)
    
    return {
        "success": True,
        "detected_foods": detected_foods,
        "total_nutrition": total_nutrition,
        "health_analysis": health_analysis,
        "health_insights": health_insights,
        "meal_context": meal_context,
        "analysis_notes": f"Enhanced analysis with Malaysian cultural context. {analysis.get('practical_suggestions', [])[0] if analysis.get('practical_suggestions') else ''}",
        "enhancement_stats": {
            "total_foods": len(detected_foods),
            "enhanced_foods": len([f for f in detected_foods if f.get("enhanced")]),
            "malaysian_foods": len([f for f in detected_foods if f.get("is_malaysian_food")]),
            "data_sources": ["malaysian_ai_scanner", "gemini_vision", "local_database"]
        },
        "practical_suggestions": analysis.get("practical_suggestions", []),
        "medical_safety": analysis.get("medical_safety", {}),
        "cultural_insights": analysis.get("preparation_context", {}),
        "seasonal_insights": analysis.get("seasonal_context", {})
    }

# Helper functions for formatting
def _get_malay_name(dish: str) -> str:
    """Get Malay name for dish"""
    malay_names = {
        "nasi lemak": "Nasi Lemak",
        "char kway teow": "Char Kway Teow",
        "laksa": "Laksa",
        "rendang": "Rendang",
        "satay": "Satay",
        "roti canai": "Roti Canai"
    }
    return malay_names.get(dish.lower(), dish.title())

def _is_malaysian_dish(dish: str) -> bool:
    """Check if dish is Malaysian"""
    malaysian_dishes = [
        "nasi lemak", "char kway teow", "laksa", "rendang", "satay", 
        "roti canai", "mee goreng", "nasi goreng", "curry mee", 
        "hokkien mee", "assam laksa", "cendol", "kuih", "rojak"
    ]
    return any(malay_dish in dish.lower() for malay_dish in malaysian_dishes)

def _is_malaysian_ingredient(ingredient: str) -> bool:
    """Check if ingredient is Malaysian"""
    malaysian_ingredients = [
        "sambal", "belacan", "tempeh", "kangkung", "petai", 
        "santan", "lemongrass", "galangal", "tamarind", "serai"
    ]
    return any(malay_ing in ingredient.lower() for malay_ing in malaysian_ingredients)

def _get_food_category(dish: str) -> str:
    """Get food category"""
    categories = {
        "nasi lemak": "main_course",
        "char kway teow": "main_course", 
        "laksa": "soup_noodles",
        "rendang": "main_course",
        "satay": "appetizer",
        "roti canai": "bread",
        "cendol": "dessert",
        "kuih": "dessert"
    }
    return categories.get(dish.lower(), "unknown")

def _get_spice_level(dish: str) -> str:
    """Get spice level for dish"""
    spice_levels = {
        "nasi lemak": "medium",
        "char kway teow": "medium",
        "laksa": "hot",
        "rendang": "medium_hot",
        "satay": "medium",
        "roti canai": "mild"
    }
    return spice_levels.get(dish.lower(), "mild")

def _is_halal_dish(dish: str) -> bool:
    """Check if dish is halal"""
    non_halal = ["pork", "bacon", "ham", "alcohol"]
    return not any(nh in dish.lower() for nh in non_halal)

def _estimate_nutrition_for_dish(dish: str) -> Dict[str, Any]:
    """Estimate nutrition for Malaysian dish"""
    nutrition_db = {
        "nasi lemak": {"calories": 380, "protein": 12, "carbohydrates": 45, "fat": 18, "fiber": 3},
        "char kway teow": {"calories": 420, "protein": 15, "carbohydrates": 50, "fat": 20, "fiber": 2},
        "laksa": {"calories": 350, "protein": 18, "carbohydrates": 40, "fat": 15, "fiber": 3},
        "rendang": {"calories": 280, "protein": 25, "carbohydrates": 8, "fat": 18, "fiber": 2},
        "satay": {"calories": 200, "protein": 20, "carbohydrates": 5, "fat": 12, "fiber": 1}
    }
    return nutrition_db.get(dish.lower(), {"calories": 250, "protein": 15, "carbohydrates": 30, "fat": 10, "fiber": 2})

def _estimate_nutrition_for_ingredient(ingredient: str) -> Dict[str, Any]:
    """Estimate nutrition for ingredient"""
    return {"calories": 50, "protein": 2, "carbohydrates": 8, "fat": 1, "fiber": 1}

def _get_allergens_for_dish(dish: str) -> list:
    """Get allergens for dish"""
    allergens = []
    if "peanut" in dish.lower() or "satay" in dish.lower():
        allergens.append("peanuts")
    if "seafood" in dish.lower() or "laksa" in dish.lower():
        allergens.append("shellfish")
    if "roti" in dish.lower() or "nasi" in dish.lower():
        allergens.append("gluten")
    return allergens

def _get_allergens_for_ingredient(ingredient: str) -> list:
    """Get allergens for ingredient"""
    allergens = []
    if "peanut" in ingredient.lower():
        allergens.append("peanuts")
    if "shrimp" in ingredient.lower():
        allergens.append("shellfish")
    if "wheat" in ingredient.lower():
        allergens.append("gluten")
    return allergens

def _get_dietary_tags(dish: str) -> list:
    """Get dietary tags for dish"""
    tags = []
    if _is_halal_dish(dish):
        tags.append("halal")
    if "vegetable" in dish.lower() or "sayur" in dish.lower():
        tags.append("vegetarian")
    return tags

def _get_dietary_tags_for_ingredient(ingredient: str) -> list:
    """Get dietary tags for ingredient"""
    tags = []
    if "vegetable" in ingredient.lower():
        tags.append("vegetarian")
    if "vegan" in ingredient.lower():
        tags.append("vegan")
    return tags

def _calculate_total_nutrition(foods: list) -> Dict[str, Any]:
    """Calculate total nutrition from food list"""
    total = {"calories": 0, "protein": 0, "carbohydrates": 0, "fat": 0, "fiber": 0, "sugar": 0, "sodium": 0}
    for food in foods:
        nutrition = food.get("nutrition", {})
        for key in total:
            total[key] += nutrition.get(key, 0)
    return total

def _generate_health_analysis(total_nutrition: Dict, foods: list, analysis: Dict) -> Dict[str, Any]:
    """Generate health analysis"""
    calories = total_nutrition.get("calories", 0)
    protein = total_nutrition.get("protein", 0)
    fiber = total_nutrition.get("fiber", 0)
    
    # Calculate health score
    health_score = 75  # Base score
    
    # Adjust based on nutritional balance
    if calories < 400:
        health_score += 5
    elif calories > 800:
        health_score -= 10
    
    if protein > 20:
        health_score += 5
    elif protein < 10:
        health_score -= 5
    
    if fiber > 10:
        health_score += 10
    elif fiber < 5:
        health_score -= 5
    
    # Adjust for Malaysian food benefits
    malaysian_foods = len([f for f in foods if f.get("is_malaysian_food")])
    if malaysian_foods > 0:
        health_score += 5  # Bonus for traditional foods
    
    health_score = max(0, min(100, health_score))
    
    return {
        "health_score": health_score,
        "calorie_rating": "low" if calories < 400 else "medium" if calories < 700 else "high",
        "protein_rating": "low" if protein < 15 else "good" if protein < 25 else "high",
        "fiber_rating": "low" if fiber < 5 else "good" if fiber < 10 else "excellent",
        "balanced_meal": health_score >= 70
    }

def _detect_meal_type(meal_analysis: Dict) -> str:
    """Detect meal type from analysis"""
    dishes = [d.lower() for d in meal_analysis.get("identified_dishes", [])]
    
    if any(breakfast in d for breakfast in ["nasi lemak", "roti canai"] for d in dishes):
        return "breakfast"
    elif any(lunch in d for lunch in ["char kway teow", "mee goreng"] for d in dishes):
        return "lunch"
    elif any(dinner in d for dinner in ["rendang", "satay"] for d in dishes):
        return "dinner"
    elif any(dessert in d for dessert in ["cendol", "kuih"] for d in dishes):
        return "snack"
    else:
        return "lunch"  # Default

def _generate_health_insights(analysis: Dict, foods: list, health_analysis: Dict) -> Dict[str, Any]:
    """Generate comprehensive health insights"""
    insights = {
        "strengths": [],
        "concerns": [],
        "recommendations": []
    }
    
    # Add strengths
    if health_analysis.get("health_score", 0) >= 70:
        insights["strengths"].append("Well-balanced meal with good nutritional profile")
    
    malaysian_foods = [f for f in foods if f.get("is_malaysian_food")]
    if malaysian_foods:
        insights["strengths"].append(f"Contains {len(malaysian_foods)} traditional Malaysian dishes with cultural benefits")
    
    high_protein_foods = [f for f in foods if f.get("nutrition", {}).get("protein", 0) > 15]
    if high_protein_foods:
        insights["strengths"].append("Good protein content for muscle maintenance")
    
    # Add concerns
    total_calories = sum(f.get("nutrition", {}).get("calories", 0) for f in foods)
    if total_calories > 700:
        insights["concerns"].append("High calorie content - consider portion control")
    
    high_fat_foods = [f for f in foods if f.get("nutrition", {}).get("fat", 0) > 20]
    if high_fat_foods:
        insights["concerns"].append("High fat content - balance with vegetables")
    
    # Add recommendations from Malaysian analysis
    practical_suggestions = analysis.get("practical_suggestions", [])
    if practical_suggestions:
        insights["recommendations"].extend(practical_suggestions[:3])  # Limit to top 3
    
    # Add general recommendations
    if health_analysis.get("fiber_rating") == "low":
        insights["recommendations"].append("Add more fiber-rich vegetables or ulam to your meal")
    
    if len(malaysian_foods) == 0:
        insights["recommendations"].append({
            "type": "malaysian_foods",
            "title": "🇲🇾 Try Malaysian Options",
            "description": "Consider adding traditional Malaysian foods for cultural and nutritional benefits",
            "foods": [
                {"name": "Ulam Salad", "name_malay": "Ulam", "description": "Traditional Malay herb salad", "nutrition": {"calories": 50}},
                {"name": "Air Kelapa", "name_malay": "Air Kelapa", "description": "Fresh coconut water", "nutrition": {"calories": 45}}
            ]
        })
    
    return insights
