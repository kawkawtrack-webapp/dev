import requests
import base64
import os
from typing import Dict, List, Optional, Tuple
from PIL import Image
import io
import hashlib
import hmac
import time
import urllib.parse
from dotenv import load_dotenv

load_dotenv()

class MealRecognitionService:
    """
    Service for meal recognition using FatSecret Platform API
    """
    
    def __init__(self):
        self.client_id = os.getenv("FATSECRET_CLIENT_ID")
        self.client_secret = os.getenv("FATSECRET_CLIENT_SECRET")
        self.base_url = "https://platform.fatsecret.com/rest/server.api"
        
        # Fallback to demo mode if credentials not provided
        self.demo_mode = not (self.client_id and self.client_secret)
        
    def _get_oauth_signature(self, method: str, url: str, params: Dict) -> str:
        """Generate OAuth 1.0 signature for FatSecret API"""
        if self.demo_mode:
            return "demo_signature"
            
        # Sort parameters
        sorted_params = sorted(params.items())
        param_string = "&".join([f"{k}={v}" for k, v in sorted_params])
        
        # Create signature base string
        base_string = f"{method}&{urllib.parse.quote(url, safe='')}&{urllib.parse.quote(param_string, safe='')}"
        
        # Create signing key
        signing_key = f"{urllib.parse.quote(self.client_secret, safe='')}&"
        
        # Generate signature
        signature = base64.b64encode(
            hmac.new(signing_key.encode(), base_string.encode(), hashlib.sha1).digest()
        ).decode()
        
        return signature
    
    def _make_api_request(self, method: str, params: Dict) -> Dict:
        """Make authenticated request to FatSecret API"""
        if self.demo_mode:
            return self._get_demo_response(method, params)
            
        # Add OAuth parameters
        oauth_params = {
            "oauth_consumer_key": self.client_id,
            "oauth_nonce": str(int(time.time())),
            "oauth_signature_method": "HMAC-SHA1",
            "oauth_timestamp": str(int(time.time())),
            "oauth_version": "1.0",
            "method": method,
            "format": "json"
        }
        
        # Merge with method-specific parameters
        all_params = {**oauth_params, **params}
        
        # Generate signature
        signature = self._get_oauth_signature("POST", self.base_url, all_params)
        all_params["oauth_signature"] = signature
        
        try:
            response = requests.post(self.base_url, data=all_params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"API request failed: {e}")
            return {"error": str(e)}
    
    def _get_demo_response(self, method: str, params: Dict) -> Dict:
        """Return demo response when API credentials are not available"""
        if method == "foods.search":
            return {
                "foods": {
                    "food": [
                        {
                            "food_id": "12345",
                            "food_name": "Grilled Chicken Breast",
                            "food_type": "Generic",
                            "food_url": "https://www.fatsecret.com/calories-nutrition/generic/chicken-breast-grilled"
                        },
                        {
                            "food_id": "67890",
                            "food_name": "Mixed Green Salad",
                            "food_type": "Generic",
                            "food_url": "https://www.fatsecret.com/calories-nutrition/generic/mixed-green-salad"
                        }
                    ]
                }
            }
        elif method == "food.get":
            food_id = params.get("food_id", "12345")
            if food_id == "12345":
                return {
                    "food": {
                        "food_id": "12345",
                        "food_name": "Grilled Chicken Breast",
                        "food_type": "Generic",
                        "servings": {
                            "serving": [
                                {
                                    "serving_id": "1",
                                    "serving_description": "100g",
                                    "serving_url": "https://www.fatsecret.com/calories-nutrition/generic/chicken-breast-grilled",
                                    "metric_serving_amount": "100.000",
                                    "metric_serving_unit": "g",
                                    "calories": "165",
                                    "carbohydrate": "0.00",
                                    "protein": "31.02",
                                    "fat": "3.57",
                                    "fiber": "0.0",
                                    "sugar": "0.00",
                                    "sodium": "74"
                                }
                            ]
                        }
                    }
                }
            else:
                return {
                    "food": {
                        "food_id": "67890",
                        "food_name": "Mixed Green Salad",
                        "food_type": "Generic",
                        "servings": {
                            "serving": [
                                {
                                    "serving_id": "1",
                                    "serving_description": "1 cup",
                                    "serving_url": "https://www.fatsecret.com/calories-nutrition/generic/mixed-green-salad",
                                    "metric_serving_amount": "55.000",
                                    "metric_serving_unit": "g",
                                    "calories": "9",
                                    "carbohydrate": "1.83",
                                    "protein": "0.90",
                                    "fat": "0.10",
                                    "fiber": "1.0",
                                    "sugar": "1.00",
                                    "sodium": "11"
                                }
                            ]
                        }
                    }
                }
        
        return {"error": "Unknown method"}
    
    def analyze_meal_image(self, image_data: bytes) -> Dict:
        """
        Analyze meal image and return food recognition results
        
        Note: This is a simplified implementation. In a real-world scenario,
        you would use computer vision APIs like Google Vision AI, AWS Rekognition,
        or specialized food recognition services.
        """
        try:
            # Process image
            image = Image.open(io.BytesIO(image_data))
            
            # For demo purposes, we'll simulate food detection
            # In reality, you'd use ML models to detect food items
            detected_foods = self._simulate_food_detection(image)
            
            # Get nutrition data for detected foods
            nutrition_results = []
            for food_name in detected_foods:
                nutrition_data = self.get_food_nutrition(food_name)
                if nutrition_data:
                    nutrition_results.append(nutrition_data)
            
            return {
                "success": True,
                "detected_foods": detected_foods,
                "nutrition_data": nutrition_results,
                "confidence": 0.85,  # Simulated confidence score
                "total_calories": sum([item.get("calories", 0) for item in nutrition_results])
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Image analysis failed: {str(e)}"
            }
    
    def _simulate_food_detection(self, image: Image.Image) -> List[str]:
        """
        Simulate food detection from image
        In a real implementation, this would use computer vision
        """
        # Analyze image properties to simulate detection
        width, height = image.size
        
        # Simple heuristic based on image characteristics
        if width > height:
            # Landscape images might contain multiple items
            return ["Grilled Chicken Breast", "Mixed Green Salad"]
        else:
            # Portrait images might be single items
            return ["Grilled Chicken Breast"]
    
    def search_food(self, query: str) -> List[Dict]:
        """Search for food items by name"""
        params = {
            "search_expression": query,
            "max_results": "10"
        }
        
        response = self._make_api_request("foods.search", params)
        
        if "foods" in response and "food" in response["foods"]:
            foods = response["foods"]["food"]
            # Ensure foods is a list
            if isinstance(foods, dict):
                foods = [foods]
            return foods
        
        return []
    
    def get_food_nutrition(self, food_name: str) -> Optional[Dict]:
        """Get nutrition information for a specific food"""
        # First search for the food
        foods = self.search_food(food_name)
        
        if not foods:
            return None
        
        # Get detailed nutrition for the first result
        food_id = foods[0]["food_id"]
        params = {"food_id": food_id}
        
        response = self._make_api_request("food.get", params)
        
        if "food" in response:
            food_data = response["food"]
            servings = food_data.get("servings", {})
            
            if "serving" in servings:
                serving_data = servings["serving"]
                # Handle both single serving and multiple servings
                if isinstance(serving_data, list):
                    serving = serving_data[0]  # Use first serving
                else:
                    serving = serving_data
                
                return {
                    "food_id": food_data["food_id"],
                    "food_name": food_data["food_name"],
                    "calories": float(serving.get("calories", 0)),
                    "protein": float(serving.get("protein", 0)),
                    "carbohydrates": float(serving.get("carbohydrate", 0)),
                    "fat": float(serving.get("fat", 0)),
                    "fiber": float(serving.get("fiber", 0)),
                    "sugar": float(serving.get("sugar", 0)),
                    "sodium": float(serving.get("sodium", 0)),
                    "serving_size": float(serving.get("metric_serving_amount", 100)),
                    "serving_unit": serving.get("metric_serving_unit", "g")
                }
        
        return None
    
    def estimate_portion_size(self, image_data: bytes, food_name: str) -> float:
        """
        Estimate portion size from image
        This is a simplified implementation - real-world would use computer vision
        """
        try:
            image = Image.open(io.BytesIO(image_data))
            width, height = image.size
            
            # Simple heuristic based on image size
            # In reality, you'd use object detection and size estimation
            area = width * height
            
            # Normalize to a reasonable portion size (in grams)
            if area < 100000:  # Small image
                return 50.0
            elif area < 500000:  # Medium image
                return 150.0
            else:  # Large image
                return 250.0
                
        except Exception:
            return 100.0  # Default portion size