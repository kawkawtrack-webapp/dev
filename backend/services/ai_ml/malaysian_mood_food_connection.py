"""
Malaysian Mood-Food Connection Service
Advanced mood-food analysis with Malaysian cultural context and medical safety
Optimized for Malaysian cuisine with traditional mood-food associations
"""

import os
import json
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser

from ..nutrition.malaysian_food_database import malaysian_food_db
from ..nutrition.dual_api_service import dual_api_service
from .gemini_malaysian_integration import gemini_malaysian_integration

class MalaysianMoodFoodConnection:
    """
    Advanced Malaysian mood-food connection analyzer with cultural context and medical safety
    Specialized in Malaysian cuisine mood-food associations and traditional remedies
    """
    
    def __init__(self):
        """Initialize Malaysian mood-food connection analyzer"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Initialize text model for mood analysis
        self.text_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.4,  # Balanced temperature for consistent mood analysis
            top_p=0.8,
            top_k=40,
            max_output_tokens=4096
        )
        
        self.output_parser = StrOutputParser()
        
        # Malaysian mood-food mapping with cultural context
        self.malaysian_mood_food_mapping = self._load_malaysian_mood_food_mapping()
        
        # Traditional Malaysian mood remedies
        self.traditional_mood_remedies = self._load_traditional_mood_remedies()
        
        # Malaysian cultural eating practices for mood support
        self.cultural_eating_practices = self._load_cultural_eating_practices()
    
    def _load_malaysian_mood_food_mapping(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian mood-food mapping with cultural context"""
        return {
            "happy": {
                "food_preferences": ["sweet_foods", "festive_dishes", "colorful_meals", "social_foods"],
                "malaysian_dishes": [
                    "kuih_muih", "cendol", "ais_kacang", "teh_tarik",
                    "kuih_lapis", "bubur_caca", "kek_lapis", "puding",
                    "manggis", "durian", "rambutan", "langsat"
                ],
                "nutritional_focus": ["moderate_calories", "comfort_foods", "social_foods"],
                "avoid": ["heavy_spicy", "bitter_tastes", "excessive_oil"],
                "cultural_context": "Celebratory foods for happy occasions",
                "traditional_pairings": ["family_style_dining", "festive_gatherings"]
            },
            "sad": {
                "food_preferences": ["comfort_foods", "warm_meals", "familiar_dishes", "nurturing_foods"],
                "malaysian_dishes": [
                    "congee", "chicken_soup", "nasi_lemak_mild", "milo_tongkat_ali",
                    "bubur_pulut_hitam", "kaya_toast", "soft_boiled_eggs",
                    "warm_soups", "herbal_tea", "oatmeal", "porridge"
                ],
                "nutritional_focus": ["warm_ingredients", "protein_rich", "complex_carbs", "comfort_fats"],
                "avoid": ["overly_spicy", "new_exotic_foods", "cold_foods"],
                "cultural_context": "Comfort foods for emotional support",
                "traditional_pairings": ["warm_beverages", "gentle_spices", "family_care"]
            },
            "stressed": {
                "food_preferences": ["calming_foods", "herbal_ingredients", "light_meals", "stress_reducing"],
                "malaysian_dishes": [
                    "barley_drink", "ginger_tea", "chamomile_tea", "clear_soup",
                    "steamed_fish", "tomyam", "ulam", "sayur_lodeh",
                    "misai_kuning", "herbal_rice", "cooling_herbs_drink"
                ],
                "nutritional_focus": ["b_vitamins", "magnesium", "omega_3", "low_caffeine"],
                "avoid": ["high_caffeine", "excessive_sugar", "heavy_fats", "spicy_overload"],
                "cultural_context": "Traditional remedies for stress relief",
                "traditional_pairings": ["calming_beverages", "meditation_eating", "mindful_consumption"]
            },
            "energetic": {
                "food_preferences": ["protein_rich", "complex_carbs", "natural_energy", "sustained_release"],
                "malaysian_dishes": [
                    "nasi_lemak", "mee_goreng_mamak", "roti_canai", "satay",
                    "kaya_toast", "half_boiled_eggs", "banana", "dates",
                    "protein_shakes", "energy_drinks", "nutrient_dense_snacks"
                ],
                "nutritional_focus": ["sustained_energy", "protein_complex", "fiber_rich", "healthy_fats"],
                "avoid": ["heavy_fats", "excessive_sugar", "energy_crashes"],
                "cultural_context": "Energy foods for active lifestyle",
                "traditional_pairings": ["balanced_meals", "pre_workout_snacks", "hydration"]
            },
            "angry": {
                "food_preferences": ["cooling_foods", "soothing_ingredients", "stress_reducing", "grounding_foods"],
                "malaysian_dishes": [
                    "cooling_herbs_drink", "cucumber_soup", "mint_tea", "barley_cool",
                    "sayur_bening", "clear_soups", "cooling_fruits", "yogurt_drink",
                    "air_jeruk", "cooling_desserts", "bland_foods", "tempeh"
                ],
                "nutritional_focus": ["antioxidants", "magnesium", "b_vitamins", "hydration"],
                "avoid": ["spicy_foods", "heating_ingredients", "caffeine", "alcohol"],
                "cultural_context": "Cooling foods for emotional balance",
                "traditional_pairings": ["calming_beverages", "meditative_eating", "stress_relief"]
            },
            "anxious": {
                "food_preferences": ["grounding_foods", "routine_meals", "familiar_tastes", "stabilizing_foods"],
                "malaysian_dishes": [
                    "plain_rice", "simple_vegetables", "warm_soups", "oatmeal",
                    "congee", "steamed_fish", "boiled_eggs", "herbal_tea",
                    "familiar_home_cooked_meals", "regular_meal_times", "comfort_routines"
                ],
                "nutritional_focus": ["stable_blood_sugar", "magnesium", "tryptophan", "complex_carbs"],
                "avoid": ["excessive_caffeine", "sugar_spikes", "unfamiliar_foods", "irregular_meals"],
                "cultural_context": "Familiar foods for security and comfort",
                "traditional_pairings": ["routine_eating", "family_meals", "comfort_beverages"]
            },
            "tired": {
                "food_preferences": ["energy_boosting", "iron_rich", "vitamin_c", "protein_rich"],
                "malaysian_dishes": [
                    "liver_and_gizzards", "spinach_soup", "iron_rich_foods", "dates",
                    "red_meat", "organ_meats", "blood_building_foods", "energy_drinks",
                    "traditional_tonics", "nutrient_dense_meals", "protein_snacks"
                ],
                "nutritional_focus": ["iron", "vitamin_c", "b_vitamins", "protein", "energy"],
                "avoid": ["heavy_fats", "excessive_fiber", "low_nutrient_density"],
                "cultural_context": "Nutrient-dense foods for fatigue relief",
                "traditional_pairings": ["vitamin_c_fruits", "iron_rich_combinations", "energy_boosters"]
            },
            "focused": {
                "food_preferences": ["brain_foods", "omega_3", "antioxidants", "moderate_caffeine"],
                "malaysian_dishes": [
                    "fish_curry", "walnuts", "blueberries", "green_tea",
                    "oily_fish", "nuts_seeds", "leafy_greens", "complex_carbs",
                    "brain_boosting_foods", "moderate_coffee", "dark_chocolate"
                ],
                "nutritional_focus": ["omega_3", "antioxidants", "b_vitamins", "moderate_stimulants"],
                "avoid": ["heavy_fats", "excessive_sugar", "simple_carbs", "energy_crashes"],
                "cultural_context": "Brain foods for mental clarity",
                "traditional_pairings": ["balanced_meals", "focus_enhancing_pairings", "moderate_stimulants"]
            }
        }
    
    def _load_traditional_mood_remedies(self) -> Dict[str, Dict[str, Any]]:
        """Load traditional Malaysian mood remedies with cultural context"""
        return {
            "happy": {
                "traditional_remedies": [
                    "sharing_food_with_loved_ones", "festive_gatherings", "community_celebrations",
                    "colorful_food_presentation", "sweet_treats_in_moderation"
                ],
                "cultural_practices": [
                    "open_house_visiting", "potluck_participation", "festival_volunteering",
                    "cooking_traditional_dishes_together", "sharing_recipes"
                ],
                "herbal_supplements": [
                    "passion_flower_tea", "lemongrass_tea", "ginger_honey",
                    "traditional_herbal_blends", "mood_lifting_aromatics"
                ]
            },
            "sad": {
                "traditional_remedies": [
                    "warm_herbal_drinks", "comfort_food_sharing", "family_meal_together",
                    "gentle_massage", "aromatherapy_with_local_scents",
                    "traditional_storytelling", "community_support_gathering"
                ],
                "cultural_practices": [
                    "seeking_family_support", "participating_in_community_meals",
                    "traditional_comfort_food_preparation", "sharing_cooking_responsibilities",
                    "visiting_elders_for_wisdom", "participating_in_religious_gatherings"
                ],
                "herbal_supplements": [
                    "st_johns_wort_tea", "chamomile_blend", "passionflower_tincture",
                    "traditional_calmative_herbs", "mood_stabilizing_tea_blends"
                ]
            },
            "stressed": {
                "traditional_remedies": [
                    "meditation_with_local_herbs", "traditional_breathing_exercises",
                    "nature_walks_in_local_parks", "traditional_massage_techniques",
                    "community_support_circles", "sharing_stress_coping_strategies"
                ],
                "cultural_practices": [
                    "seeking_traditional_healers", "participating_in_temple_activities",
                    "traditional_meditation_practices", "community_stress_management_workshops",
                    "sharing_burden_with_trusted_community_members"
                ],
                "herbal_supplements": [
                    "kava_kava_drink", "ashwagandha_root_tea", "traditional_calmative_blends",
                    "adaptogenic_herbs", "stress_relief_traditional_formulas"
                ]
            },
            "energetic": {
                "traditional_remedies": [
                    "traditional_dance", "community_sports", "outdoor_activities",
                    "group_exercise_sessions", "traditional_energy_rituals"
                ],
                "cultural_practices": [
                    "morning_traditional_exercises", "community_sports_participation",
                    "traditional_energy_building_foods", "group_motivation_activities",
                    "celebrating_achievements_community_style"
                ],
                "herbal_supplements": [
                    "ginseng_tea", "tongkat_ali_coffee", "traditional_energy_blends",
                    "guarana_energy_drinks", "natural_stimulant_herbs"
                ]
            },
            "angry": {
                "traditional_remedies": [
                    "cooling_herbal_baths", "traditional_conflict_resolution",
                    "nature_reflection", "community_mediation_practices",
                    "stress_release_physical_activities", "traditional_counseling"
                ],
                "cultural_practices": [
                    "seeking_elder_mediation", "participating_in_community_conflict_resolution",
                    "traditional_anger_management_techniques", "community_peace_building_activities",
                    "sharing_responsibilities_for_emotional_balance"
                ],
                "herbal_supplements": [
                    "cooling_herbal_tea", "passionflower_supplement", "traditional_calmatives",
                    "mood_stabilizing_herbs", "stress_relief_traditional_formulas"
                ]
            },
            "anxious": {
                "traditional_remedies": [
                    "grounding_meditation", "routine_building", "traditional_breathing",
                    "community_support_participation", "familiar_environment_maintenance"
                ],
                "cultural_practices": [
                    "establishing_daily_routines", "seeking_family_stability",
                    "participating_in_traditional_ceremonies", "community_routine_support",
                    "maintaining_familiar_surroundings", "building_trusted_relationships"
                ],
                "herbal_supplements": [
                    "valerian_root_tea", "traditional_calmative_blends",
                    "grounding_herbal_supplements", "routine_supporting_herbs"
                ]
            },
            "tired": {
                "traditional_remedies": [
                    "traditional_nutrient_therapy", "restorative_sleep_practices",
                    "energy_building_community_activities", "traditional_food_combinations"
                ],
                "cultural_practices": [
                    "seeking_traditional_nutritionists", "participating_in_energy_building_activities",
                    "traditional_food_preparation_methods", "community_energy_sharing_practices",
                    "following_traditional_dietary_wisdom"
                ],
                "herbal_supplements": [
                    "traditional_tonics", "nutrient_dense_herbs", "energy_building_supplements",
                    "traditional_vitamin_combinations", "mineral_rich_herbs"
                ]
            },
            "focused": {
                "traditional_remedies": [
                    "traditional_concentration_techniques", "brain_food_preparation",
                    "meditation_with_local_herbs", "community_learning_circles"
                ],
                "cultural_practices": [
                    "seeking_traditional_knowledge", "participating_in_study_groups",
                    "traditional_memory_enhancement_practices", "community_knowledge_sharing",
                    "following_traditional_learning_methods"
                ],
                "herbal_supplements": [
                    "brain_boosting_herbs", "traditional_concentration_blends",
                    "memory_enhancing_herbs", "focus_supporting_supplements"
                ]
            }
        }
    
    def _load_cultural_eating_practices(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian cultural eating practices for mood support"""
        return {
            "communal_eating": {
                "description": "Sharing meals with family and community",
                "mood_benefits": ["social_connection", "emotional_support", "cultural_belonging"],
                "malaysian_context": "Traditional practice of eating together from shared dishes",
                "practical_implementation": "Use smaller serving plates for variety, serve dishes family-style"
            },
            "right_hand_eating": {
                "description": "Traditional practice of eating with right hand",
                "mood_benefits": ["mindfulness", "cultural_respect", "intentional_eating"],
                "malaysian_context": "Islamic cultural practice with health benefits",
                "practical_implementation": "Focus on food appreciation, eat slowly and mindfully"
            },
            "seasonal_eating": {
                "description": "Following traditional seasonal eating patterns",
                "mood_benefits": ["natural_rhythm", "environmental_harmony", "nutritional_diversity"],
                "malaysian_context": "Traditional practice aligned with monsoon and dry seasons",
                "practical_implementation": "Embrace seasonal local produce, follow traditional food calendars"
            },
            "festive_eating": {
                "description": "Participating in traditional festive meals",
                "mood_benefits": ["celebration", "community_bonding", "cultural_preservation"],
                "malaysian_context": "Traditional practice during Hari Raya, Chinese New Year, Deepavali",
                "practical_implementation": "Prepare traditional festive dishes, participate in community celebrations"
            },
            "mindful_eating": {
                "description": "Practicing mindful eating with traditional wisdom",
                "mood_benefits": ["stress_reduction", "appreciation", "digestive_health"],
                "malaysian_context": "Traditional practice of gratitude and mindful consumption",
                "practical_implementation": "Express gratitude before meals, chew thoroughly, eat slowly"
            }
        }
    
    async def analyze_malaysian_mood_food_connection(
        self,
        current_mood: str,
        food_preferences: Optional[List[str]] = None,
        dietary_restrictions: Optional[List[str]] = None,
        user_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze Malaysian mood-food connection with cultural context and medical safety
        
        Args:
            current_mood: User's current emotional state
            food_preferences: List of preferred Malaysian foods
            dietary_restrictions: List of dietary restrictions (halal, vegetarian, etc.)
            user_context: Additional user context for personalization
            
        Returns:
            Comprehensive mood-food analysis with Malaysian cultural context
        """
        try:
            # Get mood data
            mood_data = self.malaysian_mood_food_mapping.get(current_mood.lower(), {})
            
            if not mood_data:
                return {
                    "success": False,
                    "error": f"No mood data available for: {current_mood}",
                    "suggested_moods": list(self.malaysian_mood_food_mapping.keys())
                }
            
            # Build Malaysian mood analysis prompt
            mood_prompt = self._build_malaysian_mood_prompt(
                current_mood, food_preferences, dietary_restrictions, user_context
            )
            
            # Generate mood analysis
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
            except json.JSONDecodeError:
                analysis = {
                    "error": "Failed to parse mood analysis response",
                    "raw_response": response_text
                }
            
            # Get Malaysian food recommendations
            food_recommendations = await self._get_malaysian_mood_food_recommendations(
                current_mood, food_preferences, dietary_restrictions
            )
            
            # Add traditional remedies
            traditional_remedies = self.traditional_mood_remedies.get(current_mood.lower(), {})
            
            # Add cultural eating practices
            cultural_practices = self._get_mood_appropriate_cultural_practices(
                current_mood
            )
            
            # Add nutritional analysis
            nutritional_analysis = await self._analyze_mood_recommendations_nutrition(
                food_recommendations
            )
            
            # Add practical suggestions
            practical_suggestions = self._generate_malaysian_mood_food_suggestions(
                current_mood, food_recommendations, user_context
            )
            
            return {
                "success": True,
                "current_mood": current_mood,
                "mood_analysis": analysis,
                "malaysian_recommendations": food_recommendations,
                "traditional_remedies": traditional_remedies,
                "cultural_practices": cultural_practices,
                "nutritional_analysis": nutritional_analysis,
                "practical_suggestions": practical_suggestions,
                "medical_disclaimer": self._get_medical_disclaimer(),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian mood-food analysis failed: {str(e)}",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    def _build_malaysian_mood_prompt(
        self,
        current_mood: str,
        food_preferences: Optional[List[str]],
        dietary_restrictions: Optional[List[str]],
        user_context: Optional[Dict]
    ) -> str:
        """Build Malaysian mood analysis prompt"""
        base_prompt = f"""
        🇲🇾 MALAYSIAN MOOD-FOOD CONNECTION ANALYSIS 🇲🇾
        
        CURRENT MOOD: {current_mood}
        FOOD PREFERENCES: {food_preferences or []}
        DIETARY RESTRICTIONS: {dietary_restrictions or []}
        USER CONTEXT: {json.dumps(user_context, indent=2) if user_context else "None"}
        
        MALAYSIAN MOOD-FOOD MAPPING:
        {json.dumps(self.malaysian_mood_food_mapping.get(current_mood.lower(), {}), indent=2)}
        
        ANALYSIS REQUIREMENTS:
        1. MOOD ASSESSMENT:
           - Analyze current emotional state and nutritional needs
           - Consider Malaysian cultural context for mood expression
           - Identify traditional mood remedies and practices
           - Note seasonal and environmental factors affecting mood
        
        2. MALAYSIAN FOOD RECOMMENDATIONS:
           - Recommend appropriate Malaysian dishes for current mood
           - Consider regional specialties and traditional comfort foods
           - Account for dietary restrictions (halal, vegetarian)
           - Include traditional preparation methods and cultural pairings
        
        3. CULTURAL EATING PRACTICES:
           - Suggest traditional Malaysian eating practices for mood support
           - Include communal eating and right-hand eating traditions
           - Consider seasonal eating patterns and festive practices
           - Provide mindful eating techniques with cultural context
        
        4. NUTRITIONAL INSIGHTS:
           - Analyze nutritional profile of recommendations
           - Consider traditional Malaysian nutritional wisdom
           - Note mood-appropriate nutrient combinations
           - Identify potential deficiencies and excesses
        
        5. PRACTICAL IMPLEMENTATION:
           - Provide culturally appropriate preparation suggestions
           - Include portion control guidance for Malaysian dishes
           - Suggest ingredient alternatives based on local availability
           - Consider practical implementation for Malaysian households
        
        MEDICAL RESPONSIBILITY:
        - NEVER provide medical diagnoses or treatments
        - ALWAYS include medical disclaimer for health concerns
        - Focus exclusively on nutritional and mood aspects
        - Refer to healthcare professionals for medical issues
        - Identify potential allergens and dietary conflicts
        
        Provide comprehensive analysis in JSON format.
        """
        
        return base_prompt
    
    def _get_medical_disclaimer(self) -> str:
        """Get standardized medical disclaimer"""
        return "⚕️ I am not qualified to provide medical advice. Please consult a healthcare professional for medical concerns, diagnoses, or treatment recommendations."
    
    async def _get_malaysian_mood_food_recommendations(
        self,
        current_mood: str,
        food_preferences: Optional[List[str]],
        dietary_restrictions: Optional[List[str]]
    ) -> List[Dict[str, Any]]:
        """Get Malaysian food recommendations for current mood"""
        mood_data = self.malaysian_mood_food_mapping.get(current_mood.lower(), {})
        preferred_dishes = mood_data.get("malaysian_dishes", [])
        
        recommendations = []
        for dish in preferred_dishes if preferred_dishes else preferred_dishes:
            # Get nutrition data
            nutrition_result = await dual_api_service.analyze_nutrition(dish)
            
            # Get Malaysian food database info
            db_info = malaysian_food_db.find_food(dish)
            
            recommendation = {
                "name": dish,
                "mood_suitability": current_mood,
                "nutrition": nutrition_result.get("data") if nutrition_result.get("success") else None,
                "cultural_context": self._get_dish_cultural_context(dish, db_info),
                "preparation_suggestions": self._get_mood_preparation_suggestions(dish, current_mood),
                "traditional_pairings": self._get_traditional_pairings(dish, db_info)
            }
            
            # Add database info if available
            if db_info:
                recommendation["db_info"] = {
                    "local_name": db_info.local_name,
                    "description": db_info.description,
                    "region": db_info.region,
                    "traditional_pairing": db_info.traditional_pairing,
                    "key_ingredients": db_info.key_ingredients,
                    "health_benefits": db_info.health_benefits,
                    "spice_level": db_info.spice_level.value,
                    "cooking_method": db_info.cooking_method.value
                }
            
            recommendations.append(recommendation)
        
        return recommendations
    
    def _get_dish_cultural_context(self, dish: str, db_info) -> Dict[str, Any]:
        """Get cultural context for Malaysian dish"""
        if not db_info:
            return {"cultural_significance": "unknown"}
        
        return {
            "cultural_significance": db_info.cultural_significance,
            "meal_timing": self._get_meal_timing(dish),
            "regional_popularity": db_info.region,
            "festive_suitability": self._get_festive_suitability(dish),
            "street_food_culture": self._get_street_food_context(dish)
        }
    
    def _get_meal_timing(self, dish: str) -> str:
        """Get appropriate meal timing for Malaysian dish"""
        meal_timing_map = {
            "nasi lemak": "breakfast",
            "roti canai": "breakfast",
            "char kway teow": "lunch_dinner",
            "laksa": "lunch_dinner",
            "mee goreng": "lunch_dinner",
            "nasi goreng": "lunch_dinner",
            "cendol": "dessert_snack",
            "kuih muih": "dessert_snack",
            "satay": "snack_dinner"
        }
        
        return meal_timing_map.get(dish.lower(), "flexible")
    
    def _get_festive_suitability(self, dish: str) -> List[str]:
        """Get festive suitability for Malaysian dish"""
        festive_map = {
            "nasi lemak": ["daily_meal", "hari_raya"],
            "rendang": ["hari_raya", "festive_occasions"],
            "ketupat": ["hari_raya"],
            "lemang": ["hari_raya"],
            "kuih raya": ["hari_raya", "festive_seasons"],
            "yee sang": ["chinese_new_year"],
            "nian gao": ["chinese_new_year"],
            "murukku": ["deepavali"],
            "ladoo": ["deepavali"],
            "payasam": ["deepavali"]
        }
        
        return festive_map.get(dish.lower(), [])
    
    def _get_street_food_context(self, dish: str) -> str:
        """Get street food culture context for Malaysian dish"""
        street_foods = [
            "char kway teow", "laksa", "mee goreng mamak", "rojak",
            "satay", "cendol", "ais kacang", "teh tarik"
        ]
        
        return "street_food_culture" if dish.lower() in street_foods else "home_food"
    
    def _get_mood_preparation_suggestions(self, dish: str, mood: str) -> List[str]:
        """Get mood-appropriate preparation suggestions"""
        suggestions = []
        
        if mood == "happy":
            suggestions.extend([
                f"Prepare {dish} with colorful presentation for festive mood",
                f"Share {dish} with loved ones for social connection",
                f"Add traditional garnishes to {dish} for celebration"
            ])
        elif mood == "sad":
            suggestions.extend([
                f"Prepare {dish} with extra care and comfort",
                f"Make {dish} slightly warmer for emotional support",
                f"Serve {dish} in familiar setting for security"
            ])
        elif mood == "stressed":
            suggestions.extend([
                f"Prepare {dish} with minimal stress and mindful attention",
                f"Use traditional calming techniques for {dish}",
                f"Create peaceful eating environment for {dish}"
            ])
        elif mood == "energetic":
            suggestions.extend([
                f"Prepare {dish} with energy-boosting techniques",
                f"Include protein-rich accompaniments with {dish}",
                f"Serve {dish} before activities for sustained energy"
            ])
        elif mood == "angry":
            suggestions.extend([
                f"Prepare {dish} with cooling and calming techniques",
                f"Use stress-reducing preparation methods for {dish}",
                f"Create peaceful environment for enjoying {dish}"
            ])
        elif mood == "anxious":
            suggestions.extend([
                f"Prepare {dish} with familiar, routine techniques",
                f"Follow traditional preparation methods for {dish}",
                f"Create secure, predictable environment for {dish}"
            ])
        
        return suggestions
    
    def _get_traditional_pairings(self, dish: str, db_info) -> List[str]:
        """Get traditional pairings for Malaysian dish"""
        if not db_info:
            return ["Traditional Malaysian accompaniments"]
        
        return db_info.traditional_pairing
    
    async def _analyze_mood_recommendations_nutrition(
        self,
        recommendations: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Analyze nutritional content of mood recommendations"""
        nutrition_summary = {
            "total_dishes": len(recommendations),
            "successful_analyses": 0,
            "combined_nutrition": {
                "calories": 0, "protein": 0, "carbs": 0, "fat": 0,
                "fiber": 0, "sugar": 0, "sodium": 0
            },
            "nutritional_highlights": [],
            "health_considerations": []
        }
        
        for rec in recommendations:
            nutrition = rec.get("nutrition")
            if nutrition and nutrition.get("success"):
                nutrition_summary["successful_analyses"] += 1
                
                # Add to combined nutrition
                nutr_data = nutrition.get("data", {})
                if "nutrition_per_100g" in nutr_data:
                    for nutrient in nutrition_summary["combined_nutrition"]:
                        if nutrient in nutr_data["nutrition_per_100g"]:
                            nutrition_summary["combined_nutrition"][nutrient] += nutr_data["nutrition_per_100g"][nutrient]
        
        # Calculate averages
        if nutrition_summary["successful_analyses"] > 0:
            for nutrient in nutrition_summary["combined_nutrition"]:
                nutrition_summary["combined_nutrition"][nutrient] /= nutrition_summary["successful_analyses"]
        
        # Add nutritional highlights
        nutrition_summary["nutritional_highlights"] = [
            "Balanced Malaysian meal options for mood support",
            "Traditional preparation methods preserve nutrients",
            "Local ingredients provide cultural and nutritional benefits"
        ]
        
        # Add health considerations
        nutrition_summary["health_considerations"] = [
            "Moderate portions recommended for traditional Malaysian dishes",
            "Balance rich dishes with vegetables and fruits",
            "Consider individual dietary restrictions and allergies"
        ]
        
        return nutrition_summary
    
    def _get_mood_appropriate_cultural_practices(self, mood: str) -> Dict[str, Any]:
        """Get mood-appropriate Malaysian cultural eating practices"""
        practices = {}
        
        for practice_name, practice_data in self.cultural_eating_practices.items():
            practices[practice_name] = practice_data
        
        # Add mood-specific recommendations
        if mood == "happy":
            practices["mood_specific"] = [
                "Participate in community celebrations and festivals",
                "Share traditional Malaysian dishes with others",
                "Practice gratitude during meals with cultural context"
            ]
        elif mood == "sad":
            practices["mood_specific"] = [
                "Seek comfort from traditional Malaysian family meals",
                "Participate in community support gatherings",
                "Practice mindful eating with traditional wisdom"
            ]
        elif mood == "stressed":
            practices["mood_specific"] = [
                "Practice traditional stress-relief techniques",
                "Participate in community meditation or prayer groups",
                "Follow traditional Malaysian relaxation practices"
            ]
        elif mood == "energetic":
            practices["mood_specific"] = [
                "Engage in traditional Malaysian community sports",
                "Practice energy-building traditional exercises",
                "Participate in community achievement celebrations"
            ]
        elif mood == "angry":
            practices["mood_specific"] = [
                "Practice traditional conflict resolution methods",
                "Participate in community peace-building activities",
                "Follow traditional Malaysian anger management practices"
            ]
        elif mood == "anxious":
            practices["mood_specific"] = [
                "Establish traditional Malaysian daily routines",
                "Participate in community stability practices",
                "Follow traditional Malaysian security-building practices"
            ]
        
        return practices
    
    def _generate_malaysian_mood_food_suggestions(
        self,
        current_mood: str,
        recommendations: List[Dict[str, Any]],
        user_context: Optional[Dict]
    ) -> List[str]:
        """Generate practical Malaysian mood-food suggestions"""
        suggestions = []
        
        # General mood-appropriate suggestions
        if current_mood == "happy":
            suggestions.extend([
                "Share happy Malaysian meals with family and friends",
                "Prepare festive Malaysian dishes for celebrations",
                "Enjoy colorful Malaysian kuih and desserts in moderation",
                "Practice gratitude during traditional Malaysian meals"
            ])
        elif current_mood == "sad":
            suggestions.extend([
                "Seek comfort from traditional Malaysian soups and porridge",
                "Prepare warm Malaysian dishes with extra care",
                "Enjoy familiar Malaysian childhood favorites for emotional support",
                "Connect with loved ones through traditional Malaysian meal sharing"
            ])
        elif current_mood == "stressed":
            suggestions.extend([
                "Choose calming Malaysian foods like barley drinks and herbal teas",
                "Prepare simple Malaysian dishes to reduce cooking stress",
                "Practice traditional Malaysian relaxation techniques before meals",
                "Enjoy cooling Malaysian desserts and fruits in moderation"
            ])
        elif current_mood == "energetic":
            suggestions.extend([
                "Include protein-rich Malaysian foods for sustained energy",
                "Choose complex carbohydrates with Malaysian staples",
                "Enjoy traditional Malaysian energy foods before activities",
                "Balance meals with Malaysian vegetables for optimal nutrition"
            ])
        elif current_mood == "angry":
            suggestions.extend([
                "Choose cooling Malaysian foods to balance emotions",
                "Avoid overly spicy Malaysian dishes that may increase agitation",
                "Practice mindful eating with traditional Malaysian techniques",
                "Enjoy soothing Malaysian drinks and herbal teas"
            ])
        elif current_mood == "anxious":
            suggestions.extend([
                "Stick to familiar Malaysian dishes for security",
                "Establish regular Malaysian meal times for stability",
                "Choose simple Malaysian preparations for predictability",
                "Practice traditional Malaysian grounding techniques"
            ])
        
        # User-specific suggestions
        if user_context:
            dietary_restrictions = user_context.get("dietary_restrictions", [])
            
            if "halal" in dietary_restrictions:
                suggestions.append("Ensure all Malaysian dishes follow halal preparation methods")
                suggestions.append("Choose certified halal Malaysian ingredients and products")
                suggestions.append("Avoid non-halal additives in Malaysian processed foods")
            
            if "vegetarian" in dietary_restrictions:
                suggestions.append("Explore traditional Malaysian vegetarian dishes like tempeh and tofu")
                suggestions.append("Include Malaysian legumes and vegetables for protein")
                suggestions.append("Choose Malaysian dishes with vegetable-based curries")
            
            if "low_sodium" in user_context.get("health_goals", []):
                suggestions.append("Request 'kurang masin' (less salty) for Malaysian dishes")
                suggestions.append("Choose fresh Malaysian herbs over processed sauces")
                suggestions.append("Enjoy naturally flavorful Malaysian dishes without excess salt")
            
            if "weight_loss" in user_context.get("health_goals", []):
                suggestions.append("Choose grilled or steamed Malaysian dishes over fried")
                suggestions.append("Control portions of high-calorie Malaysian foods like nasi lemak")
                suggestions.append("Balance rich Malaysian dishes with plenty of vegetables")
        
        # Cultural eating practice suggestions
        suggestions.extend([
            "Practice mindful eating with traditional Malaysian wisdom",
            "Enjoy Malaysian meals family-style for emotional support",
            "Express gratitude for traditional Malaysian food and culture",
            "Follow traditional Malaysian eating etiquette and practices"
        ])
        
        return suggestions

# Create singleton instance
malaysian_mood_food_connection = MalaysianMoodFoodConnection()