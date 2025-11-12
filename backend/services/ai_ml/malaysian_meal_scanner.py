"""
Malaysian Meal Scanner Service
Advanced meal scanning with Malaysian dish recognition, cultural context, and medical safety
Optimized for Malaysian cuisine with traditional preparation methods and local ingredients
"""

import os
import json
import re
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser

from ..nutrition.malaysian_food_database import malaysian_food_db
from ..nutrition.dual_api_service import dual_api_service
from .gemini_malaysian_integration import gemini_malaysian_integration

class MalaysianMealScanner:
    """
    Advanced Malaysian meal scanner with cultural context and medical safety
    Specialized in Malaysian cuisine recognition and nutritional analysis
    """
    
    def __init__(self):
        """Initialize Malaysian meal scanner with specialized models"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Initialize vision model for Malaysian dish recognition
        self.vision_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.2,  # Lower temperature for consistent recognition
            top_p=0.8,
            top_k=40,
            max_output_tokens=8192
        )
        
        self.output_parser = StrOutputParser()
        
        # Malaysian dish recognition patterns
        self.malaysian_dish_patterns = self._load_malaysian_dish_patterns()
        
        # Traditional preparation methods
        self.traditional_methods = self._load_traditional_preparation_methods()
        
        # Local ingredient mapping
        self.local_ingredients = self._load_local_ingredient_mapping()
        
        # Seasonal ingredient availability
        self.seasonal_ingredients = self._load_seasonal_ingredient_availability()
    
    def _load_malaysian_dish_patterns(self) -> Dict[str, List[str]]:
        """Load Malaysian dish recognition patterns"""
        return {
            "nasi_lemak": ["nasi lemak", "coconut rice", "lemak rice", "santan rice"],
            "char_kway_teow": ["char kway teow", "char koay teow", "fried flat noodles", "ckt"],
            "laksa": ["laksa", "curry laksa", "assam laksa", "sarawak laksa", "penang laksa"],
            "rendang": ["rendang", "dry curry", "beef rendang", "chicken rendang"],
            "satay": ["satay", "sate", "grilled skewers", "malay satay"],
            "roti_canai": ["roti canai", "roti prata", "indian flatbread", "mamak bread"],
            "mee_goreng": ["mee goreng", "fried noodles", "indomie mie goreng", "mamak mee"],
            "nasi_goreng": ["nasi goreng", "fried rice", "malay fried rice"],
            "curry_mee": ["curry mee", "curry noodles", "malay curry noodles"],
            "hokkien_mee": ["hokkien mee", "prawn noodles", "penang hokkien mee"],
            "assam_laksa": ["assam laksa", "tamarind laksa", "penang assam laksa"],
            "cendol": ["cendol", "chendol", "malaysian dessert", "coconut dessert"],
            "kuih_muih": ["kuih muih", "malaysian cakes", "traditional kuih", "nyonya kuih"],
            "rojak": ["rojak", "malaysian salad", "fruit rojak", "vegetable rojak"],
            "bak_kut_teh": ["bak kut teh", "pork rib tea", "herbal soup"],
            "nasi_kerabu": ["nasi kerabu", "blue rice", "kelantan rice", "herb rice"],
            "ayam_percik": ["ayam percik", "grilled chicken", "malay grilled chicken"],
            "ikan_bakar": ["ikan bakar", "grilled fish", "malay grilled fish"],
            "sambal": ["sambal", "chili sauce", "malay chili paste", "sambal belacan"]
        }
    
    def _load_traditional_preparation_methods(self) -> Dict[str, Dict[str, Any]]:
        """Load traditional Malaysian preparation methods with nutritional impact"""
        return {
            "wok_hei": {
                "description": "High-heat stir-frying creating smoky flavor",
                "nutritional_impact": "Preserves nutrients, minimal oil needed",
                "cultural_significance": "Chinese-Malaysian cooking technique",
                "health_considerations": "Low fat, high temperature preserves vitamins"
            },
            "santan_based": {
                "description": "Cooking with coconut milk base",
                "nutritional_impact": "Adds healthy fats, creamy texture",
                "cultural_significance": "Malay and Nyonya traditional method",
                "health_considerations": "High in saturated fats, use in moderation"
            },
            "grilling_charcoal": {
                "description": "Grilling over charcoal fire",
                "nutritional_impact": "Fat drips away, adds smoky antioxidants",
                "cultural_significance": "Traditional street food method",
                "health_considerations": "Lower fat content, potential carcinogens from charring"
            },
            "steaming_banana_leaf": {
                "description": "Steaming food wrapped in banana leaf",
                "nutritional_impact": "Preserves nutrients, adds phytonutrients",
                "cultural_significance": "Indigenous and traditional method",
                "health_considerations": "Low fat, retains water-soluble vitamins"
            },
            "bamboo_cooking": {
                "description": "Cooking in bamboo tubes over fire",
                "nutritional_impact": "Natural flavor infusion, moisture retention",
                "cultural_significance": "Sarawak and Sabah indigenous method",
                "health_considerations": "Low fat, natural flavor enhancement"
            },
            "assam_based": {
                "description": "Cooking with tamarind base for sour flavor",
                "nutritional_impact": "Adds antioxidants, aids digestion",
                "cultural_significance": "Nyonya and Malay traditional method",
                "health_considerations": "High in antioxidants, may be high in sodium"
            },
            "fermentation": {
                "description": "Fermenting ingredients like tempeh, tapai",
                "nutritional_impact": "Increases probiotics, enhances nutrient absorption",
                "cultural_significance": "Traditional preservation method",
                "health_considerations": "Rich in probiotics, supports gut health"
            }
        }
    
    def _load_local_ingredient_mapping(self) -> Dict[str, Dict[str, Any]]:
        """Load local ingredient mapping with nutritional and cultural context"""
        return {
            "sambal": {
                "english_names": ["chili sauce", "chili paste"],
                "nutritional_highlights": "Rich in capsaicin, vitamin C, antioxidants",
                "cultural_context": "Essential condiment in Malaysian cuisine",
                "health_benefits": "Boosts metabolism, anti-inflammatory properties",
                "variations": ["sambal belacan", "sambal ikan", "sambal udang"]
            },
            "belacan": {
                "english_names": ["shrimp paste", "fermented shrimp"],
                "nutritional_highlights": "High in protein, B vitamins, umami flavor",
                "cultural_context": "Traditional flavor enhancer in Malay cooking",
                "health_benefits": "Rich in protein, adds flavor without excess salt",
                "variations": ["belacan terung", "belacan ikan bilis"]
            },
            "tempeh": {
                "english_names": ["fermented soybean cake", "tempe"],
                "nutritional_highlights": "High in protein, probiotics, isoflavones",
                "cultural_context": "Indonesian-Malaysian vegetarian protein source",
                "health_benefits": "Supports gut health, plant-based protein",
                "variations": ["tempeh goreng", "tempeh bacem"]
            },
            "kangkung": {
                "english_names": ["water spinach", "water convolvulus"],
                "nutritional_highlights": "High in iron, vitamin A, vitamin K, fiber",
                "cultural_context": "Popular leafy green in Malaysian cuisine",
                "health_benefits": "Supports blood health, vision, digestion",
                "variations": ["kangkung belacan", "kangkung goreng"]
            },
            "petai": {
                "english_names": ["parkia speciosa", "bitter bean", "stink bean"],
                "nutritional_highlights": "High in fiber, protein, antioxidants",
                "cultural_context": "Controversial but traditional Malaysian ingredient",
                "health_benefits": "Natural antioxidant, supports digestion",
                "variations": ["petai goreng", "petai sambal"]
            },
            "santan": {
                "english_names": ["coconut milk", "coconut cream"],
                "nutritional_highlights": "High in medium-chain triglycerides, lauric acid",
                "cultural_context": "Base for many Malaysian dishes and desserts",
                "health_benefits": "Quick energy source, antimicrobial properties",
                "variations": ["santan pekat", "santan cair", "santan kelapa"]
            },
            "lemongrass": {
                "english_names": ["lemongrass", "serai"],
                "nutritional_highlights": "High in antioxidants, essential oils",
                "cultural_context": "Aromatic herb in Malaysian cooking",
                "health_benefits": "Anti-inflammatory, aids digestion, relieves stress",
                "variations": ["serai", "lemongrass stalk"]
            },
            "galangal": {
                "english_names": ["galangal", "blue ginger", "lengkuas"],
                "nutritional_highlights": "High in antioxidants, anti-inflammatory compounds",
                "cultural_context": "Aromatic rhizome in Malaysian cuisine",
                "health_benefits": "Supports immune system, anti-inflammatory",
                "variations": ["galangal merah", "galangal putih"]
            },
            "tamarind": {
                "english_names": ["tamarind", "asam jawa"],
                "nutritional_highlights": "High in tartaric acid, antioxidants, fiber",
                "cultural_context": "Souring agent in Malaysian and Nyonya cooking",
                "health_benefits": "Aids digestion, rich in antioxidants",
                "variations": ["asam gelugur", "asam keping"]
            }
        }
    
    def _load_seasonal_ingredient_availability(self) -> Dict[str, Dict[str, Any]]:
        """Load seasonal ingredient availability in Malaysian context"""
        return {
            "monsoon_season" : {  # November to March
                "months": ["November", "December", "January", "February", "March"],
                "abundant_ingredients": [
                    "kangkung", "ubi kayu", "kailan", "sawi", "bayam",
                    "cili", "bawang merah", "bawang putih", "halia",
                    "terung", "kacang panjang", "labu", "timun"
                ],
                "scarce_ingredients": [
                    "cendol ingredients", "certain tropical fruits",
                    "some imported vegetables"
                ],
                "nutritional_considerations": [
                    "High leafy green availability supports iron intake",
                    "Root vegetables provide energy during rainy season",
                    "Ample vitamin C sources from local produce"
                ]
            },
            "dry_season" : {  # April to October
                "months": ["April", "May", "June", "July", "August", "September", "October"],
                "abundant_ingredients": [
                    "durian", "manggis", "rambutan", "langsat", "duku",
                    "cempedak", "nangka", "jackfruit", "pineapple",
                    "mango", "papaya", "watermelon", "guava"
                ],
                "scarce_ingredients": [
                    "some leafy greens", "certain vegetables",
                    "cool weather crops"
                ],
                "nutritional_considerations": [
                    "Abundant tropical fruits provide vitamins and antioxidants",
                    "Natural fruit sugars provide energy in hot weather",
                    "High fiber content supports digestion in dry season"
                ]
            },
            "festive_season" : {  # Major festival periods
                "hari_raya": {
                    "months": ["May", "June", "July"],
                    "special_ingredients": [
                        "rendang ingredients", "ketupat", "lemang",
                        "glutinous rice", "coconut milk", "spices"
                    ],
                    "nutritional_considerations": [
                        "High protein dishes for celebrations",
                        "Rich coconut milk dishes (moderate consumption)",
                        "Balanced festive meals with vegetables"
                    ]
                },
                "chinese_new_year": {
                    "months": ["January", "February"],
                    "special_ingredients": [
                        "yee sang ingredients", "nian gao", "mandarin oranges",
                        "pomelo", "dried meats", "seafood"
                    ],
                    "nutritional_considerations": [
                        "Symbolic foods for prosperity",
                        "Balance between yin and yang foods",
                        "Moderate high-salt preserved foods"
                    ]
                },
                "deepavali": {
                    "months": ["October", "November"],
                    "special_ingredients": [
                        "murukku", "ladoo", "payasam", "ghee",
                        "legumes", "rice flour", "jaggery"
                    ],
                    "nutritional_considerations": [
                        "Plant-based protein sources",
                        "Natural sweeteners over refined sugar",
                        "Spice blends with digestive benefits"
                    ]
                }
            }
        }
    
    async def scan_malaysian_meal_with_medical_safety(
        self,
        image_data: Optional[bytes] = None,
        text_query: Optional[str] = None,
        user_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Scan Malaysian meal with comprehensive analysis and medical safety
        
        Args:
            image_data: Optional image bytes for vision analysis
            text_query: Optional text description of meal
            user_context: User dietary preferences, restrictions, and health context
            
        Returns:
            Comprehensive meal scan with Malaysian cultural context and medical safeguards
        """
        try:
            # Build Malaysian medical safety context
            medical_safety_context = self._build_medical_safety_context(user_context)
            
            # Analyze with vision if image provided
            vision_analysis = None
            if image_data:
                vision_analysis = await self._analyze_malaysian_meal_image(
                    image_data, medical_safety_context
                )
            
            # Analyze with text if query provided
            text_analysis = None
            if text_query:
                text_analysis = await self._analyze_malaysian_meal_text(
                    text_query, medical_safety_context
                )
            
            # Combine analyses with Malaysian context
            combined_analysis = self._combine_malaysian_analyses(
                vision_analysis, text_analysis, user_context
            )
            
            # Add traditional preparation context
            preparation_context = self._add_traditional_preparation_context(
                combined_analysis
            )
            
            # Add local ingredient insights
            ingredient_insights = self._add_local_ingredient_insights(
                combined_analysis
            )
            
            # Add seasonal availability context
            seasonal_context = self._add_seasonal_availability_context(
                combined_analysis
            )
            
            # Add medical safety checks
            medical_safety = self._add_medical_safety_checks(
                combined_analysis, user_context
            )
            
            # Add practical Malaysian suggestions
            practical_suggestions = self._generate_practical_malaysian_suggestions(
                combined_analysis, user_context
            )
            
            return {
                "success": True,
                "meal_analysis": combined_analysis,
                "preparation_context": preparation_context,
                "ingredient_insights": ingredient_insights,
                "seasonal_context": seasonal_context,
                "medical_safety": medical_safety,
                "practical_suggestions": practical_suggestions,
                "medical_disclaimer": self._get_medical_disclaimer(),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian meal scan failed: {str(e)}",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    def _build_medical_safety_context(self, user_context: Optional[Dict]) -> str:
        """Build medical safety context for Malaysian meal analysis"""
        base_context = """
        🇲🇾 MALAYSIAN MEAL SCAN - MEDICAL SAFETY PROTOCOL 🇲🇾
        
        MEDICAL RESPONSIBILITY:
        - NEVER provide medical diagnoses or treatments
        - ALWAYS include medical disclaimer for health-related concerns
        - Focus exclusively on nutritional aspects
        - Refer to healthcare professionals for medical issues
        - Identify potential allergens in Malaysian dishes
        - Flag high-sodium, high-sugar traditional foods
        
        NUTRITION ANALYSIS SCOPE:
        - Portion control guidance using Malaysian serving standards
        - Ingredient alternatives for Malaysian dishes
        - Balanced meal planning with local foods
        - Traditional preparation methods and nutritional impact
        - Seasonal ingredient availability and nutritional variations
        - Cultural dietary practices (halal, vegetarian, etc.)
        
        MALAYSIAN CULINARY EXPERTISE:
        - Regional specialties recognition (Penang, Kelantan, Sabah, etc.)
        - Traditional cooking methods (wok hei, banana leaf, bamboo)
        - Local ingredient mapping (sambal, belacan, tempeh, kangkung)
        - Street food culture and hawker center nutrition
        - Festive foods and cultural celebrations
        - Spice level assessment and recommendations
        """
        
        if user_context:
            base_context += f"\n\nUSER CONTEXT:\n{json.dumps(user_context, indent=2)}"
        
        return base_context
    
    def _get_medical_disclaimer(self) -> str:
        """Get standardized medical disclaimer"""
        return "⚕️ I am not qualified to provide medical advice. Please consult a healthcare professional for medical concerns, diagnoses, or treatment recommendations."
    
    async def _analyze_malaysian_meal_image(
        self, 
        image_data: bytes, 
        context: str
    ) -> Dict[str, Any]:
        """Analyze Malaysian meal image with cultural context"""
        try:
            # Prepare vision prompt for Malaysian dish recognition
            vision_prompt = f"""
            {context}
            
            MALAYSIAN MEAL IMAGE ANALYSIS TASK:
            Analyze this food image with Malaysian culinary expertise:
            
            1. DISH RECOGNITION:
               - Identify primary Malaysian dishes if visible
               - Recognize regional variations (e.g., "Penang Char Kway Teow")
               - Note cooking methods (wok hei, grilling, steaming)
               - Identify street food vs. home cooking presentation
            
            2. INGREDIENT ANALYSIS:
               - List all visible ingredients with Malaysian names
               - Identify key Malaysian ingredients (sambal, belacan, tempeh)
               - Note garnishes and traditional accompaniments
               - Estimate portion sizes using Malaysian serving standards
            
            3. CULTURAL CONTEXT:
               - Identify meal type (breakfast, lunch, dinner, snack)
               - Note if it's street food, festive food, or daily meal
               - Suggest traditional pairings and accompaniments
               - Recognize regional style if identifiable
            
            4. NUTRITIONAL INSIGHTS:
               - Estimate nutritional profile based on visible ingredients
               - Note cooking methods affecting nutrition
               - Identify potential health considerations
               - Suggest balanced alternatives if needed
            
            5. PRESENTATION ANALYSIS:
               - Note plating style and cultural presentation
               - Identify traditional serving vessels (banana leaf, ceramic)
               - Note communal vs. individual serving style
            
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
                if response_text.startswith("```json"):
                    response_text = response_text[7:]
                if response_text.endswith("```"):
                    response_text = response_text[:-3]
                
                analysis = json.loads(response_text)
                return {
                    "success": True,
                    "method": "gemini_vision_malaysian",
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
    
    async def _analyze_malaysian_meal_text(
        self, 
        text_query: str, 
        context: str
    ) -> Dict[str, Any]:
        """Analyze Malaysian meal text description with cultural context"""
        try:
            # Prepare text analysis prompt for Malaysian cuisine
            text_prompt = f"""
            {context}
            
            MALAYSIAN MEAL TEXT ANALYSIS TASK:
            Analyze this food description with Malaysian culinary expertise:
            
            "{text_query}"
            
            1. DISH RECOGNITION:
               - Identify Malaysian dishes mentioned
               - Recognize local ingredient names
               - Understand cooking method descriptions
               - Parse regional variations or style mentions
            
            2. INGREDIENT ANALYSIS:
               - Extract all Malaysian ingredients mentioned
               - Map to local names (sambal, belacan, tempeh)
               - Identify traditional spice blends and pastes
               - Note cooking oils and fats used
            
            3. CULTURAL CONTEXT:
               - Identify meal type and occasion
               - Note regional style or cultural influences
               - Recognize festive or daily meal context
               - Identify traditional preparation methods
            
            4. NUTRITIONAL ASSESSMENT:
               - Estimate nutritional profile based on description
               - Note cooking methods affecting nutrition
               - Identify potential health considerations
               - Suggest balanced modifications if needed
            
            5. PRACTICAL INSIGHTS:
               - Note portion size descriptions
               - Identify serving suggestions
               - Note traditional accompaniments
               - Suggest beverage pairings
            
            Provide comprehensive analysis in JSON format.
            """
            
            message = HumanMessage(content=text_prompt)
            response = await self.vision_model.ainvoke([message])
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
                    "method": "gemini_text_malaysian",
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
    
    def _combine_malaysian_analyses(
        self,
        vision_analysis: Optional[Dict],
        text_analysis: Optional[Dict],
        user_context: Optional[Dict]
    ) -> Dict[str, Any]:
        """Combine vision and text analyses with Malaysian context"""
        combined = {
            "identified_dishes": [],
            "ingredients": [],
            "cooking_methods": [],
            "cultural_context": {},
            "meal_type": "unknown",
            "regional_style": "unknown",
            "presentation_style": "unknown",
            "confidence_score": 0.0
        }
        
        # Extract data from successful analyses
        if vision_analysis and vision_analysis.get("success"):
            vision_data = vision_analysis.get("analysis", {})
            self._merge_analysis_data(combined, vision_data)
            combined["confidence_score"] = max(combined["confidence_score"], 0.8)  # Vision gets higher weight
        
        if text_analysis and text_analysis.get("success"):
            text_data = text_analysis.get("analysis", {})
            self._merge_analysis_data(combined, text_data)
            combined["confidence_score"] = max(combined["confidence_score"], 0.6)  # Text gets lower weight
        
        # Enhance with Malaysian food database
        for dish in combined["identified_dishes"]:
            db_info = malaysian_food_db.find_food(dish)
            if db_info:
                combined.setdefault("database_matches", {})[dish] = {
                    "found": True,
                    "info": {
                        "local_name": db_info.local_name,
                        "description": db_info.description,
                        "region": db_info.region,
                        "traditional_pairing": db_info.traditional_pairing,
                        "key_ingredients": db_info.key_ingredients,
                        "health_benefits": db_info.health_benefits,
                        "spice_level": db_info.spice_level.value,
                        "cooking_method": db_info.cooking_method.value,
                        "nutrition_per_100g": {
                            "calories": db_info.nutrition.calories_per_100g,
                            "protein": db_info.nutrition.protein_g,
                            "carbs": db_info.nutrition.carbs_g,
                            "fat": db_info.nutrition.fat_g,
                            "fiber": db_info.nutrition.fiber_g,
                            "sodium": db_info.nutrition.sodium_mg
                        }
                    }
                }
        
        return combined
    
    def _merge_analysis_data(self, combined: Dict, source: Dict):
        """Merge analysis data from different sources"""
        # Merge identified dishes
        if "identified_dishes" in source:
            combined["identified_dishes"].extend(source["identified_dishes"])
        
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
        
        # Update regional style if specified
        if "regional_style" in source and source["regional_style"] != "unknown":
            combined["regional_style"] = source["regional_style"]
        
        # Update presentation style if specified
        if "presentation_style" in source and source["presentation_style"] != "unknown":
            combined["presentation_style"] = source["presentation_style"]
        
        # Remove duplicates
        combined["identified_dishes"] = list(set(combined["identified_dishes"]))
        combined["ingredients"] = list(set(combined["ingredients"]))
        combined["cooking_methods"] = list(set(combined["cooking_methods"]))
    
    def _add_traditional_preparation_context(self, analysis: Dict) -> Dict[str, Any]:
        """Add traditional preparation method context"""
        preparation_context = {
            "identified_methods": [],
            "nutritional_impact": [],
            "cultural_significance": [],
            "health_considerations": []
        }
        
        # Identify traditional methods from cooking methods
        for method in analysis.get("cooking_methods", []):
            method_lower = method.lower()
            for trad_method, details in self.traditional_methods.items():
                if any(keyword in method_lower for keyword in 
                      [trad_method, details.get("description", "")]):
                    preparation_context["identified_methods"].append(trad_method)
                    preparation_context["nutritional_impact"].append(
                        details["nutritional_impact"]
                    )
                    preparation_context["cultural_significance"].append(
                        details["cultural_significance"]
                    )
                    preparation_context["health_considerations"].append(
                        details["health_considerations"]
                    )
        
        return preparation_context
    
    def _add_local_ingredient_insights(self, analysis: Dict) -> Dict[str, Any]:
        """Add local ingredient insights with Malaysian context"""
        ingredient_insights = {
            "local_ingredients": [],
            "nutritional_highlights": [],
            "cultural_context": [],
            "health_benefits": [],
            "variations": []
        }
        
        # Analyze ingredients for local context
        for ingredient in analysis.get("ingredients", []):
            ingredient_lower = ingredient.lower()
            
            # Check against local ingredient mapping
            for local_name, details in self.local_ingredients.items():
                if (local_name in ingredient_lower or 
                    any(eng in ingredient_lower for eng in details["english_names"])):
                    
                    ingredient_insights["local_ingredients"].append({
                        "name": ingredient,
                        "local_name": local_name,
                        "english_names": details["english_names"]
                    })
                    
                    ingredient_insights["nutritional_highlights"].append(
                        details["nutritional_highlights"]
                    )
                    ingredient_insights["cultural_context"].append(
                        details["cultural_context"]
                    )
                    ingredient_insights["health_benefits"].append(
                        details["health_benefits"]
                    )
                    ingredient_insights["variations"].extend(
                        details["variations"]
                    )
        
        return ingredient_insights
    
    def _add_seasonal_availability_context(self, analysis: Dict) -> Dict[str, Any]:
        """Add seasonal ingredient availability context"""
        current_month = datetime.now().strftime("%B")
        
        seasonal_context = {
            "current_season": "unknown",
            "abundant_ingredients": [],
            "scarce_ingredients": [],
            "nutritional_considerations": [],
            "seasonal_recommendations": []
        }
        
        # Determine current season
        for season_name, season_data in self.seasonal_ingredients.items():
            if season_name == "festive_season":
                # Check festive seasons separately
                for festival, festival_data in season_data.items():
                    festival_months = festival_data.get("months", [])
                    if current_month in festival_months:
                        seasonal_context["current_season"] = f"{festival}_season"
                        seasonal_context["abundant_ingredients"] = festival_data.get("special_ingredients", [])
                        seasonal_context["nutritional_considerations"] = festival_data.get("nutritional_considerations", [])
                        break
            else:
                season_months = season_data.get("months", [])
                if current_month in season_months:
                    seasonal_context["current_season"] = season_name
                    seasonal_context["abundant_ingredients"] = season_data.get("abundant_ingredients", [])
                    seasonal_context["scarce_ingredients"] = season_data.get("scarce_ingredients", [])
                    seasonal_context["nutritional_considerations"] = season_data.get("nutritional_considerations", [])
                    break
        
        # Add seasonal recommendations based on identified ingredients
        identified_ingredients = [ing.lower() for ing in analysis.get("ingredients", [])]
        abundant_ingredients = [ing.lower() for ing in seasonal_context["abundant_ingredients"]]
        
        # Find ingredients that are in season
        in_season_ingredients = [ing for ing in identified_ingredients if ing in abundant_ingredients]
        if in_season_ingredients:
            seasonal_context["seasonal_recommendations"].append(
                f"Excellent seasonal choices: {', '.join(in_season_ingredients[:3])}"
            )
        
        # Find ingredients that are out of season
        out_of_season_ingredients = [ing for ing in identified_ingredients if ing in seasonal_context.get("scarce_ingredients", [])]
        if out_of_season_ingredients:
            seasonal_context["seasonal_recommendations"].append(
                f"Limited seasonal availability: {', '.join(out_of_season_ingredients[:3])}"
            )
        
        return seasonal_context
    
    def _add_medical_safety_checks(self, analysis: Dict, user_context: Optional[Dict]) -> Dict[str, Any]:
        """Add medical safety checks for Malaysian dishes"""
        medical_safety = {
            "allergen_warnings": [],
            "high_sodium_foods": [],
            "high_sugar_foods": [],
            "high_fat_foods": [],
            "spice_level_warnings": [],
            "dietary_restriction_conflicts": [],
            "medical_considerations": []
        }
        
        # Check for common allergens in Malaysian dishes
        allergen_mapping = {
            "peanuts": ["satay", "gado-gado", "kuih"],
            "shellfish": ["laksa", "char kway teow", "curry mee"],
            "soy": ["tempeh", "tauhu", "sauce"],
            "gluten": ["roti canai", "nasi lemak", "kuih"],
            "dairy": ["teh tarik", "cendol", "kuih"]
        }
        
        identified_dishes = [dish.lower() for dish in analysis.get("identified_dishes", [])]
        identified_ingredients = [ing.lower() for ing in analysis.get("ingredients", [])]
        
        # Check allergens
        for allergen, associated_foods in allergen_mapping.items():
            if (any(food in identified_dishes for food in associated_foods) or
                any(ing in identified_ingredients for ing in associated_foods)):
                medical_safety["allergen_warnings"].append({
                    "allergen": allergen,
                    "associated_foods": associated_foods,
                    "warning": f"Contains {allergen} - potential allergen"
                })
        
        # Check for high sodium Malaysian dishes
        high_sodium_dishes = ["bak kut teh", "salted fish", "kerabu", "pickled vegetables"]
        for dish in identified_dishes:
            if any(hs_dish in dish for hs_dish in high_sodium_dishes):
                medical_safety["high_sodium_foods"].append({
                    "dish": dish,
                    "warning": "High in sodium - consume in moderation"
                })
        
        # Check for high sugar Malaysian dishes
        high_sugar_dishes = ["cendol", "kuih muih", "ais kacang", "teh tarik"]
        for dish in identified_dishes:
            if any(hs_dish in dish for hs_dish in high_sugar_dishes):
                medical_safety["high_sugar_foods"].append({
                    "dish": dish,
                    "warning": "High in sugar - consume in moderation"
                })
        
        # Check for high fat Malaysian dishes
        high_fat_dishes = ["nasi lemak", "rendang", "satay with peanut sauce"]
        for dish in identified_dishes:
            if any(hf_dish in dish for hf_dish in high_fat_dishes):
                medical_safety["high_fat_foods"].append({
                    "dish": dish,
                    "warning": "High in fat - consume in moderation"
                })
        
        # Check spice levels
        high_spice_dishes = ["laksa", "sambal", "curry", "rendang"]
        for dish in identified_dishes:
            if any(hs_dish in dish for hs_dish in high_spice_dishes):
                medical_safety["spice_level_warnings"].append({
                    "dish": dish,
                    "warning": "Very spicy - may cause digestive discomfort"
                })
        
        # Check dietary restrictions
        if user_context:
            restrictions = user_context.get("dietary_restrictions", [])
            
            # Check for non-halal ingredients
            non_halal_ingredients = ["pork", "bacon", "ham", "alcohol"]
            found_non_halal = [ing for ing in identified_ingredients 
                              if any(nh in ing for nh in non_halal_ingredients)]
            if found_non_halal and "halal" in restrictions:
                medical_safety["dietary_restriction_conflicts"].append({
                    "restriction": "halal",
                    "conflict": "Contains non-halal ingredients",
                    "conflicting_ingredients": found_non_halal
                })
            
            # Check for vegetarian restrictions
            meat_ingredients = ["chicken", "beef", "mutton", "pork", "seafood"]
            found_meat = [ing for ing in identified_ingredients 
                          if any(meat in ing for meat in meat_ingredients)]
            if found_meat and "vegetarian" in restrictions:
                medical_safety["dietary_restriction_conflicts"].append({
                    "restriction": "vegetarian",
                    "conflict": "Contains meat ingredients",
                    "conflicting_ingredients": found_meat
                })
        
        # Add general medical considerations
        medical_safety["medical_considerations"] = [
            "This analysis is for nutritional information only",
            "Consult healthcare professional for medical concerns",
            "Follow Malaysian Dietary Guidelines for balanced nutrition",
            "Consider portion control for traditional Malaysian dishes",
            "Balance rich Malaysian dishes with vegetables and fruits"
        ]
        
        return medical_safety
    
    def _generate_practical_malaysian_suggestions(
        self, 
        analysis: Dict, 
        user_context: Optional[Dict]
    ) -> List[str]:
        """Generate practical Malaysian dietary suggestions"""
        suggestions = []
        
        identified_dishes = [dish.lower() for dish in analysis.get("identified_dishes", [])]
        
        # Portion control suggestions
        if "nasi lemak" in identified_dishes:
            suggestions.append("Nasi Lemak portion control: Limit to 1 scoop rice with moderate sambal and ikan bilis")
        
        if "char kway teow" in identified_dishes:
            suggestions.append("Char Kway Teow portion control: Request less oil and more vegetables")
        
        if "rendang" in identified_dishes:
            suggestions.append("Rendang portion control: Limit to palm-sized portion, balance with vegetables")
        
        # Ingredient alternatives
        if user_context and "low_sodium" in user_context.get("health_goals", []):
            suggestions.append("Low-sodium alternatives: Use herbs and spices instead of salt and MSG")
            suggestions.append("Request 'kurang masin' (less salty) when ordering")
        
        if user_context and "weight_loss" in user_context.get("health_goals", []):
            suggestions.append("Weight-friendly options: Choose steamed or grilled over fried dishes")
            suggestions.append("Request 'kurang minyak' (less oil) for cooking methods")
        
        # Balanced meal suggestions
        suggestions.append("Balance rich Malaysian dishes with ulam (local herbs) for fiber and vitamins")
        suggestions.append("Include fresh local fruits for dessert instead of sweet kuih")
        suggestions.append("Choose clear soups (sup sayur) over creamy ones for lighter meals")
        
        # Cultural eating suggestions
        suggestions.append("Practice mindful eating: Eat slowly, savor flavors, stop when full")
        suggestions.append("Use smaller plates for portion control - Malaysian cultural adaptation")
        suggestions.append("Share dishes family-style for variety and portion control")
        
        # Seasonal suggestions
        current_month = datetime.now().strftime("%B")
        if current_month in ["November", "December", "January", "February", "March"]:
            suggestions.append("Monsoon season nutrition: Focus on vitamin C-rich local greens and root vegetables")
        else:
            suggestions.append("Dry season nutrition: Enjoy abundant tropical fruits and stay hydrated")
        
        return suggestions

# Create singleton instance
malaysian_meal_scanner = MalaysianMealScanner()