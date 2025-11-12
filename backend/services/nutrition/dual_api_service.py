"""
Dual API Service for Nutrition Analysis
Integrates Edamam and Spoonacular APIs with fallback mechanisms
Optimized for Malaysian cuisine analysis
"""

import os
import asyncio
import aiohttp
import json
from typing import Dict, List, Optional, Union, Any
from dataclasses import dataclass
from datetime import datetime, timedelta
import hashlib
from functools import wraps
import logging

logger = logging.getLogger(__name__)

@dataclass
class APIConfig:
    """Configuration for nutrition APIs"""
    name: str
    base_url: str
    app_id: Optional[str] = None
    app_key: Optional[str] = None
    rate_limit: int = 1000  # requests per day for free tier
    timeout: int = 10

class RateLimiter:
    """Simple rate limiter for API calls"""
    def __init__(self, max_requests: int, time_window: int = 86400):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = []
    
    def is_allowed(self) -> bool:
        now = datetime.now()
        # Remove old requests outside time window
        self.requests = [req_time for req_time in self.requests 
                       if now - req_time < timedelta(seconds=self.time_window)]
        
        if len(self.requests) < self.max_requests:
            self.requests.append(now)
            return True
        return False
    
    def time_until_reset(self) -> int:
        """Seconds until rate limit resets"""
        if not self.requests:
            return 0
        oldest_request = min(self.requests)
        reset_time = oldest_request + timedelta(seconds=self.time_window)
        return max(0, (reset_time - datetime.now()).total_seconds())

class CacheManager:
    """Simple in-memory cache for common Malaysian dishes"""
    def __init__(self, ttl: int = 3600):  # 1 hour TTL
        self.cache = {}
        self.ttl = ttl
    
    def _generate_key(self, query: str, api_name: str) -> str:
        """Generate cache key"""
        return hashlib.md5(f"{query}:{api_name}".encode()).hexdigest()
    
    def get(self, query: str, api_name: str) -> Optional[Dict]:
        """Get cached result"""
        key = self._generate_key(query, api_name)
        if key in self.cache:
            data, timestamp = self.cache[key]
            if datetime.now() - timestamp < timedelta(seconds=self.ttl):
                return data
            else:
                del self.cache[key]
        return None
    
    def set(self, query: str, api_name: str, data: Dict):
        """Set cache result"""
        key = self._generate_key(query, api_name)
        self.cache[key] = (data, datetime.now())
    
    def clear_expired(self):
        """Clear expired entries"""
        now = datetime.now()
        expired_keys = [key for key, (_, timestamp) in self.cache.items()
                      if now - timestamp > timedelta(seconds=self.ttl)]
        for key in expired_keys:
            del self.cache[key]

class DualAPIService:
    """Dual API service integrating Edamam and Spoonacular"""
    
    def __init__(self):
        # Initialize API configurations
        self.edamam_config = APIConfig(
            name="edamam",
            base_url="https://api.edamam.com",
            app_id=os.getenv("EDAMAM_APP_ID"),
            app_key=os.getenv("EDAMAM_APP_KEY"),
            rate_limit=10000  # Edamam free tier
        )
        
        self.spoonacular_config = APIConfig(
            name="spoonacular",
            base_url="https://api.spoonacular.com",
            app_key=os.getenv("SPOONACULAR_API_KEY"),
            rate_limit=150  # Spoonacular free tier
        )
        
        # Initialize rate limiters
        self.edamam_limiter = RateLimiter(self.edamam_config.rate_limit)
        self.spoonacular_limiter = RateLimiter(self.spoonacular_config.rate_limit)
        
        # Initialize cache
        self.cache = CacheManager()
        
        # Malaysian dishes cache for instant lookup
        self.malaysian_dishes_cache = self._load_malaysian_dishes_cache()
    
    def _load_malaysian_dishes_cache(self) -> Dict[str, Dict]:
        """Pre-load common Malaysian dishes data"""
        return {
            "nasi lemak": {
                "ingredients": ["rice", "coconut milk", "anchovies", "peanuts", "egg", "sambal"],
                "nutrition_per_100g": {
                    "calories": 163, "protein": 4.5, "carbs": 23, "fat": 6.5,
                    "fiber": 1.2, "sugar": 2.1, "sodium": 320
                },
                "cultural_context": "national_dish",
                "meal_type": "breakfast"
            },
            "char kway teow": {
                "ingredients": ["flat_rice_noodles", "shrimp", "chinese_sausage", "bean_sprouts", "eggs", "soy_sauce"],
                "nutrition_per_100g": {
                    "calories": 185, "protein": 8.2, "carbs": 28, "fat": 5.8,
                    "fiber": 1.8, "sugar": 3.2, "sodium": 680
                },
                "cultural_context": "street_food",
                "meal_type": "lunch_dinner"
            },
            "laksa": {
                "ingredients": ["rice_noodles", "coconut_milk", "fish", "shrimp", "chili", "lemongrass"],
                "nutrition_per_100g": {
                    "calories": 142, "protein": 7.8, "carbs": 18, "fat": 5.2,
                    "fiber": 1.5, "sugar": 2.8, "sodium": 590
                },
                "cultural_context": "regional_specialty",
                "meal_type": "lunch_dinner"
            },
            "rendang": {
                "ingredients": ["beef", "coconut_milk", "chili", "lemongrass", "galangal", "spices"],
                "nutrition_per_100g": {
                    "calories": 198, "protein": 16.5, "carbs": 6.2, "fat": 12.8,
                    "fiber": 2.1, "sugar": 1.8, "sodium": 420
                },
                "cultural_context": "festive_food",
                "meal_type": "lunch_dinner"
            },
            "satay": {
                "ingredients": ["chicken_beef", "peanut_sauce", "turmeric", "lemongrass"],
                "nutrition_per_100g": {
                    "calories": 215, "protein": 18.5, "carbs": 8.5, "fat": 12.2,
                    "fiber": 1.8, "sugar": 4.2, "sodium": 380
                },
                "cultural_context": "street_food",
                "meal_type": "snack_dinner"
            }
        }
    
    async def analyze_nutrition(self, query: str, prefer_api: Optional[str] = None) -> Dict[str, Any]:
        """
        Analyze nutrition using dual API approach with fallback
        
        Args:
            query: Food query string
            prefer_api: Preferred API ('edamam' or 'spoonacular')
            
        Returns:
            Dictionary with nutrition analysis and metadata
        """
        # Normalize query for Malaysian dishes
        normalized_query = self._normalize_malaysian_query(query)
        
        # Check Malaysian dishes cache first
        if normalized_query.lower() in self.malaysian_dishes_cache:
            logger.info(f"Found Malaysian dish in cache: {normalized_query}")
            cached_data = self.malaysian_dishes_cache[normalized_query.lower()]
            return {
                "success": True,
                "source": "malaysian_cache",
                "data": cached_data,
                "query": normalized_query,
                "timestamp": datetime.now().isoformat()
            }
        
        # Check general cache
        cache_result = self._check_cache(normalized_query, prefer_api)
        if cache_result:
            logger.info(f"Found in cache: {normalized_query} from {cache_result['source']}")
            return cache_result
        
        # Determine API priority
        api_priority = self._get_api_priority(prefer_api)
        
        # Try APIs in priority order
        for api_name in api_priority:
            try:
                result = await self._call_api(api_name, normalized_query)
                if result and result.get("success"):
                    # Cache successful result
                    self.cache.set(normalized_query, api_name, result)
                    return result
            except Exception as e:
                logger.warning(f"API {api_name} failed: {str(e)}")
                continue
        
        # All APIs failed
        return {
            "success": False,
            "error": "All nutrition APIs failed or rate limited",
            "query": normalized_query,
            "suggestions": ["Try a more specific food name", "Check spelling", "Use English ingredient names"]
        }
    
    def _normalize_malaysian_query(self, query: str) -> str:
        """Normalize Malaysian food names and ingredients"""
        # Malaysian ingredient name mapping
        ingredient_mapping = {
            "sambal": "chili_sauce",
            "belacan": "shrimp_paste",
            "tempeh": "fermented_soybean_cake",
            "kangkung": "water_spinach",
            "petai": "parkia_speciosa",
            "sawi": "chinese_cabbage",
            "kailan": "chinese_broccoli",
            "ulam": "malaysian_salad_herbs",
            "kerabu": "malaysian_salad",
            "gulai": "malay_curry",
            "kari": "curry",
            "rendang": "dry_curry",
            "lemak": "coconut_rich",
            "pedas": "spicy",
            "masak merah": "red_cooked",
            "masak hitam": "black_cooked"
        }
        
        # Malaysian dish name variations
        dish_variations = {
            "nasi lemak": ["nasi lemak", "coconut_rice", "lemak_rice"],
            "char kway teow": ["char kway teow", "char koay teow", "fried_flat_noodles"],
            "laksa": ["laksa", "assam laksa", "curry laksa", "sarawak laksa"],
            "rendang": ["rendang", "beef rendang", "chicken rendang"],
            "satay": ["satay", "sate", "malay_satay"],
            "roti canai": ["roti canai", "roti prata", "indian_flatbread"],
            "mee goreng": ["mee goreng", "fried_noodles", "indomie_mie_goreng"],
            "nasi goreng": ["nasi goreng", "fried_rice"],
            "cendol": ["cendol", "chendol", "malaysian_dessert"]
        }
        
        normalized = query.lower().strip()
        
        # Check dish variations
        for standard_name, variations in dish_variations.items():
            if normalized in variations:
                normalized = standard_name
                break
        
        # Replace ingredient names
        for malay_name, english_name in ingredient_mapping.items():
            normalized = normalized.replace(malay_name, english_name)
        
        return normalized
    
    def _check_cache(self, query: str, prefer_api: Optional[str]) -> Optional[Dict]:
        """Check cache for existing results"""
        apis_to_check = [prefer_api] if prefer_api else ["edamam", "spoonacular"]
        
        for api_name in apis_to_check:
            cached_result = self.cache.get(query, api_name)
            if cached_result:
                return {
                    "success": True,
                    "source": f"{api_name}_cache",
                    "data": cached_result,
                    "query": query,
                    "timestamp": datetime.now().isoformat()
                }
        
        return None
    
    def _get_api_priority(self, prefer_api: Optional[str]) -> List[str]:
        """Determine API call priority based on preferences and rate limits"""
        if prefer_api and prefer_api in ["edamam", "spoonacular"]:
            if prefer_api == "edamam" and self.edamam_limiter.is_allowed():
                return ["edamam", "spoonacular"]
            elif prefer_api == "spoonacular" and self.spoonacular_limiter.is_allowed():
                return ["spoonacular", "edamam"]
        
        # Default priority based on rate limits
        if self.edamam_limiter.is_allowed():
            return ["edamam", "spoonacular"]
        elif self.spoonacular_limiter.is_allowed():
            return ["spoonacular", "edamam"]
        else:
            # Both rate limited, return empty list
            return []
    
    async def _call_api(self, api_name: str, query: str) -> Optional[Dict]:
        """Call specific API for nutrition analysis"""
        if api_name == "edamam":
            return await self._call_edamam_api(query)
        elif api_name == "spoonacular":
            return await self._call_spoonacular_api(query)
        return None
    
    async def _call_edamam_api(self, query: str) -> Dict:
        """Call Edamam Food Database API"""
        if not self.edamam_limiter.is_allowed():
            return {
                "success": False,
                "error": f"Edamam rate limit exceeded. Reset in {self.edamam_limiter.time_until_reset()} seconds"
            }
        
        url = f"{self.edamam_config.base_url}/api/food-database/v2/parser"
        params = {
            "app_id": self.edamam_config.app_id,
            "app_key": self.edamam_config.app_key,
            "ingr": query,
            "nutrition-type": "logging"
        }
        
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.edamam_config.timeout)) as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        return self._parse_edamam_response(data, query)
                    else:
                        return {
                            "success": False,
                            "error": f"Edamam API error: {response.status}",
                            "details": await response.text()
                        }
        except Exception as e:
            return {
                "success": False,
                "error": f"Edamam request failed: {str(e)}"
            }
    
    async def _call_spoonacular_api(self, query: str) -> Dict:
        """Call Spoonacular Food API"""
        if not self.spoonacular_limiter.is_allowed():
            return {
                "success": False,
                "error": f"Spoonacular rate limit exceeded. Reset in {self.spoonacular_limiter.time_until_reset()} seconds"
            }
        
        url = f"{self.spoonacular_config.base_url}/food/ingredients/search"
        params = {
            "apiKey": self.spoonacular_config.app_key,
            "query": query,
            "number": 1,
            "metaInformation": True
        }
        
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.spoonacular_config.timeout)) as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        return self._parse_spoonacular_response(data, query)
                    else:
                        return {
                            "success": False,
                            "error": f"Spoonacular API error: {response.status}",
                            "details": await response.text()
                        }
        except Exception as e:
            return {
                "success": False,
                "error": f"Spoonacular request failed: {str(e)}"
            }
    
    def _parse_edamam_response(self, data: Dict, query: str) -> Dict:
        """Parse Edamam API response"""
        try:
            if "ingredients" not in data or not data["ingredients"]:
                return {
                    "success": False,
                    "error": f"No food found for query: {query}"
                }
            
            ingredient = data["ingredients"][0]
            nutrition = ingredient.get("parsed", [{}])[0].get("nutrients", {})
            
            return {
                "success": True,
                "source": "edamam",
                "data": {
                    "food_name": ingredient.get("text", query),
                    "ingredients": [ingredient.get("text", query)],
                    "nutrition_per_100g": {
                        "calories": nutrition.get("ENERC_KCAL", {}).get("quantity", 0),
                        "protein": nutrition.get("PROCNT", {}).get("quantity", 0),
                        "carbs": nutrition.get("CHOCDF", {}).get("quantity", 0),
                        "fat": nutrition.get("FAT", {}).get("quantity", 0),
                        "fiber": nutrition.get("FIBTG", {}).get("quantity", 0),
                        "sugar": nutrition.get("SUGAR", {}).get("quantity", 0),
                        "sodium": nutrition.get("NA", {}).get("quantity", 0),
                        "potassium": nutrition.get("K", {}).get("quantity", 0),
                        "calcium": nutrition.get("CA", {}).get("quantity", 0),
                        "iron": nutrition.get("FE", {}).get("quantity", 0)
                    },
                    "food_category": ingredient.get("foodCategory", "unknown"),
                    "food_id": ingredient.get("foodId"),
                    "confidence": ingredient.get("measure", 1.0)
                },
                "query": query,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to parse Edamam response: {str(e)}"
            }
    
    def _parse_spoonacular_response(self, data: Dict, query: str) -> Dict:
        """Parse Spoonacular API response"""
        try:
            if not data.get("results"):
                return {
                    "success": False,
                    "error": f"No food found for query: {query}"
                }
            
            ingredient = data["results"][0]
            nutrition = ingredient.get("nutrition", {})
            nutrients = nutrition.get("nutrients", [])
            
            # Helper function to get nutrient value
            def get_nutrient(name: str) -> float:
                for nutrient in nutrients:
                    if nutrient.get("name") == name:
                        return nutrient.get("amount", 0.0)
                return 0.0
            
            return {
                "success": True,
                "source": "spoonacular",
                "data": {
                    "food_name": ingredient.get("name", query),
                    "ingredients": [ingredient.get("name", query)],
                    "nutrition_per_100g": {
                        "calories": nutrition.get("calories", 0),
                        "protein": get_nutrient("Protein"),
                        "carbs": get_nutrient("Carbohydrates"),
                        "fat": get_nutrient("Fat"),
                        "fiber": get_nutrient("Fiber"),
                        "sugar": get_nutrient("Sugar"),
                        "sodium": get_nutrient("Sodium"),
                        "potassium": get_nutrient("Potassium"),
                        "calcium": get_nutrient("Calcium"),
                        "iron": get_nutrient("Iron")
                    },
                    "food_category": ingredient.get("categoryPath", ["unknown"])[0],
                    "food_id": ingredient.get("id"),
                    "confidence": 1.0
                },
                "query": query,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to parse Spoonacular response: {str(e)}"
            }
    
    async def search_recipes(self, query: str, cuisine: str = "malaysian", dietary_restrictions: List[str] = None) -> Dict:
        """
        Search recipes with Malaysian cuisine filters
        
        Args:
            query: Recipe search query
            cuisine: Cuisine type (default: malaysian)
            dietary_restrictions: List of dietary restrictions (halal, vegetarian, etc.)
            
        Returns:
            Dictionary with recipe search results
        """
        # Normalize Malaysian cuisine terms
        cuisine_mapping = {
            "malaysian": ["malaysian", "asian", "southeast asian"],
            "chinese": ["chinese", "asian"],
            "indian": ["indian", "south asian"],
            "malay": ["malay", "malaysian", "asian"]
        }
        
        cuisines = cuisine_mapping.get(cuisine.lower(), ["malaysian"])
        
        # Try Spoonacular recipe search first
        if self.spoonacular_limiter.is_allowed():
            return await self._search_spoonacular_recipes(query, cuisines, dietary_restrictions)
        
        # Fallback to Edamam recipe search
        elif self.edamam_limiter.is_allowed():
            return await self._search_edamam_recipes(query, cuisines, dietary_restrictions)
        
        else:
            return {
                "success": False,
                "error": "All recipe APIs rate limited",
                "reset_times": {
                    "spoonacular": self.spoonacular_limiter.time_until_reset(),
                    "edamam": self.edamam_limiter.time_until_reset()
                }
            }
    
    async def _search_spoonacular_recipes(self, query: str, cuisines: List[str], dietary_restrictions: List[str]) -> Dict:
        """Search recipes using Spoonacular API"""
        url = f"{self.spoonacular_config.base_url}/recipes/complexSearch"
        params = {
            "apiKey": self.spoonacular_config.app_key,
            "query": query,
            "cuisine": ",".join(cuisines),
            "number": 10,
            "addRecipeInformation": True,
            "addRecipeInstructions": True,
            "addRecipeNutrition": True
        }
        
        # Add dietary restrictions
        if dietary_restrictions:
            if "halal" in dietary_restrictions:
                params["diet"] = "halal"
            if "vegetarian" in dietary_restrictions:
                params["diet"] = "vegetarian"
            if "vegan" in dietary_restrictions:
                params["diet"] = "vegan"
        
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.spoonacular_config.timeout)) as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        return self._parse_spoonacular_recipes(data, query)
                    else:
                        return {
                            "success": False,
                            "error": f"Spoonacular recipe search error: {response.status}",
                            "details": await response.text()
                        }
        except Exception as e:
            return {
                "success": False,
                "error": f"Spoonacular recipe search failed: {str(e)}"
            }
    
    async def _search_edamam_recipes(self, query: str, cuisines: List[str], dietary_restrictions: List[str]) -> Dict:
        """Search recipes using Edamam API"""
        url = f"{self.edamam_config.base_url}/api/recipes/v2"
        params = {
            "app_id": self.edamam_config.app_id,
            "app_key": self.edamam_config.app_key,
            "type": "public",
            "q": query,
            "cuisineType": ",".join(cuisines),
            "random": True,
            "limit": 10
        }
        
        # Add dietary restrictions
        if dietary_restrictions:
            if "vegetarian" in dietary_restrictions:
                params["health"] = "vegetarian"
            if "vegan" in dietary_restrictions:
                params["health"] = "vegan"
        
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.edamam_config.timeout)) as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        return self._parse_edamam_recipes(data, query)
                    else:
                        return {
                            "success": False,
                            "error": f"Edamam recipe search error: {response.status}",
                            "details": await response.text()
                        }
        except Exception as e:
            return {
                "success": False,
                "error": f"Edamam recipe search failed: {str(e)}"
            }
    
    def _parse_spoonacular_recipes(self, data: Dict, query: str) -> Dict:
        """Parse Spoonacular recipe search response"""
        try:
            recipes = []
            for recipe in data.get("results", []):
                recipes.append({
                    "id": recipe.get("id"),
                    "title": recipe.get("title"),
                    "image": recipe.get("image"),
                    "ready_in_minutes": recipe.get("readyInMinutes"),
                    "servings": recipe.get("servings"),
                    "source": "spoonacular",
                    "ingredients": [ing.get("name") for ing in recipe.get("extendedIngredients", [])],
                    "instructions": [step.get("step") for step in recipe.get("analyzedInstructions", [{}]).get("steps", [])],
                    "nutrition": recipe.get("nutrition", {}),
                    "cuisines": recipe.get("cuisines", []),
                    "dish_types": recipe.get("dishTypes", [])
                })
            
            return {
                "success": True,
                "source": "spoonacular",
                "query": query,
                "recipes": recipes,
                "total_results": len(recipes),
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to parse Spoonacular recipes: {str(e)}"
            }
    
    def _parse_edamam_recipes(self, data: Dict, query: str) -> Dict:
        """Parse Edamam recipe search response"""
        try:
            recipes = []
            for hit in data.get("hits", []):
                recipe = hit.get("recipe", {})
                recipes.append({
                    "id": recipe.get("uri", "").split("_")[-1],
                    "title": recipe.get("label"),
                    "image": recipe.get("image"),
                    "ready_in_minutes": recipe.get("totalTime"),
                    "servings": recipe.get("yield"),
                    "source": "edamam",
                    "ingredients": [ing.get("food") for ing in recipe.get("ingredients", [])],
                    "instructions": recipe.get("instructionLines", []),
                    "nutrition": recipe.get("totalNutrients", {}),
                    "cuisines": recipe.get("cuisineType", []),
                    "dish_types": recipe.get("dishType", [])
                })
            
            return {
                "success": True,
                "source": "edamam",
                "query": query,
                "recipes": recipes,
                "total_results": len(recipes),
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Failed to parse Edamam recipes: {str(e)}"
            }
    
    def get_api_status(self) -> Dict:
        """Get current API status and rate limit information"""
        return {
            "edamam": {
                "available": bool(self.edamam_config.app_id and self.edamam_config.app_key),
                "rate_limit_remaining": max(0, self.edamam_config.rate_limit - len(self.edamam_limiter.requests)),
                "time_until_reset": self.edamam_limiter.time_until_reset(),
                "status": "available" if self.edamam_limiter.is_allowed() else "rate_limited"
            },
            "spoonacular": {
                "available": bool(self.spoonacular_config.app_key),
                "rate_limit_remaining": max(0, self.spoonacular_config.rate_limit - len(self.spoonacular_limiter.requests)),
                "time_until_reset": self.spoonacular_limiter.time_until_reset(),
                "status": "available" if self.spoonacular_limiter.is_allowed() else "rate_limited"
            },
            "cache": {
                "malaysian_dishes_cached": len(self.malaysian_dishes_cache),
                "general_cache_size": len(self.cache.cache),
                "cache_ttl": self.cache.ttl
            }
        }

# Create singleton instance
dual_api_service = DualAPIService()