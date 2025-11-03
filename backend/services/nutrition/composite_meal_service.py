from ..ai_ml.gemini_meal_recognition import GeminiMealRecognitionService
from .api_ninjas_service import ApiNinjasNutritionService

class CompositeMealService:
    def __init__(self):
        self.gemini_service = GeminiMealRecognitionService()
        self.api_ninjas_service = ApiNinjasNutritionService()

    async def analyze_meal_image(self, image_path: str):
        # Step 1: Get a text description of the meal from the image using Gemini
        # We'll reuse the existing Gemini service, but we need a way to get just the food names
        # For now, let's assume the gemini service can be modified to return a simple list of food names
        gemini_analysis = await self.gemini_service.analyze_meal_image(image_path)
        
        # Extract food names from the Gemini analysis
        if not gemini_analysis or 'detected_foods' not in gemini_analysis:
            raise Exception("Could not identify food items from the image.")

        food_names = [food['food_item'] for food in gemini_analysis['detected_foods']]
        query = ", ".join(food_names)

        if not query:
            raise Exception("No food items detected to query for nutrition.")

        # Step 2: Get nutritional data from API Ninjas using the text query
        nutrition_data = await self.api_ninjas_service.get_nutrition_data(query)

        # Step 3: Adapt the API Ninjas response to the format expected by the frontend
        return self._adapt_response(gemini_analysis, nutrition_data)

    def _adapt_response(self, gemini_analysis: dict, api_ninjas_data: list):
        # This is a placeholder for the data transformation logic.
        # We will need to map the data from API Ninjas to the structure of our `total_nutrition` and `detected_foods` that the frontend expects.
        
        total_calories = sum(item.get('calories', 0) for item in api_ninjas_data)
        total_protein = sum(item.get('protein_g', 0) for item in api_ninjas_data)
        total_carbs = sum(item.get('carbohydrates_total_g', 0) for item in api_ninjas_data)
        total_fat = sum(item.get('fat_total_g', 0) for item in api_ninjas_data)

        # For simplicity, we'll just pass the raw data for now
        # In a real application, we would create a more robust mapping
        adapted_response = gemini_analysis  # Start with the rich context from Gemini

        adapted_response['total_nutrition'] = {
            'calories': round(total_calories, 2),
            'protein': round(total_protein, 2),
            'carbohydrates': round(total_carbs, 2),
            'fat': round(total_fat, 2),
            'health_score': gemini_analysis.get('total_nutrition', {}).get('health_score', 75) # Keep health score from Gemini
        }

        # We can also update the detected foods with the new data
        adapted_response['detected_foods'] = api_ninjas_data

        return adapted_response
