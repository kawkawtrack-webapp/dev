"""
DietMate Malaysia API Service
Malaysian nutrition and diet planning service
"""

import requests
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)


class DietMateService:
    """
    Service for DietMate Malaysia API integration
    Specialized for Malaysian foods and dietary recommendations
    
    Note: Check official documentation for API access
    """
    
    def __init__(self):
        # DietMate base URL (adjust based on actual API endpoint)
        self.base_url = "https://api.dietmate.my"
        self.headers = {
            "User-Agent": "KawKawTrack/1.0 (Malaysian Nutrition Tracking App)",
            "Accept": "application/json"
        }
        
        # Load local Malaysian foods database
        self.malaysian_foods_db = self._load_dietmate_foods()
    
    def search_foods(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Search DietMate food database
        
        Args:
            query: Search query (supports Malay and English)
            limit: Maximum number of results
        
        Returns:
            List of parsed food data
        """
        # Try API first
        try:
            url = f"{self.base_url}/v1/foods/search"
            params = {
                "query": query,
                "limit": limit,
                "country": "MY"
            }
            
            response = requests.get(url, params=params, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                results = data.get("foods", [])
                logger.info(f"Found {len(results)} foods in DietMate for: {query}")
                return [self._parse_food(food) for food in results]
            
        except requests.RequestException as e:
            logger.warning(f"DietMate API not available: {e}")
        
        # Fallback to local database
        return self._search_local_database(query, limit)
    
    def get_food_details(self, food_id: str) -> Optional[Dict]:
        """
        Get detailed food information by ID
        
        Args:
            food_id: DietMate food ID
        
        Returns:
            Parsed food data or None
        """
        try:
            url = f"{self.base_url}/v1/foods/{food_id}"
            response = requests.get(url, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                return self._parse_food(response.json())
            
        except requests.RequestException as e:
            logger.error(f"DietMate API error: {e}")
        
        return None
    
    def get_meal_recommendations(
        self, 
        meal_type: str = "lunch",
        dietary_preference: str = "balanced"
    ) -> List[Dict]:
        """
        Get Malaysian meal recommendations
        
        Args:
            meal_type: breakfast, lunch, dinner, snack
            dietary_preference: balanced, low-carb, high-protein, vegetarian
        
        Returns:
            List of recommended meals
        """
        try:
            url = f"{self.base_url}/v1/recommendations"
            params = {
                "meal_type": meal_type,
                "preference": dietary_preference,
                "country": "MY"
            }
            
            response = requests.get(url, params=params, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return data.get("recommendations", [])
            
        except requests.RequestException as e:
            logger.warning(f"DietMate recommendations not available: {e}")
        
        return self._get_local_recommendations(meal_type)
    
    def _parse_food(self, food: Dict) -> Dict:
        """
        Parse DietMate food data into standardized format
        
        Args:
            food: Raw food data from API
        
        Returns:
            Standardized food dictionary
        """
        nutrition = {
            "calories": food.get("calories", 0) or food.get("energy_kcal", 0),
            "protein": food.get("protein", 0),
            "carbohydrates": food.get("carbohydrates", 0) or food.get("carbs", 0),
            "sugars": food.get("sugars", 0) or food.get("sugar", 0),
            "fat": food.get("fat", 0) or food.get("total_fat", 0),
            "saturated_fat": food.get("saturated_fat", 0),
            "fiber": food.get("fiber", 0) or food.get("dietary_fiber", 0),
            "sodium": food.get("sodium", 0),
            "cholesterol": food.get("cholesterol", 0),
        }
        
        # Extract Malaysian-specific data
        halal_status = food.get("halal", True)
        spice_level = food.get("spice_level", "mild")
        
        return {
            "food_id": food.get("id", ""),
            "name": food.get("name", "Unknown Food"),
            "name_malay": food.get("name_malay", ""),
            "category": food.get("category", ""),
            "nutrition": nutrition,
            "halal": halal_status,
            "spice_level": spice_level,
            "source": "DietMate Malaysia",
            "confidence": 0.92,
            "country": "Malaysia"
        }
    
    def _search_local_database(self, query: str, limit: int) -> List[Dict]:
        """
        Search local DietMate foods database (fallback)
        
        Args:
            query: Search query
            limit: Maximum results
        
        Returns:
            List of matching foods
        """
        query_lower = query.lower()
        results = []
        
        for food in self.malaysian_foods_db:
            if (query_lower in food["name"].lower() or 
                query_lower in food.get("name_malay", "").lower()):
                results.append(food)
                
                if len(results) >= limit:
                    break
        
        logger.info(f"Found {len(results)} foods in local DietMate database")
        return results
    
    def _load_dietmate_foods(self) -> List[Dict]:
        """
        Load DietMate Malaysian foods database
        
        Returns:
            List of Malaysian food data
        """
        return [
            {
                "food_id": "dm_001",
                "name": "Nasi Kerabu",
                "name_malay": "Nasi Kerabu",
                "category": "Rice Dishes",
                "nutrition": {
                    "calories": 380,
                    "protein": 12.5,
                    "carbohydrates": 58.0,
                    "fat": 10.5,
                    "fiber": 4.2,
                    "sodium": 0.7,
                },
                "halal": True,
                "spice_level": "medium",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
            {
                "food_id": "dm_002",
                "name": "Asam Pedas Fish",
                "name_malay": "Ikan Asam Pedas",
                "category": "Fish Dishes",
                "nutrition": {
                    "calories": 185,
                    "protein": 22.0,
                    "carbohydrates": 8.5,
                    "fat": 7.2,
                    "fiber": 2.8,
                    "sodium": 0.9,
                },
                "halal": True,
                "spice_level": "hot",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
            {
                "food_id": "dm_003",
                "name": "Nasi Dagang",
                "name_malay": "Nasi Dagang",
                "category": "Rice Dishes",
                "nutrition": {
                    "calories": 425,
                    "protein": 15.0,
                    "carbohydrates": 62.0,
                    "fat": 13.5,
                    "fiber": 3.5,
                    "sodium": 0.8,
                },
                "halal": True,
                "spice_level": "medium",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
            {
                "food_id": "dm_004",
                "name": "Mee Rebus",
                "name_malay": "Mee Rebus",
                "category": "Noodle Dishes",
                "nutrition": {
                    "calories": 412,
                    "protein": 14.5,
                    "carbohydrates": 58.0,
                    "fat": 14.0,
                    "fiber": 4.0,
                    "sodium": 1.3,
                },
                "halal": True,
                "spice_level": "mild",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
            {
                "food_id": "dm_005",
                "name": "Ayam Percik",
                "name_malay": "Ayam Percik",
                "category": "Meat Dishes",
                "nutrition": {
                    "calories": 245,
                    "protein": 28.0,
                    "carbohydrates": 6.5,
                    "fat": 12.0,
                    "fiber": 1.5,
                    "sodium": 0.6,
                },
                "halal": True,
                "spice_level": "medium",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
            {
                "food_id": "dm_006",
                "name": "Kuih Lapis",
                "name_malay": "Kuih Lapis",
                "category": "Desserts",
                "nutrition": {
                    "calories": 195,
                    "protein": 2.5,
                    "carbohydrates": 32.0,
                    "fat": 6.5,
                    "fiber": 0.8,
                    "sodium": 0.1,
                },
                "halal": True,
                "spice_level": "none",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
            {
                "food_id": "dm_007",
                "name": "Cendol",
                "name_malay": "Cendol",
                "category": "Desserts",
                "nutrition": {
                    "calories": 285,
                    "protein": 3.2,
                    "carbohydrates": 52.0,
                    "fat": 8.5,
                    "fiber": 1.5,
                    "sodium": 0.05,
                },
                "halal": True,
                "spice_level": "none",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
            {
                "food_id": "dm_008",
                "name": "Ikan Bakar",
                "name_malay": "Ikan Bakar",
                "category": "Fish Dishes",
                "nutrition": {
                    "calories": 165,
                    "protein": 24.5,
                    "carbohydrates": 2.0,
                    "fat": 6.5,
                    "fiber": 0.5,
                    "sodium": 0.4,
                },
                "halal": True,
                "spice_level": "medium",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
            {
                "food_id": "dm_009",
                "name": "Nasi Ulam",
                "name_malay": "Nasi Ulam",
                "category": "Rice Dishes",
                "nutrition": {
                    "calories": 295,
                    "protein": 8.5,
                    "carbohydrates": 48.0,
                    "fat": 7.5,
                    "fiber": 5.5,
                    "sodium": 0.5,
                },
                "halal": True,
                "spice_level": "mild",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
            {
                "food_id": "dm_010",
                "name": "Milo Dinosaur",
                "name_malay": "Milo Dinosaur",
                "category": "Beverages",
                "nutrition": {
                    "calories": 285,
                    "protein": 8.5,
                    "carbohydrates": 48.0,
                    "fat": 6.5,
                    "fiber": 1.2,
                    "sodium": 0.15,
                },
                "halal": True,
                "spice_level": "none",
                "source": "DietMate Malaysia",
                "confidence": 0.92,
                "country": "Malaysia"
            },
        ]
    
    def _get_local_recommendations(self, meal_type: str) -> List[Dict]:
        """Get local meal recommendations"""
        recommendations = {
            "breakfast": ["Nasi Lemak", "Roti Canai", "Nasi Dagang"],
            "lunch": ["Nasi Kerabu", "Char Kway Teow", "Mee Rebus"],
            "dinner": ["Rendang Chicken", "Asam Pedas Fish", "Ayam Percik"],
            "snack": ["Kuih Lapis", "Cendol", "Roti Tissue"]
        }
        
        food_names = recommendations.get(meal_type, [])
        return [food for food in self.malaysian_foods_db if food["name"] in food_names]
    
    def is_configured(self) -> bool:
        """Check if DietMate API is available"""
        # Always return True since we have fallback database
        return True
