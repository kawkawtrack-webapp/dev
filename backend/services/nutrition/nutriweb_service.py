import aiohttp
import asyncio
import logging
from typing import Dict, List, Optional, Any
import os
from datetime import datetime

logger = logging.getLogger(__name__)

class NutriWebService:
    """
    API Ninjas Nutrition API service for comprehensive nutrition data.
    Provides access to nutrition information using natural language processing.
    """
    
    def __init__(self):
        self.api_key = os.getenv('NUTRIWEB_API_KEY')  # Using the same env var for API Ninjas
        self.base_url = 'https://api.api-ninjas.com/v1'
        self.session = None
        
    async def _get_session(self):
        """Get or create aiohttp session"""
        if self.session is None:
            self.session = aiohttp.ClientSession()
        return self.session
    
    async def close(self):
        """Close the aiohttp session"""
        if self.session:
            await self.session.close()
            self.session = None
    
    def is_configured(self) -> bool:
        """Check if the service is properly configured"""
        return bool(self.api_key)
    
    async def search_foods(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Search for foods using API Ninjas Nutrition API
        
        Args:
            query: Search term for food items (natural language)
            limit: Maximum number of results to return
            
        Returns:
            List of food items with nutrition information
        """
        if not self.is_configured():
            logger.warning("API Ninjas Nutrition API not configured")
            return []
        
        try:
            session = await self._get_session()
            
            headers = {
                'X-Api-Key': self.api_key,
                'Content-Type': 'application/json'
            }
            
            params = {
                'query': query
            }
            
            url = f"{self.base_url}/nutrition"
            
            async with session.get(url, headers=headers, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    return self._parse_search_results(data, limit)
                else:
                    logger.error(f"API Ninjas Nutrition API search failed: {response.status}")
                    return []
                    
        except Exception as e:
            logger.error(f"Error searching API Ninjas Nutrition: {str(e)}")
            return []
    
    async def get_food_details(self, food_name: str, quantity: str = "100g") -> Optional[Dict[str, Any]]:
        """
        Get detailed nutrition information for a specific food item with quantity
        
        Args:
            food_name: Name of the food item
            quantity: Quantity specification (e.g., "100g", "1 cup", "2 lbs")
            
        Returns:
            Detailed nutrition information or None if not found
        """
        if not self.is_configured():
            logger.warning("API Ninjas Nutrition API not configured")
            return None
        
        try:
            session = await self._get_session()
            
            headers = {
                'X-Api-Key': self.api_key,
                'Content-Type': 'application/json'
            }
            
            # Combine quantity and food name in the query parameter
            query = f"{quantity} {food_name}" if quantity != "100g" else food_name
            
            params = {
                'query': query
            }
            
            url = f"{self.base_url}/nutrition"
            
            async with session.get(url, headers=headers, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    # API returns a list, get the first item if available
                    if data and len(data) > 0:
                        return self._parse_food(data[0], food_name)
                    else:
                        return None
                else:
                    logger.error(f"API Ninjas Nutrition API food details failed: {response.status}")
                    return None
                    
        except Exception as e:
            logger.error(f"Error getting food details from API Ninjas Nutrition: {str(e)}")
            return None
    
    def _parse_search_results(self, data: List[Dict[str, Any]], limit: int) -> List[Dict[str, Any]]:
        """Parse search results from API Ninjas Nutrition API response"""
        foods = []
        
        # API Ninjas returns a list of nutrition items directly
        for i, item in enumerate(data[:limit]):
            food = {
                'id': f"apininjas_{item.get('name', '').lower().replace(' ', '_')}_{i}",
                'name': item.get('name', ''),
                'description': f"Nutrition data for {item.get('name', '')}",
                'category': 'general',
                'source': 'api_ninjas',
                'nutrition_preview': {
                    'calories': item.get('calories', 0),
                    'protein': item.get('protein_g', 0),
                    'carbohydrates': item.get('carbohydrates_total_g', 0),
                    'fat': item.get('fat_total_g', 0)
                }
            }
            foods.append(food)
        
        return foods
    
    def _parse_food(self, data: Dict[str, Any], food_name: str) -> Dict[str, Any]:
        """Parse detailed food information from API Ninjas Nutrition API response"""
        
        return {
            'id': f"apininjas_{food_name.lower().replace(' ', '_')}",
            'name': data.get('name', food_name),
            'description': f"Nutrition data for {data.get('name', food_name)}",
            'category': 'general',
            'serving_size': f"{data.get('serving_size_g', 100)}g",
            'nutrition': {
                'calories': data.get('calories', 0),
                'protein': data.get('protein_g', 0),
                'carbohydrates': data.get('carbohydrates_total_g', 0),
                'fat': data.get('fat_total_g', 0),
                'fiber': data.get('fiber_g', 0),
                'sugar': data.get('sugar_g', 0),
                'sodium': data.get('sodium_mg', 0),
                'cholesterol': data.get('cholesterol_mg', 0),
                'saturated_fat': data.get('fat_saturated_g', 0),
                'trans_fat': 0,  # Not provided by API Ninjas
                'potassium': data.get('potassium_mg', 0),
                'calcium': 0,  # Not provided by API Ninjas
                'iron': 0,  # Not provided by API Ninjas
                'vitamin_a': 0,  # Not provided by API Ninjas
                'vitamin_c': 0,  # Not provided by API Ninjas
            },
            'source': 'api_ninjas',
            'last_updated': datetime.now().isoformat()
        }
    
    def get_api_status(self) -> Dict[str, Any]:
        """Get the current status of the API Ninjas Nutrition API service"""
        return {
            'service': 'API Ninjas Nutrition',
            'configured': self.is_configured(),
            'api_key_present': bool(self.api_key),
            'base_url': self.base_url,
            'status': 'ready' if self.is_configured() else 'not_configured'
        }
