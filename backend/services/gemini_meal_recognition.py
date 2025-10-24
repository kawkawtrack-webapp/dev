import os
import io
import base64
import json
from typing import Dict, List, Optional
from PIL import Image
import google.generativeai as genai
from google.generativeai.types import HarmCategory, HarmBlockThreshold

class GeminiMealRecognitionService:
    """
    Meal recognition service using Google's Gemini AI for food analysis
    """
    
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Initialize the model
        self.model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            safety_settings={
                HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
                HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
            }
        )
    
    def analyze_meal_image(self, image_data: bytes) -> Dict:
        """
        Analyze meal image using Gemini AI and return food recognition results
        """
        try:
            # Process image
            image = Image.open(io.BytesIO(image_data))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Resize image if too large (Gemini has size limits)
            max_size = 1024
            if max(image.size) > max_size:
                ratio = max_size / max(image.size)
                new_size = tuple(int(dim * ratio) for dim in image.size)
                image = image.resize(new_size, Image.Resampling.LANCZOS)
            
            # Create the prompt for food analysis
            prompt = """
            Analyze this food image and provide detailed nutritional information. Please respond with a JSON object containing:

            {
                "detected_foods": [
                    {
                        "name": "food name",
                        "confidence": 0.95,
                        "estimated_portion_grams": 150,
                        "nutrition": {
                            "calories": 250,
                            "protein": 25.0,
                            "carbohydrates": 15.0,
                            "fat": 8.0,
                            "fiber": 3.0,
                            "sugar": 5.0,
                            "sodium": 400
                        }
                    }
                ],
                "total_nutrition": {
                    "calories": 250,
                    "protein": 25.0,
                    "carbohydrates": 15.0,
                    "fat": 8.0,
                    "fiber": 3.0,
                    "sugar": 5.0,
                    "sodium": 400
                },
                "confidence": 0.85,
                "analysis_notes": "Brief description of what you see"
            }

            Important guidelines:
            - Identify all visible food items
            - Estimate realistic portion sizes in grams
            - Provide accurate nutritional values per 100g serving
            - Calculate total nutrition for estimated portions
            - Be conservative with confidence scores
            - If you can't identify something clearly, mention it in analysis_notes
            """
            
            # Generate response
            response = self.model.generate_content([prompt, image])
            
            # Parse the JSON response
            response_text = response.text.strip()
            
            # Clean up the response text (remove markdown formatting if present)
            if response_text.startswith('```json'):
                response_text = response_text[7:]
            if response_text.endswith('```'):
                response_text = response_text[:-3]
            
            try:
                analysis_result = json.loads(response_text)
            except json.JSONDecodeError:
                # If JSON parsing fails, create a fallback response
                analysis_result = {
                    "detected_foods": [
                        {
                            "name": "Unknown Food Item",
                            "confidence": 0.5,
                            "estimated_portion_grams": 100,
                            "nutrition": {
                                "calories": 150,
                                "protein": 10.0,
                                "carbohydrates": 20.0,
                                "fat": 5.0,
                                "fiber": 2.0,
                                "sugar": 3.0,
                                "sodium": 200
                            }
                        }
                    ],
                    "total_nutrition": {
                        "calories": 150,
                        "protein": 10.0,
                        "carbohydrates": 20.0,
                        "fat": 5.0,
                        "fiber": 2.0,
                        "sugar": 3.0,
                        "sodium": 200
                    },
                    "confidence": 0.5,
                    "analysis_notes": f"AI response parsing failed. Raw response: {response_text[:200]}..."
                }
            
            return {
                "success": True,
                "analysis": analysis_result,
                "raw_response": response_text
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Gemini AI analysis failed: {str(e)}"
            }
    
    def get_food_suggestions(self, query: str) -> List[Dict]:
        """
        Get food suggestions based on a text query using Gemini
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
            
            response = self.model.generate_content(prompt)
            response_text = response.text.strip()
            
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
        Estimate portion size from image using Gemini AI
        """
        try:
            image = Image.open(io.BytesIO(image_data))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            prompt = f"""
            Look at this image of "{food_name}" and estimate the portion size in grams.
            Consider typical serving sizes and visual cues like plate size, utensils, or other reference objects.
            
            Respond with just a number (the estimated weight in grams).
            For example: 150
            """
            
            response = self.model.generate_content([prompt, image])
            
            try:
                # Extract number from response
                weight_str = response.text.strip()
                weight = float(''.join(filter(str.isdigit, weight_str)))
                
                # Ensure reasonable bounds
                return max(10.0, min(1000.0, weight))
                
            except (ValueError, TypeError):
                return 100.0  # Default portion size
                
        except Exception as e:
            print(f"Error estimating portion size: {e}")
            return 100.0  # Default portion size