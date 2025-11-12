"""
USDA FoodData Central API Service
Official USDA nutrition database with 1M+ food items
Free API key: https://fdc.nal.usda.gov/api-key-signup.html
"""

import requests
import os
from typing import Dict, List, Optional
import logging
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)


class USDAFoodDataService:
    """
    Service for USDA FoodData Central API
    Best for fresh foods, raw ingredients, and generic items
    """
    
    def __init__(self, api_key: str = None):
        """
        Initializes the UsdaFoodDataService.

        Args:
            api_key: Your USDA API key. Defaults to the USDA_API_KEY environment variable.
        """
        self.api_key = api_key or os.getenv("USDA_API_KEY")
        if not self.api_key:
            raise ValueError("USDA API key is required. Please set the USDA_API_KEY environment variable.")
        self.base_url = "https://api.nal.usda.gov/fdc/v1"
        
        if not self.api_key:
            logger.warning("USDA API key not configured. Get one at: https://fdc.nal.usda.gov/api-key-signup.html")
    
    def search_foods(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Search USDA food database
        
        Args:
            query: Search query
            limit: Maximum number of results
        
        Returns:
            List of parsed food data
        """
        if not self.api_key:
            logger.warning("USDA API key not configured, skipping search")
            return []
        
        try:
            url = f"{self.base_url}/foods/search"
            params = {
                "api_key": self.api_key,
                "query": query,
                "pageSize": limit,
                "dataType": ["Foundation", "SR Legacy"],  # Most reliable data types
                "sortBy": "dataType.keyword",
                "sortOrder": "asc"
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            foods = data.get("foods", [])
            
            logger.info(f"Found {len(foods)} foods in USDA database for: {query}")
            
            return [self._parse_food(food) for food in foods]
            
        except requests.RequestException as e:
            logger.error(f"USDA API error: {e}")
            return []
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return []
    
    def get_food_details(self, fdc_id: int) -> Optional[Dict]:
        """
        Get detailed food information by FDC ID
        
        Args:
            fdc_id: FoodData Central ID
        
        Returns:
            Parsed food data or None
        """
        if not self.api_key:
            return None
        
        try:
            url = f"{self.base_url}/food/{fdc_id}"
            params = {"api_key": self.api_key}
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            return self._parse_food(response.json())
            
        except requests.RequestException as e:
            logger.error(f"USDA API error: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return None
    
    def _parse_food(self, food: Dict) -> Dict:
        """
        Parse USDA food data into standardized format
        
        Args:
            food: Raw food data from API
        
        Returns:
            Standardized food dictionary
        """
        nutrients = {}
        
        # Parse nutrients from foodNutrients array
        for nutrient in food.get("foodNutrients", []):
            name = nutrient.get("nutrientName", "").lower()
            value = nutrient.get("value", 0)
            
            # Map USDA nutrient names to our standardized format
            if "energy" in name and "kcal" in name:
                nutrients["calories"] = value
            elif "protein" in name and "total" not in name:
                nutrients["protein"] = value
            elif "carbohydrate, by difference" in name:
                nutrients["carbohydrates"] = value
            elif "sugars, total" in name:
                nutrients["sugars"] = value
            elif "total lipid" in name or ("fatty acids" in name and "total" in name):
                nutrients["fat"] = value
            elif "fiber" in name and "total dietary" in name:
                nutrients["fiber"] = value
            elif "sodium" in name and "na" in name.lower():
                # Convert mg to g
                nutrients["sodium"] = value / 1000
        
        # Determine food category
        category = ""
        if food.get("foodCategory"):
            category = food["foodCategory"].get("description", "")
        
        return {
            "fdc_id": food.get("fdcId"),
            "name": food.get("description", "Unknown Food"),
            "category": category,
            "data_type": food.get("dataType", ""),
            "nutrition": nutrients,
            "source": "USDA FoodData Central",
            "scientific_name": food.get("scientificName", ""),
            "confidence": 0.95  # USDA data is highly reliable
        }
    
    def is_configured(self) -> bool:
        """Check if USDA API is properly configured"""
        return bool(self.api_key)
