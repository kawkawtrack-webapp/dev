"""
LangChain Tools for Nutrition Analysis
Structured tool classes for ingredient parsing, nutrition analysis, and recipe search
Optimized for Malaysian cuisine
"""

from typing import Dict, List, Optional, Any, Type
from pydantic import BaseModel, Field
from langchain.tools import BaseTool
import json
import asyncio
from datetime import datetime, timedelta

from ...nutrition.dual_api_service import dual_api_service
from ...nutrition.malaysian_food_database import malaysian_food_db

class NutritionAnalysisInput(BaseModel):
    """Input schema for nutrition analysis tool"""
    food_query: str = Field(description="Food item or ingredient to analyze")
    prefer_api: Optional[str] = Field(default=None, description="Preferred API: 'edamam' or 'spoonacular'")
    portion_size: Optional[float] = Field(default=100.0, description="Portion size in grams")

class RecipeSearchInput(BaseModel):
    """Input schema for recipe search tool"""
    query: str = Field(description="Recipe search query")
    cuisine: Optional[str] = Field(default="malaysian", description="Cuisine type (malaysian, chinese, indian, etc.)")
    dietary_restrictions: Optional[List[str]] = Field(default=None, description="Dietary restrictions (halal, vegetarian, vegan)")
    max_results: Optional[int] = Field(default=5, description="Maximum number of results")

class IngredientAnalysisInput(BaseModel):
    """Input schema for ingredient analysis tool"""
    ingredients: List[str] = Field(description="List of ingredients to analyze")
    combine_nutrition: Optional[bool] = Field(default=True, description="Whether to combine nutrition values")

class MalaysianFoodLookupInput(BaseModel):
    """Input schema for Malaysian food lookup tool"""
    food_name: str = Field(description="Malaysian food name to lookup")
    include_variations: Optional[bool] = Field(default=True, description="Include regional variations")

class NutritionAnalysisTool(BaseTool):
    """Tool for analyzing nutrition of food items"""
    name: str = "nutrition_analysis"
    description: str = "Analyze nutritional content of food items using Edamam and Spoonacular APIs"
    args_schema: Type[BaseModel] = NutritionAnalysisInput
    
    def _run(self, food_query: str, prefer_api: Optional[str] = None, portion_size: float = 100.0) -> Dict[str, Any]:
        """Run the tool synchronously"""
        return asyncio.run(self._arun(food_query, prefer_api, portion_size))
    
    async def _arun(self, food_query: str, prefer_api: Optional[str] = None, portion_size: float = 100.0) -> Dict[str, Any]:
        """Run the tool asynchronously"""
        try:
            # Get nutrition analysis
            result = await dual_api_service.analyze_nutrition(food_query, prefer_api)
            
            if not result.get("success"):
                return {
                    "success": False,
                    "error": result.get("error", "Unknown error"),
                    "food_query": food_query
                }
            
            # Adjust for portion size if not 100g
            nutrition_data = result["data"]
            if portion_size != 100.0 and "nutrition_per_100g" in nutrition_data:
                factor = portion_size / 100.0
                original_nutrition = nutrition_data["nutrition_per_100g"]
                nutrition_data["nutrition_for_portion"] = {
                    nutrient: round(value * factor, 2) 
                    for nutrient, value in original_nutrition.items()
                }
                nutrition_data["portion_size"] = portion_size
            
            return {
                "success": True,
                "food_query": food_query,
                "nutrition_data": nutrition_data,
                "source": result.get("source"),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Nutrition analysis failed: {str(e)}",
                "food_query": food_query
            }

class RecipeSearchTool(BaseTool):
    """Tool for searching recipes with Malaysian cuisine filters"""
    name: str = "recipe_search"
    description: str = "Search for recipes with Malaysian cuisine filters and dietary restrictions"
    args_schema: Type[BaseModel] = RecipeSearchInput
    
    def _run(self, query: str, cuisine: str = "malaysian", dietary_restrictions: Optional[List[str]] = None, max_results: int = 5) -> Dict[str, Any]:
        """Run the tool synchronously"""
        return asyncio.run(self._arun(query, cuisine, dietary_restrictions, max_results))
    
    async def _arun(self, query: str, cuisine: str = "malaysian", dietary_restrictions: Optional[List[str]] = None, max_results: int = 5) -> Dict[str, Any]:
        """Run the tool asynchronously"""
        try:
            # Search recipes
            result = await dual_api_service.search_recipes(query, cuisine, dietary_restrictions or [])
            
            if not result.get("success"):
                return {
                    "success": False,
                    "error": result.get("error", "Unknown error"),
                    "query": query
                }
            
            # Limit results
            recipes = result.get("recipes", [])[:max_results]
            
            # Add Malaysian context to recipes
            for recipe in recipes:
                recipe["malaysian_context"] = self._add_malaysian_context(recipe, cuisine)
            
            return {
                "success": True,
                "query": query,
                "cuisine": cuisine,
                "dietary_restrictions": dietary_restrictions,
                "recipes": recipes,
                "total_results": len(recipes),
                "source": result.get("source"),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Recipe search failed: {str(e)}",
                "query": query
            }
    
    def _add_malaysian_context(self, recipe: Dict, cuisine: str) -> Dict[str, Any]:
        """Add Malaysian cultural context to recipes"""
        context = {
            "halal_status": "unknown",
            "malaysian_variations": [],
            "traditional_pairings": [],
            "festive_suitability": [],
            "regional_popularity": []
        }
        
        # Check for halal indicators
        ingredients = [ing.lower() for ing in recipe.get("ingredients", [])]
        non_halal_ingredients = ["pork", "bacon", "ham", "alcohol"]
        
        if not any(ing in ingredients for ing in non_halal_ingredients):
            context["halal_status"] = "likely_halal"
        
        # Add regional popularity based on cuisine
        if cuisine.lower() == "malaysian":
            context["regional_popularity"] = ["penang", "kuala_lumpur", "johor", "malacca"]
        
        # Add festive suitability
        recipe_title = recipe.get("title", "").lower()
        festive_keywords = {
            "hari_raya": ["rendang", "ketupat", "satay", "lemang"],
            "chinese_new_year": ["yee_sang", "nian_gao", "tang_yuan"],
            "deepavali": ["murukku", "ladoo", "payasam"]
        }
        
        for festival, foods in festive_keywords.items():
            if any(food in recipe_title for food in foods):
                context["festive_suitability"].append(festival)
        
        return context

class IngredientAnalysisTool(BaseTool):
    """Tool for analyzing multiple ingredients and combining nutrition"""
    name: str = "ingredient_analysis"
    description: str = "Analyze multiple ingredients and combine their nutritional values"
    args_schema: Type[BaseModel] = IngredientAnalysisInput
    
    def _run(self, ingredients: List[str], combine_nutrition: bool = True) -> Dict[str, Any]:
        """Run the tool synchronously"""
        return asyncio.run(self._arun(ingredients, combine_nutrition))
    
    async def _arun(self, ingredients: List[str], combine_nutrition: bool = True) -> Dict[str, Any]:
        """Run the tool asynchronously"""
        try:
            ingredient_results = []
            combined_nutrition = {
                "calories": 0, "protein": 0, "carbs": 0, "fat": 0,
                "fiber": 0, "sugar": 0, "sodium": 0,
                "potassium": 0, "calcium": 0, "iron": 0
            }
            
            # Analyze each ingredient
            for ingredient in ingredients:
                result = await dual_api_service.analyze_nutrition(ingredient)
                
                ingredient_result = {
                    "ingredient": ingredient,
                    "success": result.get("success", False),
                    "data": result.get("data") if result.get("success") else None,
                    "error": result.get("error") if not result.get("success") else None
                }
                
                ingredient_results.append(ingredient_result)
                
                # Add to combined nutrition if successful
                if combine_nutrition and result.get("success"):
                    nutrition = result["data"].get("nutrition_per_100g", {})
                    for nutrient in combined_nutrition:
                        combined_nutrition[nutrient] += nutrition.get(nutrient, 0)
            
            # Calculate percentages for combined nutrition
            if combine_nutrition and ingredient_results:
                total_calories = combined_nutrition["calories"]
                if total_calories > 0:
                    combined_nutrition["percentages"] = {
                        "protein": round((combined_nutrition["protein"] * 4 / total_calories) * 100, 1),
                        "carbs": round((combined_nutrition["carbs"] * 4 / total_calories) * 100, 1),
                        "fat": round((combined_nutrition["fat"] * 9 / total_calories) * 100, 1)
                    }
            
            return {
                "success": True,
                "ingredients": ingredient_results,
                "combined_nutrition": combined_nutrition if combine_nutrition else None,
                "total_ingredients": len(ingredients),
                "successful_analyses": len([r for r in ingredient_results if r["success"]]),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Ingredient analysis failed: {str(e)}",
                "ingredients": ingredients
            }

class MalaysianFoodLookupTool(BaseTool):
    """Tool for looking up Malaysian food information from local database"""
    name: str = "malaysian_food_lookup"
    description: str = "Lookup Malaysian food information, cultural context, and nutritional data"
    args_schema: Type[BaseModel] = MalaysianFoodLookupInput
    
    def _run(self, food_name: str, include_variations: bool = True) -> Dict[str, Any]:
        """Run the tool synchronously"""
        return asyncio.run(self._arun(food_name, include_variations))
    
    async def _arun(self, food_name: str, include_variations: bool = True) -> Dict[str, Any]:
        """Run the tool asynchronously"""
        try:
            # Search Malaysian food database
            food_item = malaysian_food_db.find_food(food_name)
            
            if not food_item:
                # Try variations if enabled
                variations = []
                if include_variations:
                    variations = malaysian_food_db.find_similar_foods(food_name)
                
                return {
                    "success": False,
                    "error": f"Malaysian food '{food_name}' not found",
                    "suggested_variations": variations,
                    "food_name": food_name
                }
            
            # Get comprehensive food information
            food_info = {
                "name": food_item.name,
                "local_name": food_item.local_name,
                "description": food_item.description,
                "cultural_significance": food_item.cultural_significance,
                "region": food_item.region,
                "traditional_pairing": food_item.traditional_pairing,
                "key_ingredients": food_item.key_ingredients,
                "health_benefits": food_item.health_benefits,
                "street_food": food_item.street_food,
                "festive_food": food_item.festive_food,
                "spice_level": food_item.spice_level.value,
                "cooking_method": food_item.cooking_method.value,
                "nutrition_per_100g": {
                    "calories": food_item.nutrition.calories_per_100g,
                    "protein": food_item.nutrition.protein_g,
                    "carbs": food_item.nutrition.carbs_g,
                    "fat": food_item.nutrition.fat_g,
                    "fiber": food_item.nutrition.fiber_g,
                    "sodium": food_item.nutrition.sodium_mg,
                    "sugar": food_item.nutrition.sugar_g,
                    "calcium": food_item.nutrition.calcium_mg,
                    "iron": food_item.nutrition.iron_mg,
                    "vitamin_c": food_item.nutrition.vitamin_c_mg
                },
                "typical_serving_size": food_item.typical_serving_size_g,
                "preparation_time": food_item.preparation_time_minutes,
                "dietary_considerations": food_item.dietary_considerations
            }
            
            # Add variations if requested
            if include_variations:
                food_info["regional_variations"] = malaysian_food_db.get_regional_variations(food_name)
                food_info["similar_dishes"] = malaysian_food_db.find_similar_foods(food_name)
            
            return {
                "success": True,
                "food_info": food_info,
                "food_name": food_name,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian food lookup failed: {str(e)}",
                "food_name": food_name
            }

class MealPlanningTool(BaseTool):
    """Tool for creating balanced meal plans with Malaysian cuisine"""
    name: str = "meal_planning"
    description: str = "Create balanced meal plans with Malaysian cuisine preferences"
    
    def _run(self, query: str) -> Dict[str, Any]:
        """Run the tool synchronously"""
        return asyncio.run(self._arun(query))
    
    async def _arun(self, query: str) -> Dict[str, Any]:
        """Run the tool asynchronously"""
        try:
            # Parse meal planning requirements from query
            requirements = self._parse_meal_planning_query(query)
            
            # Generate meal plan
            meal_plan = await self._generate_malaysian_meal_plan(requirements)
            
            return {
                "success": True,
                "query": query,
                "requirements": requirements,
                "meal_plan": meal_plan,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Meal planning failed: {str(e)}",
                "query": query
            }
    
    def _parse_meal_planning_query(self, query: str) -> Dict[str, Any]:
        """Parse meal planning requirements from natural language query"""
        requirements = {
            "duration": 7,  # days
            "meals_per_day": 3,
            "calories_per_day": 2000,
            "dietary_restrictions": [],
            "cuisine_preference": "malaysian",
            "spice_level": "medium",
            "budget": "medium"
        }
        
        query_lower = query.lower()
        
        # Extract duration
        if "week" in query_lower:
            requirements["duration"] = 7
        elif "month" in query_lower:
            requirements["duration"] = 30
        elif "3 days" in query_lower or "three days" in query_lower:
            requirements["duration"] = 3
        
        # Extract dietary restrictions
        if "vegetarian" in query_lower:
            requirements["dietary_restrictions"].append("vegetarian")
        if "vegan" in query_lower:
            requirements["dietary_restrictions"].append("vegan")
        if "halal" in query_lower:
            requirements["dietary_restrictions"].append("halal")
        
        # Extract spice level
        if "mild" in query_lower:
            requirements["spice_level"] = "mild"
        elif "spicy" in query_lower or "hot" in query_lower:
            requirements["spice_level"] = "spicy"
        
        # Extract calorie target
        import re
        calorie_match = re.search(r'(\d+)\s*calories?', query_lower)
        if calorie_match:
            requirements["calories_per_day"] = int(calorie_match.group(1))
        
        return requirements
    
    async def _generate_malaysian_meal_plan(self, requirements: Dict[str, Any]) -> Dict[str, Any]:
        """Generate Malaysian meal plan based on requirements"""
        meal_plan = {
            "duration_days": requirements["duration"],
            "daily_calories": requirements["calories_per_day"],
            "meals": []
        }
        
        # Malaysian meal templates
        breakfast_options = ["nasi lemak", "roti canai", "mee goreng", "kaya toast"]
        lunch_options = ["nasi campur", "char kway teow", "laksa", "hokkien mee"]
        dinner_options = ["rendang with rice", "curry fish", "ayam masak merah", "sayur lodeh"]
        
        # Generate daily meals
        for day in range(requirements["duration"]):
            daily_meals = []
            
            # Breakfast
            breakfast = await dual_api_service.analyze_nutrition(
                breakfast_options[day % len(breakfast_options)]
            )
            daily_meals.append({
                "meal_type": "breakfast",
                "dish": breakfast_options[day % len(breakfast_options)],
                "nutrition": breakfast.get("data", {}) if breakfast.get("success") else {}
            })
            
            # Lunch
            lunch = await dual_api_service.analyze_nutrition(
                lunch_options[day % len(lunch_options)]
            )
            daily_meals.append({
                "meal_type": "lunch",
                "dish": lunch_options[day % len(lunch_options)],
                "nutrition": lunch.get("data", {}) if lunch.get("success") else {}
            })
            
            # Dinner
            dinner = await dual_api_service.analyze_nutrition(
                dinner_options[day % len(dinner_options)]
            )
            daily_meals.append({
                "meal_type": "dinner",
                "dish": dinner_options[day % len(dinner_options)],
                "nutrition": dinner.get("data", {}) if dinner.get("success") else {}
            })
            
            meal_plan["meals"].append({
                "day": day + 1,
                "date": (datetime.now() + timedelta(days=day)).strftime("%Y-%m-%d"),
                "daily_meals": daily_meals
            })
        
        return meal_plan

# Tool registry for easy access
NUTRITION_TOOLS = {
    "nutrition_analysis": NutritionAnalysisTool(),
    "recipe_search": RecipeSearchTool(),
    "ingredient_analysis": IngredientAnalysisTool(),
    "malaysian_food_lookup": MalaysianFoodLookupTool(),
    "meal_planning": MealPlanningTool()
}

def get_nutrition_tool(tool_name: str) -> Optional[BaseTool]:
    """Get nutrition tool by name"""
    return NUTRITION_TOOLS.get(tool_name)

def get_all_nutrition_tools() -> List[BaseTool]:
    """Get all nutrition tools"""
    return list(NUTRITION_TOOLS.values())