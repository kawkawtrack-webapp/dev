"""
Gemini Integration Layer for Malaysian Cuisine Analysis
Advanced prompt engineering and parameter extraction for Malaysian food context
Emotion detection mapping between food choices and mood indicators
"""

import os
import json
import re
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser

from ..nutrition.dual_api_service import dual_api_service
from .langchain_tools.nutrition_tools import get_nutrition_tool

class GeminiMalaysianIntegration:
    """Gemini AI integration specialized for Malaysian cuisine analysis"""
    
    def __init__(self):
        """Initialize Gemini with Malaysian cuisine specialization"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Initialize Gemini models for different tasks
        self.vision_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.3,
            top_p=0.8,
            top_k=40,
            max_output_tokens=8192
        )
        
        self.text_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.7,
            top_p=0.95,
            top_k=40,
            max_output_tokens=4096
        )
        
        self.output_parser = StrOutputParser()
        
        # Malaysian cuisine context templates
        self.malaysian_context = self._load_malaysian_context()
        
        # Emotion-food mapping for mood analysis
        self.emotion_food_mapping = self._load_emotion_food_mapping()
    
    def _load_malaysian_context(self) -> Dict[str, Any]:
        """Load Malaysian cuisine context data"""
        return {
            "ingredients": {
                "local_names": {
                    "sambal": "chili_based_sauce",
                    "belacan": "fermented_shrimp_paste",
                    "tempeh": "fermented_soybean_cake",
                    "kangkung": "water_spinach",
                    "petai": "parkia_speciosa_bitter_bean",
                    "sawi": "chinese_cabbage",
                    "kailan": "chinese_broccoli",
                    "ulam": "traditional_salad_herbs",
                    "kerabu": "malay_salad",
                    "gulai": "malay_coconut_curry",
                    "kari": "indian_inspired_curry",
                    "rendang": "dry_spicy_meat_curry",
                    "lemak": "coconut_milk_rich",
                    "pedas": "spicy_hot",
                    "masak merah": "red_chili_cooked",
                    "masak hitam": "black_sweet_soy_cooked"
                },
                "regional_specialties": {
                    "penang": ["char kway teow", "assam laksa", "hokkien mee"],
                    "kelantan": ["nasi kerabu", "ayam percik", "nasi dagang"],
                    "sabah": ["hinava", "ambuyat", "nasi kuning"],
                    "sarawak": ["manok pansoh", "kolo mee", "sarawak laksa"],
                    "johor": ["laksa johor", "mee bandung", "nasi briyani"],
                    "melaka": ["asam pedas", "cendol", "satay celup"],
                    "perak": ["rendang tok", "gulai tempoyak", "kawah"]
                },
                "festive_foods": {
                    "hari_raya": ["rendang", "ketupat", "satay", "lemang", "kuih raya"],
                    "chinese_new_year": ["yee sang", "nian gao", "bak kwa", "mandarin oranges"],
                    "deepavali": ["murukku", "ladoo", "payasam", "ghee rice"],
                    "christmas": ["fruit cake", "roast chicken", "log cake"],
                    "aidilfitri": ["kuih tart", "biskut arab", "dodol"]
                }
            },
            "cooking_methods": {
                "traditional": [
                    "grilling over charcoal", "steaming in banana leaves", 
                    "cooking in bamboo", "clay pot cooking", "wok hei technique"
                ],
                "modern": [
                    "air frying", "pressure cooking", "sous vide", "modern baking"
                ]
            },
            "dietary_patterns": {
                "halal_requirements": [
                    "no_pork", "no_alcohol", "halal_meat_preparation",
                    "separate_utensils_for_meat_and_dairy"
                ],
                "cultural_preferences": [
                    "rice_as_staple", "spice_tolerance", "communal_eating",
                    "right_hand_eating_tradition"
                ]
            }
        }
    
    def _load_emotion_food_mapping(self) -> Dict[str, Dict[str, Any]]:
        """Load emotion-food mood mapping data"""
        return {
            "happy": {
                "food_preferences": ["sweet_foods", "festive_dishes", "colorful_meals"],
                "malaysian_dishes": ["kuih_muih", "cendol", "ais_kacang", "teh_tarik"],
                "nutritional_focus": ["moderate_calories", "comfort_foods", "social_foods"],
                "avoid": ["heavy_spicy", "bitter_tastes"]
            },
            "sad": {
                "food_preferences": ["comfort_foods", "warm_meals", "familiar_dishes"],
                "malaysian_dishes": ["congee", "chicken_soup", "nasi_lemak_mild", "milo_tongkat"],
                "nutritional_focus": ["warm_ingredients", "protein_rich", "complex_carbs"],
                "avoid": ["overly_spicy", "new_exotic_foods"]
            },
            "stressed": {
                "food_preferences": ["calming_foods", "herbal_ingredients", "light_meals"],
                "malaysian_dishes": ["barley_drink", "ginger_tea", "clear_soup", "steamed_fish"],
                "nutritional_focus": ["b_vitamins", "magnesium", "omega_3", "low_caffeine"],
                "avoid": ["high_caffeine", "excessive_sugar", "heavy_fats"]
            },
            "energetic": {
                "food_preferences": ["protein_rich", "complex_carbs", "natural_energy"],
                "malaysian_dishes": ["nasi_lemak", "mee_goreng_mamak", "roti_canai", "satay"],
                "nutritional_focus": ["sustained_energy", "protein_complex", "fiber_rich"],
                "avoid": ["heavy_fats", "excessive_sugar"]
            },
            "angry": {
                "food_preferences": ["cooling_foods", "soothing_ingredients", "stress_reducing"],
                "malaysian_dishes": ["cooling_herbs_drink", "cucumber_soup", "mint_tea"],
                "nutritional_focus": ["antioxidants", "magnesium", "b_vitamins", "hydration"],
                "avoid": ["spicy_foods", "heating_ingredients", "caffeine"]
            },
            "anxious": {
                "food_preferences": ["grounding_foods", "routine_meals", "familiar_tastes"],
                "malaysian_dishes": ["plain_rice", "simple_vegetables", "warm_soups"],
                "nutritional_focus": ["stable_blood_sugar", "magnesium", "tryptophan"],
                "avoid": ["excessive_caffeine", "sugar_spikes", "unfamiliar_foods"]
            }
        }
    
    async def analyze_meal_with_malaysian_context(
        self, 
        image_data: Optional[bytes] = None,
        text_query: Optional[str] = None,
        user_preferences: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze meal with Malaysian cultural context
        
        Args:
            image_data: Optional image bytes for vision analysis
            text_query: Optional text description of meal
            user_preferences: User dietary preferences and restrictions
            
        Returns:
            Comprehensive analysis with Malaysian context
        """
        try:
            # Build Malaysian context prompt
            context_prompt = self._build_malaysian_context_prompt(user_preferences)
            
            # Analyze with vision if image provided
            vision_analysis = None
            if image_data:
                vision_analysis = await self._analyze_image_with_malaysian_context(
                    image_data, context_prompt
                )
            
            # Analyze with text if query provided
            text_analysis = None
            if text_query:
                text_analysis = await self._analyze_text_with_malaysian_context(
                    text_query, context_prompt
                )
            
            # Combine analyses and enhance with Malaysian context
            combined_analysis = self._combine_analyses_with_malaysian_context(
                vision_analysis, text_analysis, user_preferences
            )
            
            # Get nutritional data
            if combined_analysis.get("identified_foods"):
                nutrition_analysis = await self._get_nutritional_analysis(
                    combined_analysis["identified_foods"]
                )
                combined_analysis["nutrition"] = nutrition_analysis
            
            return {
                "success": True,
                "analysis": combined_analysis,
                "malaysian_context": self.malaysian_context,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian meal analysis failed: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def _build_malaysian_context_prompt(self, user_preferences: Optional[Dict] = None) -> str:
        """Build comprehensive Malaysian context prompt"""
        base_context = """
        You are an expert Malaysian cuisine AI specialist with deep knowledge of:
        
        🇲🇾 MALAYSIAN CULINARY EXPERTISE:
        - Regional specialties (Penang, Kelantan, Sabah, Sarawak, etc.)
        - Festive foods (Hari Raya, Chinese New Year, Deepavali)
        - Traditional cooking methods (wok hei, banana leaf, bamboo)
        - Local ingredient names (sambal, belacan, tempeh, kangkung)
        - Cultural dietary practices (halal requirements, communal eating)
        - Street food culture and hawker specialties
        
        ANALYSIS REQUIREMENTS:
        1. IDENTIFY MALAYSIAN DISHES FIRST before generic Western equivalents
        2. Use local names for ingredients (e.g., "kangkung" not "water spinach")
        3. Recognize regional variations and cooking styles
        4. Consider cultural significance and traditional pairings
        5. Account for Malaysian taste preferences (spicy, savory, sweet)
        6. Identify halal status indicators
        """
        
        # Add user preferences
        if user_preferences:
            base_context += f"\n\nUSER PREFERENCES:\n{json.dumps(user_preferences, indent=2)}"
        
        # Add Malaysian ingredient mappings
        base_context += f"\n\nMALAYSIAN INGREDIENT MAPPINGS:\n{json.dumps(self.malaysian_context['ingredients']['local_names'], indent=2)}"
        
        return base_context
    
    async def _analyze_image_with_malaysian_context(
        self, 
        image_data: bytes, 
        context_prompt: str
    ) -> Dict[str, Any]:
        """Analyze image with Malaysian context using Gemini Vision"""
        try:
            # Prepare vision prompt
            vision_prompt = f"""
            {context_prompt}
            
            IMAGE ANALYSIS TASK:
            Analyze this food image with Malaysian culinary expertise:
            
            1. PRIMARY DISH IDENTIFICATION:
               - Identify the main Malaysian dish if visible
               - Note regional variations (e.g., "Penang Char Kway Teow")
               - Recognize cooking methods (wok hei, steaming, grilling)
            
            2. INGREDIENT ANALYSIS:
               - List all visible ingredients with Malaysian names
               - Identify key Malaysian ingredients (sambal, belacan, etc.)
               - Note garnishes and condiments
            
            3. CULTURAL CONTEXT:
               - Identify meal type (breakfast, lunch, dinner, snack)
               - Note if it's street food, festive food, or home cooking
               - Suggest traditional pairings
            
            4. NUTRITIONAL INSIGHTS:
               - Estimate portion sizes using Malaysian serving standards
               - Note cooking methods affecting nutrition
               - Identify health considerations
            
            Provide detailed analysis in JSON format.
            """
            
            # Create message with image
            import base64
            image_base64 = base64.b64encode(image_data).decode()
            
            message = HumanMessage(
                content=[
                    {"type": "text", "text": vision_prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
            )
            
            # Generate response
            response = await self.vision_model.ainvoke([message])
            response_text = response.content
            
            # Parse JSON response
            try:
                # Clean response text
                if response_text.startswith("```json"):
                    response_text = response_text[7:]
                if response_text.endswith("```"):
                    response_text = response_text[:-3]
                
                analysis = json.loads(response_text)
                return {
                    "success": True,
                    "method": "gemini_vision",
                    "analysis": analysis,
                    "raw_response": response_text
                }
            except json.JSONDecodeError:
                return {
                    "success": False,
                    "error": "Failed to parse Gemini vision response",
                    "raw_response": response_text
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Gemini vision analysis failed: {str(e)}"
            }
    
    async def _analyze_text_with_malaysian_context(
        self, 
        text_query: str, 
        context_prompt: str
    ) -> Dict[str, Any]:
        """Analyze text query with Malaysian context"""
        try:
            # Prepare text analysis prompt
            text_prompt = f"""
            {context_prompt}
            
            TEXT ANALYSIS TASK:
            Analyze this food description with Malaysian culinary expertise:
            
            "{text_query}"
            
            1. DISH RECOGNITION:
               - Identify Malaysian dishes mentioned
               - Recognize local ingredient names
               - Understand cooking method descriptions
            
            2. NUTRITIONAL ASSESSMENT:
               - Estimate nutritional profile
               - Note health considerations
               - Suggest balanced alternatives if needed
            
            3. CULTURAL INSIGHTS:
               - Provide cultural context
               - Suggest traditional pairings
               - Note festive or regional significance
            
            Provide comprehensive analysis in JSON format.
            """
            
            message = HumanMessage(content=text_prompt)
            response = await self.text_model.ainvoke([message])
            response_text = response.content
            
            # Parse JSON response
            try:
                if response_text.startswith("```json"):
                    response_text = response_text[7:]
                if response_text.endswith("```"):
                    response_text = response_text[:-3]
                
                analysis = json.loads(response_text)
                return {
                    "success": True,
                    "method": "gemini_text",
                    "analysis": analysis,
                    "raw_response": response_text
                }
            except json.JSONDecodeError:
                return {
                    "success": False,
                    "error": "Failed to parse Gemini text response",
                    "raw_response": response_text
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Gemini text analysis failed: {str(e)}"
            }
    
    def _combine_analyses_with_malaysian_context(
        self,
        vision_analysis: Optional[Dict],
        text_analysis: Optional[Dict],
        user_preferences: Optional[Dict]
    ) -> Dict[str, Any]:
        """Combine vision and text analyses with Malaysian context"""
        combined = {
            "identified_foods": [],
            "ingredients": [],
            "cooking_methods": [],
            "cultural_context": {},
            "meal_type": "unknown",
            "regional_origin": "unknown",
            "health_insights": {},
            "recommendations": []
        }
        
        # Extract data from successful analyses
        if vision_analysis and vision_analysis.get("success"):
            vision_data = vision_analysis.get("analysis", {})
            self._merge_analysis_data(combined, vision_data)
        
        if text_analysis and text_analysis.get("success"):
            text_data = text_analysis.get("analysis", {})
            self._merge_analysis_data(combined, text_data)
        
        # Enhance with Malaysian context
        combined = self._enhance_with_malaysian_context(combined, user_preferences)
        
        return combined
    
    def _merge_analysis_data(self, combined: Dict, source: Dict):
        """Merge analysis data from different sources"""
        # Merge identified foods
        if "identified_foods" in source:
            combined["identified_foods"].extend(source["identified_foods"])
        
        # Merge ingredients
        if "ingredients" in source:
            combined["ingredients"].extend(source["ingredients"])
        
        # Merge cooking methods
        if "cooking_methods" in source:
            combined["cooking_methods"].extend(source["cooking_methods"])
        
        # Merge cultural context
        if "cultural_context" in source:
            combined["cultural_context"].update(source["cultural_context"])
        
        # Update meal type if more specific
        if "meal_type" in source and source["meal_type"] != "unknown":
            combined["meal_type"] = source["meal_type"]
        
        # Update regional origin if specified
        if "regional_origin" in source and source["regional_origin"] != "unknown":
            combined["regional_origin"] = source["regional_origin"]
    
    def _enhance_with_malaysian_context(
        self, 
        analysis: Dict, 
        user_preferences: Optional[Dict]
    ) -> Dict[str, Any]:
        """Enhance analysis with Malaysian cultural context"""
        # Remove duplicates
        analysis["identified_foods"] = list(set(analysis["identified_foods"]))
        analysis["ingredients"] = list(set(analysis["ingredients"]))
        analysis["cooking_methods"] = list(set(analysis["cooking_methods"]))
        
        # Add Malaysian ingredient mappings
        mapped_ingredients = []
        for ingredient in analysis["ingredients"]:
            mapped_name = self._map_malaysian_ingredient(ingredient)
            if mapped_name != ingredient:
                mapped_ingredients.append({
                    "original": ingredient,
                    "mapped": mapped_name,
                    "type": "malaysian_mapping"
                })
        
        if mapped_ingredients:
            analysis["malaysian_ingredient_mappings"] = mapped_ingredients
        
        # Add regional context
        for food in analysis["identified_foods"]:
            regional_info = self._get_regional_context(food)
            if regional_info:
                analysis.setdefault("regional_context", {})[food] = regional_info
        
        # Add festive context
        festive_context = self._get_festive_context(analysis["identified_foods"])
        if festive_context:
            analysis["festive_context"] = festive_context
        
        # Add health insights with Malaysian perspective
        analysis["malaysian_health_insights"] = self._get_malaysian_health_insights(
            analysis, user_preferences
        )
        
        return analysis
    
    def _map_malaysian_ingredient(self, ingredient: str) -> str:
        """Map ingredient to Malaysian name"""
        ingredient_lower = ingredient.lower()
        mappings = self.malaysian_context["ingredients"]["local_names"]
        
        # Check reverse mapping (English to Malay)
        for malay_name, english_name in mappings.items():
            if ingredient_lower == english_name:
                return malay_name
        
        return ingredient
    
    def _get_regional_context(self, food_name: str) -> Optional[Dict]:
        """Get regional context for Malaysian dishes"""
        food_lower = food_name.lower()
        
        for region, dishes in self.malaysian_context["ingredients"]["regional_specialties"].items():
            if any(dish.lower() in food_lower or food_lower in dish.lower() 
                   for dish in dishes):
                return {
                    "region": region,
                    "specialty_dishes": dishes,
                    "cultural_notes": f"{region.title()} regional specialty"
                }
        
        return None
    
    def _get_festive_context(self, foods: List[str]) -> Optional[Dict]:
        """Get festive context for identified foods"""
        festive_foods = self.malaysian_context["ingredients"]["festive_foods"]
        festive_associations = {}
        
        for festival, festival_foods in festive_foods.items():
            matching_foods = [
                food for food in foods 
                if any(fest_food.lower() in food.lower() for fest_food in festival_foods)
            ]
            if matching_foods:
                festive_associations[festival] = matching_foods
        
        return festive_associations if festive_associations else None
    
    def _get_malaysian_health_insights(
        self, 
        analysis: Dict, 
        user_preferences: Optional[Dict]
    ) -> Dict[str, Any]:
        """Get health insights with Malaysian perspective"""
        insights = {
            "traditional_wisdom": [],
            "modern_nutrition": [],
            "cultural_considerations": [],
            "recommendations": []
        }
        
        # Traditional wisdom based on ingredients
        for ingredient in analysis["ingredients"]:
            traditional_benefits = self._get_traditional_benefits(ingredient)
            if traditional_benefits:
                insights["traditional_wisdom"].extend(traditional_benefits)
        
        # Modern nutrition insights
        if "cooking_methods" in analysis:
            for method in analysis["cooking_methods"]:
                nutrition_impact = self._get_cooking_method_nutrition_impact(method)
                if nutrition_impact:
                    insights["modern_nutrition"].append(nutrition_impact)
        
        # Cultural considerations
        if user_preferences:
            if user_preferences.get("halal_required"):
                insights["cultural_considerations"].append(
                    "Verify halal certification for processed ingredients"
                )
            
            if user_preferences.get("spice_tolerance") == "low":
                insights["cultural_considerations"].append(
                    "Request mild (kurang pedas) preparation when ordering"
                )
        
        # Malaysian-specific recommendations
        insights["recommendations"] = self._generate_malaysian_recommendations(analysis)
        
        return insights
    
    def _get_traditional_benefits(self, ingredient: str) -> List[str]:
        """Get traditional health benefits for Malaysian ingredients"""
        traditional_benefits = {
            "sambal": ["Rich in capsaicin for metabolism", "Contains antioxidants from chilies"],
            "belacan": ["Source of umami flavor reducing salt need", "Contains B vitamins"],
            "tempeh": ["High protein fermented food", "Contains probiotics for gut health"],
            "kangkung": ["Rich in iron and vitamin A", "Traditional blood builder"],
            "petai": ["Natural antioxidant properties", "Traditional medicinal uses"],
            "lemongrass": ["Anti-inflammatory properties", "Aids digestion"],
            "galangal": ["Antibacterial properties", "Supports immune system"],
            "turmeric": ["Powerful anti-inflammatory", "Liver support properties"],
            "coconut_milk": ["Healthy medium-chain triglycerides", "Energy providing fats"]
        }
        
        return traditional_benefits.get(ingredient.lower(), [])
    
    def _get_cooking_method_nutrition_impact(self, method: str) -> Optional[str]:
        """Get nutrition impact of cooking methods"""
        impacts = {
            "grilling over charcoal": "Adds smoky antioxidants, reduces fat content",
            "steaming in banana leaves": "Preserves nutrients, adds subtle aroma",
            "wok hei technique": "Quick cooking preserves nutrients, minimal oil needed",
            "banana leaf wrapping": "Natural preservative, adds phytonutrients",
            "bamboo cooking": "Retains moisture, adds earthy flavors"
        }
        
        return impacts.get(method.lower())
    
    def _generate_malaysian_recommendations(self, analysis: Dict) -> List[str]:
        """Generate Malaysian-specific recommendations"""
        recommendations = []
        
        # Balance recommendations
        if "rice" in [food.lower() for food in analysis["identified_foods"]]:
            recommendations.append("Add ulam (local herbs) for fiber and vitamins")
        
        # Spice level recommendations
        spicy_ingredients = ["sambal", "chili", "cili padi"]
        if any(ing.lower() in [food.lower() for food in analysis["ingredients"]] 
               for ing in spicy_ingredients):
            recommendations.append("Balance with cooling cucumber or yogurt")
        
        # Cooking method recommendations
        if "fried" in [method.lower() for method in analysis.get("cooking_methods", [])]:
            recommendations.append("Consider grilled or steamed alternatives for lower fat")
        
        return recommendations
    
    async def analyze_food_mood_connection(
        self, 
        current_mood: str,
        food_preferences: Optional[List[str]] = None,
        dietary_restrictions: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Analyze connection between mood and food preferences
        
        Args:
            current_mood: User's current emotional state
            food_preferences: List of preferred foods
            dietary_restrictions: List of dietary restrictions
            
        Returns:
            Mood-food analysis with Malaysian recommendations
        """
        try:
            # Get emotion mapping
            mood_data = self.emotion_food_mapping.get(current_mood.lower(), {})
            
            if not mood_data:
                return {
                    "success": False,
                    "error": f"No mood data available for: {current_mood}"
                }
            
            # Build mood analysis prompt
            mood_prompt = f"""
            MOOD-FOOD ANALYSIS FOR MALAYSIAN CUISINE:
            
            Current Mood: {current_mood}
            Food Preferences: {food_preferences or []}
            Dietary Restrictions: {dietary_restrictions or []}
            
            EMOTIONAL NUTRITION GUIDELINES:
            {json.dumps(mood_data, indent=2)}
            
            MALAYSIAN CUISINE CONSIDERATIONS:
            - Cultural comfort foods for emotional states
            - Traditional mood-lifting ingredients
            - Halal requirements for Muslim users
            - Regional comfort food variations
            
            Provide recommendations for:
            1. Suitable Malaysian dishes for current mood
            2. Ingredients to seek or avoid
            3. Preparation methods for emotional comfort
            4. Cultural food practices for mood support
            
            Return analysis in JSON format.
            """
            
            message = HumanMessage(content=mood_prompt)
            response = await self.text_model.ainvoke([message])
            response_text = response.content
            
            # Parse response
            try:
                if response_text.startswith("```json"):
                    response_text = response_text[7:]
                if response_text.endswith("```"):
                    response_text = response_text[:-3]
                
                analysis = json.loads(response_text)
                
                # Get specific Malaysian dish recommendations
                dish_recommendations = await self._get_mood_appropriate_dishes(
                    current_mood, dietary_restrictions
                )
                
                return {
                    "success": True,
                    "current_mood": current_mood,
                    "mood_analysis": analysis,
                    "malaysian_recommendations": dish_recommendations,
                    "emotion_food_mapping": mood_data,
                    "timestamp": datetime.now().isoformat()
                }
                
            except json.JSONDecodeError:
                return {
                    "success": False,
                    "error": "Failed to parse mood analysis response",
                    "raw_response": response_text
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Mood-food analysis failed: {str(e)}"
            }
    
    async def _get_mood_appropriate_dishes(
        self, 
        mood: str, 
        dietary_restrictions: Optional[List[str]]
    ) -> List[Dict[str, Any]]:
        """Get Malaysian dishes appropriate for current mood"""
        mood_data = self.emotion_food_mapping.get(mood.lower(), {})
        preferred_dishes = mood_data.get("malaysian_dishes", [])
        
        dish_analyses = []
        for dish in preferred_dishes:
            # Get nutrition data
            nutrition_result = await dual_api_service.analyze_nutrition(dish)
            
            dish_info = {
                "name": dish,
                "mood_suitability": mood,
                "nutrition": nutrition_result.get("data") if nutrition_result.get("success") else None,
                "cultural_context": self._get_dish_cultural_context(dish),
                "preparation_suggestions": self._get_mood_preparation_suggestions(dish, mood)
            }
            
            dish_analyses.append(dish_info)
        
        return dish_analyses
    
    def _get_dish_cultural_context(self, dish: str) -> Dict[str, Any]:
        """Get cultural context for Malaysian dishes"""
        context = {
            "meal_timing": "flexible",
            "cultural_significance": "everyday_comfort",
            "regional_popularity": "nationwide"
        }
        
        # Specific dish contexts
        dish_contexts = {
            "nasi lemak": {
                "meal_timing": "breakfast",
                "cultural_significance": "national_dish",
                "regional_popularity": "nationwide"
            },
            "char kway teow": {
                "meal_timing": "lunch_dinner",
                "cultural_significance": "street_food_culture",
                "regional_popularity": "penang_specialty"
            },
            "rendang": {
                "meal_timing": "festive_main",
                "cultural_significance": "hari_raya_tradition",
                "regional_popularity": "nationwide"
            },
            "cendol": {
                "meal_timing": "dessert_snack",
                "cultural_significance": "street_food_culture",
                "regional_popularity": "nationwide"
            }
        }
        
        return dish_contexts.get(dish.lower(), context)
    
    def _get_mood_preparation_suggestions(self, dish: str, mood: str) -> List[str]:
        """Get preparation suggestions based on mood"""
        suggestions = []
        
        mood_suggestions = {
            "happy": ["Share with family", "Festive presentation", "Add colorful garnishes"],
            "sad": ["Comfort temperature", "Familiar preparation", "Extra care in cooking"],
            "stressed": ["Simple preparation", "Meditative cooking process", "Aromatic ingredients"],
            "energetic": ["Quick preparation", "Energy-boosting garnishes", "Spice enhancement"],
            "angry": ["Cooling preparation", "Calming aromatics", "Mild spice levels"],
            "anxious": ["Routine preparation", "Comforting techniques", "Familiar flavors"]
        }
        
        return mood_suggestions.get(mood.lower(), ["Standard preparation"])
    
    async def _get_nutritional_analysis(self, foods: List[str]) -> Dict[str, Any]:
        """Get nutritional analysis for identified foods"""
        nutrition_tool = get_nutrition_tool("ingredient_analysis")
        
        if nutrition_tool:
            result = await nutrition_tool._arun(foods, combine_nutrition=True)
            return result if result.get("success") else {}
        
        return {}

# Create singleton instance
gemini_malaysian_integration = GeminiMalaysianIntegration()