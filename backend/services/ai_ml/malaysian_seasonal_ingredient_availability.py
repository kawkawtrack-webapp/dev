"""
Malaysian Seasonal Ingredient Availability Service
Comprehensive seasonal ingredient analysis with Malaysian climate context
Optimized for Malaysian cuisine with seasonal availability and local ingredient sourcing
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

class MalaysianSeasonalIngredientAvailability:
    """
    Comprehensive Malaysian seasonal ingredient availability analyzer
    Specialized in Malaysian cuisine with seasonal availability and local ingredient sourcing
    """
    
    def __init__(self):
        """Initialize Malaysian seasonal ingredient availability analyzer"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Initialize text model for seasonal analysis
        self.text_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.2,  # Low temperature for consistent seasonal analysis
            top_p=0.8,
            top_k=40,
            max_output_tokens=4096
        )
        
        self.output_parser = StrOutputParser()
        
        # Malaysian seasonal patterns
        self.malaysian_seasonal_patterns = self._load_malaysian_seasonal_patterns()
        
        # Local ingredient availability
        self.local_ingredient_availability = self._load_local_ingredient_availability()
        
        # Regional ingredient specialties
        self.regional_ingredient_specialties = self._load_regional_ingredient_specialties()
        
        # Seasonal food preservation
        self.seasonal_food_preservation = self._load_seasonal_food_preservation()
    
    def _load_malaysian_seasonal_patterns(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian seasonal patterns with ingredient availability"""
        return {
            "monsoon_season": {
                "description": "Northeast Monsoon (November-March) and Southwest Monsoon (May-September)",
                "months": ["November", "December", "January", "February", "March", "May", "June", "July", "August", "September"],
                "climate_characteristics": ["Heavy rainfall", "High humidity", "Cloudy skies", "Occasional flooding"],
                "ingredient_availability": {
                    "abundant": ["leafy vegetables", "root vegetables", "tropical fruits", "herbs", "spices"],
                    "limited": ["outdoor-grown vegetables", "certain fruits", "herbs"],
                    "preserved_foods": ["dried fish", "salted vegetables", "pickled fruits", "fermented foods"]
                },
                "cooking_adaptations": ["Indoor cooking methods", "Preserved foods", "Hearty soups", "Spicy warming dishes"],
                "nutritional_considerations": ["Vitamin D supplementation", "Immune-boosting foods", "Hydration focus", "Comfort foods"]
            },
            "dry_season": {
                "description": "Dry season (April and October)",
                "months": ["April", "October"],
                "climate_characteristics": ["Lower rainfall", "Higher temperatures", "More sunshine", "Lower humidity"],
                "ingredient_availability": {
                    "abundant": ["outdoor vegetables", "fruits", "herbs", "spices", "seafood"],
                    "limited": ["leafy vegetables", "certain preserved foods"],
                    "fresh_foods": ["salads", "fresh fruits", "grilled foods", "light dishes"]
                },
                "cooking_adaptations": ["Outdoor cooking", "Grilling", "Fresh ingredients", "Lighter dishes", "Salads"],
                "nutritional_considerations": ["Hydration focus", "Fresh produce", "Lighter meals", "Sun-ripened foods"]
            },
            "hot_season": {
                "description": "Hot season (February-April)",
                "months": ["February", "March", "April"],
                "climate_characteristics": ["High temperatures", "High humidity", "Intense sunshine", "Occasional haze"],
                "ingredient_availability": {
                    "abundant": ["cooling fruits", "refreshing vegetables", "herbs", "spices", "seafood"],
                    "limited": ["hot-climate vegetables", "certain leafy greens"],
                    "cooling_foods": ["cold drinks", "cooling fruits", "refreshing salads", "light soups"]
                },
                "cooking_adaptations": ["Cooling dishes", "Cold drinks", "Lighter meals", "Fresh ingredients", "Minimal heavy cooking"],
                "nutritional_considerations": ["Hydration focus", "Electrolyte balance", "Cooling foods", "Lighter nutrition"]
            },
            "festive_season": {
                "description": "Festive seasons with traditional food availability",
                "months": ["January", "February", "March", "April", "May", "June", "August", "September", "October", "November", "December"],
                "festivals": ["Chinese New Year", "Hari Raya", "Deepavali", "Christmas", "Harvest festivals"],
                "ingredient_availability": {
                    "abundant": ["festive ingredients", "traditional foods", "specialty items", "seasonal fruits", "ceremonial foods"],
                    "limited": ["everyday ingredients", "certain vegetables", "basic staples"],
                    "celebration_foods": ["specialty dishes", "traditional sweets", "festive meats", "ceremonial foods"]
                },
                "cooking_adaptations": ["Traditional festive cooking", "Special preparation methods", "Ceremonial dishes", "Family-style cooking"],
                "nutritional_considerations": ["Balanced celebration meals", "Moderation in rich foods", "Traditional nutritional wisdom", "Cultural food practices"]
            }
        }
    
    def _load_local_ingredient_availability(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian local ingredient availability by region"""
        return {
            "penang": {
                "description": "Penang island and mainland ingredient availability",
                "specialties": ["nyonya ingredients", "seafood", "herbs", "spices", "tropical fruits"],
                "markets": ["Chowrasta Market", "Batu Lanchong Market", "Gurney Drive", "Air Itam"],
                "seasonal_highlights": [
                    "Durian season (June-August)",
                    "Mangosteen season (May-July)",
                    "Rambutan season (June-August)",
                    "Laksa ingredients year-round"
                ],
                "local_sources": ["Fishing villages", "Herb farms", "Spice plantations", "Fruit orchards"]
            },
            "kelantan": {
                "description": "East Coast Kelantan ingredient availability",
                "specialties": ["traditional Malay ingredients", "rice varieties", "coconut products", "river fish", "herbs"],
                "markets": ["Kota Bharu Market", "Pasar Siti Khadijah", "Kubang Kerian", "Wakaf Che Yeh"],
                "seasonal_highlights": [
                    "Paddy harvest seasons",
                    "Coconut availability year-round",
                    "River fish abundance",
                    "Traditional herb availability"
                ],
                "local_sources": ["Paddy fields", "Coconut plantations", "River fishing", "Herb gardens"]
            },
            "sabah": {
                "description": "Borneo Sabah ingredient availability",
                "specialties": ["indigenous ingredients", "wild herbs", "tropical fruits", "seafood", "hill rice"],
                "markets": ["Kota Kinabalu Market", "Tamu", "Donggongon", "Keningau"],
                "seasonal_highlights": [
                    "Wild fruit seasons",
                    "Hill rice harvests",
                    "Seafood abundance",
                    "Indigenous herb availability"
                ],
                "local_sources": ["Wild foraging", "Hill rice terraces", "Coastal fishing", "Indigenous farms"]
            },
            "sarawak": {
                "description": "Borneo Sarawak ingredient availability",
                "specialties": ["indigenous ingredients", "jungle produce", "tropical fruits", "river fish", "pepper"],
                "markets": ["Kuching Market", "Satok", "Sibu", "Miri"],
                "seasonal_highlights": [
                    "Pepper harvest seasons",
                    "Jungle produce availability",
                    "River fish seasons",
                    "Indigenous fruit seasons"
                ],
                "local_sources": ["Pepper farms", "Jungle foraging", "River fishing", "Indigenous cultivation"]
            },
            "johor": {
                "description": "Southern Johor ingredient availability",
                "specialties": ["traditional Malay ingredients", "pineapple", "seafood", "vegetables", "fruits"],
                "markets": ["Johor Bahru Market", "Pasir Gudang", "Batu Pahat", "Kluang"],
                "seasonal_highlights": [
                    "Pineapple seasons",
                    "Seafood abundance",
                    "Vegetable harvests",
                    "Fruit seasons"
                ],
                "local_sources": ["Pineapple plantations", "Coastal fishing", "Vegetable farms", "Fruit orchards"]
            },
            "melaka": {
                "description": "Historical Melaka ingredient availability",
                "specialties": ["Peranakan ingredients", "spices", "seafood", "tropical fruits", "herbs"],
                "markets": ["Melaka Central Market", "Jonker Street", "Batu Berendam", "Alor Gajah"],
                "seasonal_highlights": [
                    "Peranakan spice availability",
                    "Seafood seasons",
                    "Tropical fruit seasons",
                    "Herb availability"
                ],
                "local_sources": ["Spice plantations", "Coastal fishing", "Herb gardens", "Fruit orchards"]
            }
        }
    
    def _load_regional_ingredient_specialties(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian regional ingredient specialties"""
        return {
            "northern_region": {
                "description": "Northern Malaysian region specialties",
                "states": ["Perlis", "Kedah", "Penang", "Perak"],
                "specialties": ["laksa varieties", "herbal soups", "rice noodles", "seafood", "nyonya cuisine"],
                "unique_ingredients": ["asam gelugor", "kerabu", "budu", "tempoyak", "nyonya herbs"],
                "cooking_methods": ["spicy soups", "noodle dishes", "seafood preparations", "herbal cooking"]
            },
            "east_coast": {
                "description": "East Coast Malaysian region specialties",
                "states": ["Kelantan", "Terengganu", "Pahang"],
                "specialties": ["traditional Malay dishes", "rice-based meals", "coconut milk dishes", "grilled foods", "sweet desserts"],
                "unique_ingredients": ["nasi dagang", "nasi kerabu", "ayam percik", "akok", "gula melaka"],
                "cooking_methods": ["coconut milk cooking", "grilling", "traditional sweets", "rice cooking"]
            },
            "central_region": {
                "description": "Central Malaysian region specialties",
                "states": ["Selangor", "Kuala Lumpur", "Putrajaya", "Negeri Sembilan"],
                "specialties": ["urban fusion", "street food", "modern adaptations", "diverse cuisines", "hawker food"],
                "unique_ingredients": ["satay", "bak kut teh", "char kway teow", "rojak", "cendol"],
                "cooking_methods": ["street food cooking", "hawker preparations", "fusion cooking", "modern adaptations"]
            },
            "southern_region": {
                "description": "Southern Malaysian region specialties",
                "states": ["Melaka", "Johor"],
                "specialties": ["Peranakan cuisine", "Portuguese influences", "seafood", "spicy dishes", "coconut-based foods"],
                "unique_ingredients": ["devil's curry", "salted fish", "cincalok", "serunding", "pineapple"],
                "cooking_methods": ["Peranakan cooking", "Portuguese-influenced dishes", "seafood preparations", "spice blending"]
            },
            "east_malaysia": {
                "description": "East Malaysian region specialties",
                "states": ["Pahang", "Terengganu", "Kelantan"],
                "specialties": ["traditional dishes", "coconut-based foods", "grilled seafood", "herbal medicines", "rice varieties"],
                "unique_ingredients": ["nasi lemak", "ikan bakar", "ulam", "kerabu", "traditional herbs"],
                "cooking_methods": ["traditional Malay cooking", "coconut milk preparations", "grilling", "herbal cooking"]
            },
            "borneo": {
                "description": "Borneo Malaysian region specialties",
                "states": ["Sabah", "Sarawak", "Labuan"],
                "specialties": ["indigenous cuisine", "wild ingredients", "jungle produce", "hill rice", "pepper", "bamboo cooking"],
                "unique_ingredients": ["hinava", "ambuyat", "manok pansoh", "lemang", "tuhau", "wild herbs"],
                "cooking_methods": ["indigenous cooking", "bamboo cooking", "jungle ingredient preparation", "traditional preservation", "hill rice cooking"]
            }
        }
    
    def _load_seasonal_food_preservation(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian seasonal food preservation methods"""
        return {
            "monsoon_preservation": {
                "description": "Food preservation during monsoon season",
                "methods": ["drying", "salting", "pickling", "fermenting", "smoking"],
                "traditional_foods": ["ikan kering", "sayur kering", "jeruk", "tapai", "ikan salai"],
                "modern_adaptations": ["freezing", "vacuum sealing", "refrigeration", "dehydration", "canning"],
                "nutritional_considerations": ["Sodium content", "Preservative safety", "Nutrient retention", "Food safety"]
            },
            "dry_season_preservation": {
                "description": "Food preservation during dry season",
                "methods": ["sun-drying", "air-drying", "natural preservation", "cool storage", "traditional methods"],
                "traditional_foods": ["kuih muih", "dodol", "serunding", "kaya", "traditional sweets"],
                "modern_adaptations": ["refrigeration", "freezing", "vacuum sealing", "modern packaging", "food safety"],
                "nutritional_considerations": ["Sugar content", "Fat content", "Food safety", "Shelf life"]
            },
            "harvest_preservation": {
                "description": "Food preservation during harvest seasons",
                "methods": ["traditional preservation", "community sharing", "festive preparation", "cultural methods", "natural preservation"],
                "traditional_foods": ["festive dishes", "traditional sweets", "preserved harvest", "community foods", "ceremonial foods"],
                "modern_adaptations": ["modern preservation", "food safety", "packaging", "storage", "distribution"],
                "nutritional_considerations": ["Balanced nutrition", "Food safety", "Cultural practices", "Moderation", "Sharing"]
            }
        }
    
    async def analyze_malaysian_seasonal_ingredient_availability(
        self,
        ingredient_query: str,
        user_context: Optional[Dict] = None,
        malaysian_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze Malaysian seasonal ingredient availability
        
        Args:
            ingredient_query: Ingredient or food item to analyze
            user_context: User context for personalized analysis
            malaysian_context: Malaysian cultural context for culturally appropriate analysis
            
        Returns:
            Comprehensive seasonal ingredient availability analysis
        """
        try:
            # Build seasonal ingredient availability prompt
            seasonal_prompt = self._build_seasonal_ingredient_availability_prompt(
                ingredient_query, user_context, malaysian_context
            )
            
            # Generate seasonal ingredient availability analysis
            message = HumanMessage(content=seasonal_prompt)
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
                    "error": "Failed to parse seasonal ingredient availability response",
                    "raw_response": response_text
                }
            
            # Get Malaysian food database info
            db_info = malaysian_food_db.find_food(ingredient_query)
            
            # Add seasonal patterns context
            seasonal_patterns = self._apply_malaysian_seasonal_patterns(
                ingredient_query, analysis, db_info
            )
            
            # Add local ingredient availability
            local_availability = self._apply_local_ingredient_availability(
                ingredient_query, analysis, db_info
            )
            
            # Add regional specialties context
            regional_specialties = self._apply_regional_ingredient_specialties(
                ingredient_query, analysis, db_info
            )
            
            # Add seasonal food preservation context
            preservation_context = self._apply_seasonal_food_preservation(
                ingredient_query, analysis, db_info
            )
            
            # Add practical seasonal tips
            practical_tips = self._generate_practical_seasonal_tips(
                ingredient_query, analysis, user_context
            )
            
            # Add modern adaptations
            modern_adaptations = self._generate_modern_seasonal_adaptations(
                ingredient_query, analysis, user_context
            )
            
            return {
                "success": True,
                "ingredient_query": ingredient_query,
                "seasonal_analysis": analysis,
                "seasonal_patterns": seasonal_patterns,
                "local_availability": local_availability,
                "regional_specialties": regional_specialties,
                "preservation_context": preservation_context,
                "practical_tips": practical_tips,
                "modern_adaptations": modern_adaptations,
                "medical_disclaimer": self._get_medical_disclaimer(),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian seasonal ingredient availability analysis failed: {str(e)}",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    def _build_seasonal_ingredient_availability_prompt(
        self,
        ingredient_query: str,
        user_context: Optional[Dict],
        malaysian_context: Optional[Dict]
    ) -> str:
        """Build seasonal ingredient availability analysis prompt"""
        base_prompt = f"""
        🌺🇾 MALAYSIAN SEASONAL INGREDIENT AVAILABILITY ANALYSIS 🌺🇾
        
        INGREDIENT QUERY: {ingredient_query}
        USER CONTEXT: {json.dumps(user_context, indent=2) if user_context else "None"}
        MALAYSIAN CONTEXT: {json.dumps(malaysian_context, indent=2) if malaysian_context else "None"}
        
        SEASONAL INGREDIENT AVAILABILITY ANALYSIS REQUIREMENTS:
        1. SEASONAL PATTERN ANALYSIS:
           - Identify Malaysian seasonal patterns affecting ingredient availability
           - Analyze monsoon and dry season impacts on ingredients
           - Consider hot season and festive season availability
           - Note traditional seasonal ingredient knowledge
        
        2. LOCAL AVAILABILITY CONTEXT:
           - Identify regional ingredient availability in Malaysia
           - Consider local markets and sourcing options
           - Note regional specialties and unique ingredients
           - Analyze transportation and distribution factors
        
        3. REGIONAL SPECIALTY CONSIDERATION:
           - Recognize regional Malaysian ingredient specialties
           - Consider cultural and regional variations
           - Note unique local ingredients and preparation methods
           - Analyze regional climate impacts on availability
        
        4. SEASONAL FOOD PRESERVATION:
           - Identify traditional Malaysian seasonal food preservation
           - Consider modern preservation methods for seasonal abundance
           - Note traditional wisdom for seasonal food security
           - Analyze nutritional impacts of preservation methods
        
        5. CLIMATE IMPACT ANALYSIS:
           - Consider Malaysian tropical climate impacts
           - Analyze monsoon season effects on ingredient availability
           - Note dry season and hot season considerations
           - Consider humidity and temperature effects on ingredients
        
        6. PRACTICAL SEASONAL GUIDANCE:
           - Provide practical tips for seasonal ingredient sourcing
           - Suggest seasonal meal planning and preparation
           - Consider modern adaptations for seasonal challenges
           - Provide storage and preservation recommendations
        
        7. NUTRITIONAL SEASONAL CONSIDERATIONS:
           - Analyze seasonal nutritional needs and considerations
           - Consider Malaysian climate nutritional requirements
           - Note seasonal vitamin and mineral needs
           - Provide balanced seasonal nutrition guidance
        
        8. CULTURAL SEASONAL CONTEXT:
           - Recognize Malaysian cultural seasonal food practices
           - Consider festive and ceremonial seasonal foods
           - Note traditional seasonal eating patterns
           - Respect Malaysian cultural seasonal food wisdom
        
        MEDICAL RESPONSIBILITY:
        - NEVER provide medical diagnoses or treatments
        - ALWAYS include medical disclaimer for health concerns
        - Focus exclusively on nutritional and seasonal aspects
        - Refer to healthcare professionals for medical issues
        - Identify potential allergens and dietary conflicts
        
        Provide comprehensive seasonal ingredient availability analysis in JSON format.
        """
        
        return base_prompt
    
    def _get_medical_disclaimer(self) -> str:
        """Get standardized medical disclaimer"""
        return "🌺 This seasonal ingredient availability analysis is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Please consult a qualified healthcare professional for medical concerns, diagnoses, or treatment recommendations."
    
    def _apply_malaysian_seasonal_patterns(
        self,
        ingredient_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply Malaysian seasonal patterns to analysis"""
        patterns = {
            "monsoon_season": None,
            "dry_season": None,
            "hot_season": None,
            "festive_season": None
        }
        
        ingredient_lower = ingredient_query.lower()
        
        # Apply monsoon season patterns
        if any(seasonal in ingredient_lower for seasonal in ["leafy", "vegetable", "herb", "root", "preserved", "fermented"]):
            patterns["monsoon_season"] = self.malaysian_seasonal_patterns["monsoon_season"]
        
        # Apply dry season patterns
        if any(seasonal in ingredient_lower for seasonal in ["outdoor", "fresh", "grilled", "salad", "fruit", "seafood"]):
            patterns["dry_season"] = self.malaysian_seasonal_patterns["dry_season"]
        
        # Apply hot season patterns
        if any(seasonal in ingredient_lower for seasonal in ["cooling", "refreshing", "hydrating", "light", "cold"]):
            patterns["hot_season"] = self.malaysian_seasonal_patterns["hot_season"]
        
        # Apply festive season patterns
        if any(seasonal in ingredient_lower for seasonal in ["festive", "celebration", "traditional", "special", "ceremonial"]):
            patterns["festive_season"] = self.malaysian_seasonal_patterns["festive_season"]
        
        return patterns
    
    def _apply_local_ingredient_availability(
        self,
        ingredient_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply local ingredient availability to analysis"""
        availability = {
            "regional_availability": {},
            "market_sources": [],
            "local_sources": [],
            "seasonal_highlights": []
        }
        
        ingredient_lower = ingredient_query.lower()
        
        # Apply regional availability
        for region, region_data in self.local_ingredient_availability.items():
            if any(specialty.lower() in ingredient_lower for specialty in region_data["specialties"]):
                availability["regional_availability"][region] = region_data
                availability["market_sources"].extend(region_data["markets"])
                availability["local_sources"].extend(region_data["local_sources"])
                availability["seasonal_highlights"].extend(region_data["seasonal_highlights"])
        
        return availability
    
    def _apply_regional_ingredient_specialties(
        self,
        ingredient_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply regional ingredient specialties to analysis"""
        specialties = {
            "northern_region": None,
            "east_coast": None,
            "central_region": None,
            "southern_region": None,
            "east_malaysia": None,
            "borneo": None
        }
        
        ingredient_lower = ingredient_query.lower()
        
        # Apply northern region specialties
        if any(specialty.lower() in ingredient_lower for specialty in ["laksa", "herbal", "noodle", "seafood", "nyonya"]):
            specialties["northern_region"] = self.regional_ingredient_specialties["northern_region"]
        
        # Apply east coast specialties
        if any(specialty.lower() in ingredient_lower for specialty in ["traditional", "rice", "coconut", "grilled", "sweet"]):
            specialties["east_coast"] = self.regional_ingredient_specialties["east_coast"]
        
        # Apply central region specialties
        if any(specialty.lower() in ingredient_lower for specialty in ["urban", "street", "fusion", "diverse", "hawker"]):
            specialties["central_region"] = self.regional_ingredient_specialties["central_region"]
        
        # Apply southern region specialties
        if any(specialty.lower() in ingredient_lower for specialty in ["peranakan", "portuguese", "spicy", "coconut", "pineapple"]):
            specialties["southern_region"] = self.regional_ingredient_specialties["southern_region"]
        
        # Apply east Malaysia specialties
        if any(specialty.lower() in ingredient_lower for specialty in ["traditional", "coconut", "grilled", "herbal", "rice"]):
            specialties["east_malaysia"] = self.regional_ingredient_specialties["east_malaysia"]
        
        # Apply Borneo specialties
        if any(specialty.lower() in ingredient_lower for specialty in ["indigenous", "wild", "jungle", "hill", "pepper", "bamboo"]):
            specialties["borneo"] = self.regional_ingredient_specialties["borneo"]
        
        return specialties
    
    def _apply_seasonal_food_preservation(
        self,
        ingredient_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply seasonal food preservation to analysis"""
        preservation = {
            "monsoon_preservation": None,
            "dry_season_preservation": None,
            "harvest_preservation": None
        }
        
        ingredient_lower = ingredient_query.lower()
        
        # Apply monsoon preservation
        if any(preserve in ingredient_lower for preserve in ["dried", "salted", "pickled", "fermented", "smoked"]):
            preservation["monsoon_preservation"] = self.seasonal_food_preservation["monsoon_preservation"]
        
        # Apply dry season preservation
        if any(preserve in ingredient_lower for preserve in ["kuih", "sweet", "preserved", "traditional"]):
            preservation["dry_season_preservation"] = self.seasonal_food_preservation["dry_season_preservation"]
        
        # Apply harvest preservation
        if any(preserve in ingredient_lower for preserve in ["festive", "harvest", "celebration", "traditional"]):
            preservation["harvest_preservation"] = self.seasonal_food_preservation["harvest_preservation"]
        
        return preservation
    
    def _generate_practical_seasonal_tips(
        self,
        ingredient_query: str,
        analysis: Dict,
        user_context: Optional[Dict]
    ) -> List[str]:
        """Generate practical Malaysian seasonal ingredient tips"""
        tips = []
        
        # General seasonal tips
        tips.extend([
            "Follow Malaysian seasonal ingredient calendars for optimal availability",
            "Visit local Malaysian markets during peak seasons for best quality",
            "Build relationships with local Malaysian vendors for seasonal information",
            "Practice traditional Malaysian seasonal food preservation methods"
        ])
        
        # Ingredient-specific seasonal tips
        ingredient_lower = ingredient_query.lower()
        
        if "durian" in ingredient_lower:
            tips.extend([
                "Look for durian during peak season (June-August) for best quality",
                "Visit famous Malaysian durian spots during season",
                "Learn to identify quality durian by traditional Malaysian methods",
                "Consider durian preservation methods for off-season enjoyment"
            ])
        
        if "manggis" in ingredient_lower:
            tips.extend([
                "Find manggis during peak season (May-July) for sweetest fruit",
                "Choose manggis with deep purple color for best flavor",
                "Store manggis properly to extend seasonal enjoyment",
                "Consider manggis preservation for off-season availability"
            ])
        
        if "paddy" in ingredient_lower or "rice" in ingredient_lower:
            tips.extend([
                "Follow Malaysian paddy harvest seasons for freshest rice",
                "Support local Malaysian rice farmers during harvest seasons",
                "Consider traditional Malaysian rice storage methods",
                "Plan rice consumption around local harvest seasons"
            ])
        
        # User-specific seasonal tips
        if user_context:
            location = user_context.get("location", "")
            
            if "penang" in location.lower():
                tips.extend([
                    "Follow Penang seasonal fruit calendars for best availability",
                    "Visit Penang famous markets during peak seasons",
                    "Consider Penang nyonya seasonal ingredient traditions",
                    "Support Penang local farmers during harvest seasons"
                ])
            
            if "kelantan" in location.lower():
                tips.extend([
                    "Follow Kelantan paddy harvest seasons for rice availability",
                    "Consider Kelantan traditional seasonal food preservation",
                    "Support Kelantan local farmers during harvest seasons",
                    "Follow Kelantan seasonal ingredient calendars"
                ])
            
            if "sabah" in location.lower() or "sarawak" in location.lower():
                tips.extend([
                    "Follow Borneo seasonal ingredient calendars",
                    "Consider indigenous seasonal ingredient knowledge",
                    "Support Borneo local farmers and foragers",
                    "Respect Borneo traditional seasonal food practices"
                ])
        
        return tips
    
    def _generate_modern_seasonal_adaptations(
        self,
        ingredient_query: str,
        analysis: Dict,
        user_context: Optional[Dict]
    ) -> List[str]:
        """Generate modern Malaysian seasonal ingredient adaptations"""
        adaptations = []
        
        # General modern adaptations
        adaptations.extend([
            "Use modern refrigeration and freezing for seasonal ingredient preservation",
            "Follow Malaysian seasonal ingredient apps and websites for availability",
            "Consider online Malaysian ingredient sourcing for off-season needs",
            "Use modern food preservation methods while maintaining traditional flavors"
        ])
        
        # Ingredient-specific modern adaptations
        ingredient_lower = ingredient_query.lower()
        
        if "durian" in ingredient_lower:
            adaptations.extend([
                "Use modern durian freezing techniques for off-season enjoyment",
                "Consider durian paste or products for convenience",
                "Follow durian delivery services for seasonal availability",
                "Use modern durian storage methods for extended enjoyment"
            ])
        
        if "seasonal_vegetable" in ingredient_lower or "sayur" in ingredient_lower:
            adaptations.extend([
                "Use modern vegetable preservation methods for seasonal abundance",
                "Consider frozen Malaysian vegetables for off-season needs",
                "Use modern storage techniques for extended vegetable freshness",
                "Follow Malaysian vegetable availability apps for seasonal planning"
            ])
        
        if "seasonal_fruit" in ingredient_lower or "buah" in ingredient_lower:
            adaptations.extend([
                "Use modern fruit preservation methods for seasonal abundance",
                "Consider frozen Malaysian fruits for off-season needs",
                "Use modern fruit storage techniques for extended freshness",
                "Follow Malaysian fruit availability apps for seasonal planning"
            ])
        
        # User-specific modern adaptations
        if user_context:
            dietary_restrictions = user_context.get("dietary_restrictions", [])
            
            if "vegetarian" in dietary_restrictions:
                adaptations.extend([
                    "Use modern vegetarian preservation methods for seasonal abundance",
                    "Consider frozen Malaysian vegetarian options for off-season needs",
                    "Use modern storage techniques for extended vegetarian ingredient freshness",
                    "Follow Malaysian vegetarian ingredient availability apps for seasonal planning"
                ])
            
            if "low_sodium" in user_context.get("health_goals", []):
                adaptations.extend([
                    "Use modern low-sodium preservation methods for seasonal ingredients",
                    "Consider low-sodium frozen Malaysian options for off-season needs",
                    "Use modern low-sodium storage techniques for extended ingredient freshness",
                    "Follow Malaysian low-sodium ingredient availability apps for seasonal planning"
                ])
        
        return adaptations

# Create singleton instance
malaysian_seasonal_ingredient_availability = MalaysianSeasonalIngredientAvailability()