import os
import io
import base64
import json
from typing import Dict, List, Optional
from PIL import Image
from openai import OpenAI

class OpenRouterMealRecognitionService:
    """
    Meal recognition service using OpenRouter AI for food analysis
    """
    
    def __init__(self):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        if not self.api_key:
            raise ValueError("OPENROUTER_API_KEY environment variable is required")
        
        # Initialize OpenRouter client
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://openrouter.ai/api/v1"
        )
    
    def analyze_meal_image(self, image_data: bytes) -> Dict:
        """
        Analyze meal image using OpenRouter AI and return food recognition results
        """
        try:
            # Process image
            image = Image.open(io.BytesIO(image_data))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Resize image if too large (OpenRouter has size limits)
            max_size = 1024
            if max(image.size) > max_size:
                ratio = max_size / max(image.size)
                new_size = tuple(int(dim * ratio) for dim in image.size)
                image = image.resize(new_size, Image.Resampling.LANCZOS)
            
            # Convert image to base64
            buffered = io.BytesIO()
            image.save(buffered, format="JPEG")
            image_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
            
            # Create the enhanced prompt for comprehensive food analysis
            prompt = """
            You are an expert nutritionist and food recognition AI. Analyze this food image and provide comprehensive nutritional and health information. Please respond with a detailed JSON object containing:

            {
                "detected_foods": [
                    {
                        "name": "specific food name",
                        "category": "food category (e.g., protein, vegetable, grain, dairy, fruit)",
                        "confidence": 0.95,
                        "estimated_portion_grams": 150,
                        "cooking_method": "preparation method if visible",
                        "ingredients": ["list", "of", "visible", "ingredients"],
                        "nutrition": {
                            "calories": 250,
                            "protein": 25.0,
                            "carbohydrates": 15.0,
                            "fat": 8.0,
                            "saturated_fat": 2.5,
                            "fiber": 3.0,
                            "sugar": 5.0,
                            "sodium": 400,
                            "potassium": 300,
                            "calcium": 50,
                            "iron": 2.0,
                            "vitamin_c": 10,
                            "vitamin_a": 100
                        },
                        "health_benefits": ["list of health benefits"],
                        "allergens": ["potential allergens"],
                        "dietary_tags": ["vegetarian", "gluten-free", "high-protein", etc.]
                    }
                ],
                "total_nutrition": {
                    "calories": 250,
                    "protein": 25.0,
                    "carbohydrates": 15.0,
                    "fat": 8.0,
                    "saturated_fat": 2.5,
                    "fiber": 3.0,
                    "sugar": 5.0,
                    "sodium": 400,
                    "potassium": 300,
                    "calcium": 50,
                    "iron": 2.0,
                    "vitamin_c": 10,
                    "vitamin_a": 100
                },
                "health_analysis": {
                    "health_score": 85,
                    "nutritional_balance": "well-balanced/high-protein/high-carb/high-fat",
                    "calorie_density": "low/moderate/high",
                    "processing_level": "whole/minimally processed/processed/ultra-processed",
                    "meal_timing_suitability": {
                        "breakfast": true,
                        "lunch": true,
                        "dinner": true,
                        "snack": false
                    }
                },
                "health_insights": {
                    "positive_aspects": ["list of healthy aspects"],
                    "areas_for_improvement": ["suggestions for healthier choices"],
                    "recommendations": ["specific dietary recommendations"],
                    "portion_assessment": "appropriate/too large/too small"
                },
                "meal_context": {
                    "meal_type": "breakfast/lunch/dinner/snack",
                    "cuisine_style": "cuisine type if identifiable",
                    "estimated_prep_time": "cooking time estimate",
                    "complexity": "simple/moderate/complex"
                },
                "confidence": 0.85,
                "analysis_notes": "Detailed description of what you observe in the image"
            }

            CRITICAL ANALYSIS GUIDELINES:
            1. FOOD IDENTIFICATION:
               - Identify ALL visible food items, even small garnishes or sides
               - Be specific with food names (e.g., "grilled chicken breast" not just "chicken")
               - Identify cooking methods when visible (grilled, fried, steamed, etc.)
               - List visible ingredients and seasonings

            2. PORTION ESTIMATION:
               - Use visual cues like plate size, utensils, hands for scale
               - Consider typical serving sizes for each food type
               - Be realistic with portion weights in grams

            3. NUTRITIONAL ACCURACY:
               - Provide precise nutritional values based on actual food composition
               - Account for cooking methods (fried foods have more calories/fat)
               - Include micronutrients when significant amounts are present

            4. HEALTH SCORING (1-100):
               - 90-100: Exceptionally healthy (whole foods, balanced macros, nutrient-dense)
               - 80-89: Very healthy (mostly whole foods, good balance)
               - 70-79: Healthy (some processed foods, decent balance)
               - 60-69: Moderately healthy (mixed processed/whole foods)
               - 50-59: Average (typical Western diet)
               - 40-49: Below average (high processed foods, poor balance)
               - 30-39: Unhealthy (mostly processed, high calories/sodium/sugar)
               - 20-29: Very unhealthy (fast food, fried, high sugar)
               - 10-19: Extremely unhealthy (junk food, very high calories/sugar/fat)

            5. HEALTH INSIGHTS:
               - Provide actionable, specific recommendations
               - Consider nutritional balance, processing level, and portion size
               - Suggest healthier alternatives when appropriate
               - Be encouraging while being honest about health aspects

            6. CONFIDENCE SCORING:
               - Be conservative with confidence scores
               - Consider image quality, lighting, and visibility
               - Lower confidence for partially obscured or unclear items
            """
            
            # Generate response using OpenRouter with vision model
            response = self.client.chat.completions.create(
                model="meta-llama/llama-3.2-3b-instruct:free",  # Llama 3.2 3B Instruct for stable performance
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_base64}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=1000,
                temperature=0.3
            )
            
            # Parse the JSON response
            response_text = response.choices[0].message.content.strip()
            
            # Clean up the response text (remove markdown formatting if present)
            if response_text.startswith('```json'):
                response_text = response_text[7:]
            if response_text.endswith('```'):
                response_text = response_text[:-3]
            
            try:
                analysis_result = json.loads(response_text)
            except json.JSONDecodeError:
                # If JSON parsing fails, create a comprehensive fallback response
                analysis_result = {
                    "detected_foods": [
                        {
                            "name": "Unknown Food Item",
                            "category": "mixed",
                            "confidence": 0.5,
                            "estimated_portion_grams": 100,
                            "cooking_method": "unknown",
                            "ingredients": ["unidentified ingredients"],
                            "nutrition": {
                                "calories": 150,
                                "protein": 10.0,
                                "carbohydrates": 20.0,
                                "fat": 5.0,
                                "saturated_fat": 2.0,
                                "fiber": 2.0,
                                "sugar": 3.0,
                                "sodium": 200,
                                "potassium": 150,
                                "calcium": 30,
                                "iron": 1.0,
                                "vitamin_c": 5,
                                "vitamin_a": 50
                            },
                            "health_benefits": ["unable to determine"],
                            "allergens": ["unknown"],
                            "dietary_tags": ["unknown"]
                        }
                    ],
                    "total_nutrition": {
                        "calories": 150,
                        "protein": 10.0,
                        "carbohydrates": 20.0,
                        "fat": 5.0,
                        "saturated_fat": 2.0,
                        "fiber": 2.0,
                        "sugar": 3.0,
                        "sodium": 200,
                        "potassium": 150,
                        "calcium": 30,
                        "iron": 1.0,
                        "vitamin_c": 5,
                        "vitamin_a": 50
                    },
                    "health_analysis": {
                        "health_score": 50,
                        "nutritional_balance": "unknown",
                        "calorie_density": "moderate",
                        "processing_level": "unknown",
                        "meal_timing_suitability": {
                            "breakfast": True,
                            "lunch": True,
                            "dinner": True,
                            "snack": True
                        }
                    },
                    "health_insights": {
                        "positive_aspects": ["Unable to analyze due to parsing error"],
                        "areas_for_improvement": ["Please try uploading a clearer image"],
                        "recommendations": ["Retake photo with better lighting"],
                        "portion_assessment": "unknown"
                    },
                    "meal_context": {
                        "meal_type": "unknown",
                        "cuisine_style": "unknown",
                        "estimated_prep_time": "unknown",
                        "complexity": "unknown"
                    },
                    "confidence": 0.5,
                    "analysis_notes": f"AI response parsing failed. Please try uploading a clearer image. Raw response: {response_text[:200]}..."
                }
            
            return {
                "success": True,
                "analysis": analysis_result,
                "raw_response": response_text
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"OpenRouter AI analysis failed: {str(e)}"
            }
    
    def get_food_suggestions(self, query: str) -> List[Dict]:
        """
        Get food suggestions based on a text query using OpenRouter
        """
        try:
            prompt = f"""
            Provide nutritional information for "{query}". Respond with a JSON array of possible food matches:

            [
                {{
                    "name": "food name",
                    "description": "brief description",
                    "nutrition_per_100g": {{
                        "calories": 250,
                        "protein": 25.0,
                        "carbohydrates": 15.0,
                        "fat": 8.0,
                        "fiber": 3.0,
                        "sugar": 5.0,
                        "sodium": 400
                    }},
                    "common_serving_size": "1 cup (150g)"
                }}
            ]

            Provide up to 5 most relevant matches.
            """
            
            response = self.client.chat.completions.create(
                model="meta-llama/llama-3.2-3b-instruct:free",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=800,
                temperature=0.3
            )
            
            response_text = response.choices[0].message.content.strip()
            
            # Clean up the response text
            if response_text.startswith('```json'):
                response_text = response_text[7:]
            if response_text.endswith('```'):
                response_text = response_text[:-3]
            
            try:
                suggestions = json.loads(response_text)
                return suggestions if isinstance(suggestions, list) else []
            except json.JSONDecodeError:
                return []
                
        except Exception as e:
            print(f"Error getting food suggestions: {e}")
            return []
    
    def estimate_portion_size(self, image_data: bytes, food_name: str) -> float:
        """
        Estimate portion size from image using OpenRouter AI
        """
        try:
            image = Image.open(io.BytesIO(image_data))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Convert image to base64
            buffered = io.BytesIO()
            image.save(buffered, format="JPEG")
            image_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
            
            prompt = f"""
            Look at this image of "{food_name}" and estimate the portion size in grams.
            Consider typical serving sizes and visual cues like plate size, utensils, or other reference objects.
            
            Respond with just a number (the estimated weight in grams).
            For example: 150
            """
            
            response = self.client.chat.completions.create(
                model="meta-llama/llama-3.2-3b-instruct:free",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_base64}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=50,
                temperature=0.3
            )
            
            try:
                # Extract number from response
                weight_str = response.choices[0].message.content.strip()
                weight = float(''.join(filter(str.isdigit, weight_str)))
                
                # Ensure reasonable bounds
                return max(10.0, min(1000.0, weight))
                
            except (ValueError, TypeError):
                return 100.0  # Default portion size
                
        except Exception as e:
            print(f"Error estimating portion size: {e}")
            return 100.0  # Default portion size