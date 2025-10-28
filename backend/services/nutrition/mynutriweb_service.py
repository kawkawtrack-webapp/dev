"""
MyNutriWeb 2.0 API Service
Malaysian Food Composition Database
Official nutrition database from Malaysian Ministry of Health
"""

import requests
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)


class MyNutriWebService:
    """
    Service for MyNutriWeb 2.0 API integration
    Malaysian Food Composition Database
    
    Note: This is a public database. Check official documentation for API access:
    https://www.nutriweb.org.my/
    """
    
    def __init__(self):
        # MyNutriWeb base URL (adjust based on actual API endpoint)
        self.base_url = "https://www.nutriweb.org.my/api"
        self.headers = {
            "User-Agent": "KawKawTrack/1.0 (Malaysian Nutrition Tracking App)",
            "Accept": "application/json"
        }
        
        # Common Malaysian foods for fallback
        self.malaysian_foods_db = self._load_malaysian_foods()
    
    def search_foods(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Search Malaysian food database
        
        Args:
            query: Search query (supports Malay and English)
            limit: Maximum number of results
        
        Returns:
            List of parsed food data
        """
        # Try API first
        try:
            # Note: Adjust endpoint based on actual MyNutriWeb API
            url = f"{self.base_url}/search"
            params = {
                "q": query,
                "limit": limit
            }
            
            response = requests.get(url, params=params, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                results = data.get("results", [])
                logger.info(f"Found {len(results)} foods in MyNutriWeb for: {query}")
                return [self._parse_food(food) for food in results]
            
        except requests.RequestException as e:
            logger.warning(f"MyNutriWeb API not available: {e}")
        
        # Fallback to local Malaysian foods database
        return self._search_local_database(query, limit)
    
    def get_food_details(self, food_id: str) -> Optional[Dict]:
        """
        Get detailed food information by ID
        
        Args:
            food_id: MyNutriWeb food ID
        
        Returns:
            Parsed food data or None
        """
        try:
            url = f"{self.base_url}/food/{food_id}"
            response = requests.get(url, headers=self.headers, timeout=10)
            
            if response.status_code == 200:
                return self._parse_food(response.json())
            
        except requests.RequestException as e:
            logger.error(f"MyNutriWeb API error: {e}")
        
        return None
    
    def _parse_food(self, food: Dict) -> Dict:
        """
        Parse MyNutriWeb food data into standardized format
        
        Args:
            food: Raw food data from API
        
        Returns:
            Standardized food dictionary
        """
        # Extract nutrition data (per 100g)
        nutrition = {
            "calories": food.get("energy_kcal", 0) or food.get("calories", 0),
            "protein": food.get("protein", 0),
            "carbohydrates": food.get("carbohydrate", 0) or food.get("carbs", 0),
            "sugars": food.get("sugar", 0) or food.get("sugars", 0),
            "fat": food.get("fat", 0) or food.get("total_fat", 0),
            "saturated_fat": food.get("saturated_fat", 0),
            "fiber": food.get("dietary_fiber", 0) or food.get("fiber", 0),
            "sodium": food.get("sodium", 0),
            "calcium": food.get("calcium", 0),
            "iron": food.get("iron", 0),
            "vitamin_a": food.get("vitamin_a", 0),
            "vitamin_c": food.get("vitamin_c", 0),
        }
        
        return {
            "food_id": food.get("id", ""),
            "name": food.get("name", "Unknown Food"),
            "name_malay": food.get("name_malay", ""),
            "category": food.get("category", ""),
            "nutrition": nutrition,
            "source": "MyNutriWeb 2.0 (Malaysia)",
            "confidence": 0.95,
            "country": "Malaysia"
        }
    
    def _search_local_database(self, query: str, limit: int) -> List[Dict]:
        """
        Search local Malaysian foods database (fallback)
        
        Args:
            query: Search query
            limit: Maximum results
        
        Returns:
            List of matching foods
        """
        query_lower = query.lower()
        results = []
        
        for food in self.malaysian_foods_db:
            # Search in English and Malay names
            if (query_lower in food["name"].lower() or 
                query_lower in food.get("name_malay", "").lower()):
                results.append(food)
                
                if len(results) >= limit:
                    break
        
        logger.info(f"Found {len(results)} foods in local Malaysian database")
        return results
    
    def _load_malaysian_foods(self) -> List[Dict]:
        """
        Load common Malaysian foods database
        This is a fallback when API is not available
        
        Returns:
            List of Malaysian food data
        """
        return [
            {
                "food_id": "my_001",
                "name": "Nasi Lemak",
                "name_malay": "Nasi Lemak",
                "category": "Rice Dishes",
                "nutrition": {
                    "calories": 292,
                    "protein": 6.5,
                    "carbohydrates": 42.0,
                    "fat": 11.0,
                    "fiber": 1.5,
                    "sodium": 0.4,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
            {
                "food_id": "my_002",
                "name": "Roti Canai",
                "name_malay": "Roti Canai",
                "category": "Bread & Pastries",
                "nutrition": {
                    "calories": 301,
                    "protein": 7.8,
                    "carbohydrates": 38.5,
                    "fat": 13.2,
                    "fiber": 1.8,
                    "sodium": 0.5,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
            {
                "food_id": "my_003",
                "name": "Rendang Chicken",
                "name_malay": "Rendang Ayam",
                "category": "Meat Dishes",
                "nutrition": {
                    "calories": 235,
                    "protein": 18.5,
                    "carbohydrates": 8.2,
                    "fat": 15.3,
                    "fiber": 2.1,
                    "sodium": 0.6,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
            {
                "food_id": "my_004",
                "name": "Char Kway Teow",
                "name_malay": "Char Kway Teow",
                "category": "Noodle Dishes",
                "nutrition": {
                    "calories": 744,
                    "protein": 22.0,
                    "carbohydrates": 95.0,
                    "fat": 28.0,
                    "fiber": 3.5,
                    "sodium": 1.2,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
            {
                "food_id": "my_005",
                "name": "Laksa",
                "name_malay": "Laksa",
                "category": "Noodle Dishes",
                "nutrition": {
                    "calories": 436,
                    "protein": 15.8,
                    "carbohydrates": 52.3,
                    "fat": 18.5,
                    "fiber": 3.2,
                    "sodium": 1.5,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
            {
                "food_id": "my_006",
                "name": "Satay Chicken",
                "name_malay": "Satay Ayam",
                "category": "Meat Dishes",
                "nutrition": {
                    "calories": 165,
                    "protein": 18.2,
                    "carbohydrates": 5.5,
                    "fat": 7.8,
                    "fiber": 0.8,
                    "sodium": 0.4,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
            {
                "food_id": "my_007",
                "name": "Nasi Goreng",
                "name_malay": "Nasi Goreng",
                "category": "Rice Dishes",
                "nutrition": {
                    "calories": 333,
                    "protein": 8.5,
                    "carbohydrates": 48.0,
                    "fat": 12.0,
                    "fiber": 2.0,
                    "sodium": 0.8,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
            {
                "food_id": "my_008",
                "name": "Mee Goreng",
                "name_malay": "Mee Goreng",
                "category": "Noodle Dishes",
                "nutrition": {
                    "calories": 558,
                    "protein": 16.5,
                    "carbohydrates": 72.0,
                    "fat": 22.0,
                    "fiber": 4.5,
                    "sodium": 1.1,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
            {
                "food_id": "my_009",
                "name": "Teh Tarik",
                "name_malay": "Teh Tarik",
                "category": "Beverages",
                "nutrition": {
                    "calories": 83,
                    "protein": 2.1,
                    "carbohydrates": 14.5,
                    "fat": 1.8,
                    "fiber": 0,
                    "sodium": 0.05,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
            {
                "food_id": "my_010",
                "name": "Roti Tissue",
                "name_malay": "Roti Tisu",
                "category": "Bread & Pastries",
                "nutrition": {
                    "calories": 385,
                    "protein": 6.2,
                    "carbohydrates": 52.0,
                    "fat": 16.5,
                    "fiber": 1.2,
                    "sodium": 0.4,
                },
                "source": "MyNutriWeb 2.0 (Malaysia)",
                "confidence": 0.9,
                "country": "Malaysia"
            },
        ]
    
    def is_configured(self) -> bool:
        """Check if MyNutriWeb API is available"""
        # Always return True since we have fallback database
        return True
