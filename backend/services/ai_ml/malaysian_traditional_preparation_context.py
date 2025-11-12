"""
Malaysian Traditional Preparation Context Service
Comprehensive traditional Malaysian cooking methods with nutritional impact
Optimized for Malaysian cuisine with traditional wisdom and cultural context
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

class MalaysianTraditionalPreparationContext:
    """
    Comprehensive Malaysian traditional preparation context analyzer
    Specialized in Malaysian cooking methods with nutritional impact and cultural significance
    """
    
    def __init__(self):
        """Initialize Malaysian traditional preparation context analyzer"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Initialize text model for traditional preparation analysis
        self.text_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.2,  # Low temperature for consistent traditional analysis
            top_p=0.8,
            top_k=40,
            max_output_tokens=4096
        )
        
        self.output_parser = StrOutputParser()
        
        # Malaysian traditional preparation methods
        self.traditional_preparation_methods = self._load_traditional_preparation_methods()
        
        # Traditional cooking equipment
        self.traditional_equipment = self._load_traditional_equipment()
        
        # Traditional ingredient processing
        self.traditional_ingredient_processing = self._load_traditional_ingredient_processing()
        
        # Traditional food preservation
        self.traditional_food_preservation = self._load_traditional_food_preservation()
    
    def _load_traditional_preparation_methods(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian traditional preparation methods with nutritional impact"""
        return {
            "wok_hei": {
                "description": "High-heat stir-frying creating smoky flavor",
                "malaysian_name": "wok hei",
                "cultural_significance": "Chinese-Malaysian cooking technique prized for flavor",
                "nutritional_impact": {
                    "positive": ["Preserves nutrients", "Minimal oil needed", "Quick cooking retains vitamins"],
                    "negative": ["High heat may destroy some heat-sensitive vitamins", "Potential for carcinogen formation with charring"]
                },
                "best_for": ["Vegetables", "Thin meat slices", "Seafood", "Tofu"],
                "malaysian_dishes": ["Char kway teow", "Mee goreng", "Fried rice", "Stir-fried noodles"],
                "traditional_tips": [
                    "Preheat wok until smoking hot",
                    "Use high smoke point oil (peanut, palm)",
                    "Cook in small batches for even heat",
                    "Toss continuously for even cooking"
                ]
            },
            "santan_based_cooking": {
                "description": "Cooking with coconut milk base",
                "malaysian_name": "masak santan",
                "cultural_significance": "Malay and Nyonya traditional method for rich, creamy dishes",
                "nutritional_impact": {
                    "positive": ["Adds healthy fats", "Enhances flavor absorption", "Provides medium-chain triglycerides"],
                    "negative": ["High in saturated fats", "High in calories", "May increase cholesterol if consumed excessively"]
                },
                "best_for": ["Curries", "Rendang", "Sayur lodeh", "Desserts"],
                "malaysian_dishes": ["Rendang", "Sayur lodeh", "Laksa", "Kari ayam"],
                "traditional_tips": [
                    "Use fresh santan for best flavor",
                    "Simmer gently to prevent curdling",
                    "Balance with spices for depth",
                    "Add santan gradually for proper consistency"
                ]
            },
            "grilling_charcoal": {
                "description": "Grilling over charcoal fire",
                "malaysian_name": "bakar arang",
                "cultural_significance": "Traditional street food and festive cooking method",
                "nutritional_impact": {
                    "positive": ["Fat drips away", "Adds smoky antioxidants", "Creates flavorful crust"],
                    "negative": ["Potential carcinogens from charring", "Loss of some nutrients in drippings", "Heterocyclic amines formation"]
                },
                "best_for": ["Satay", "Ikan bakar", "Ayam percik", "Sambal ikan"],
                "malaysian_dishes": ["Satay", "Ikan bakar", "Ayam percik", "Sambal ikan"],
                "traditional_tips": [
                    "Use medium-hot charcoal for even cooking",
                    "Marinate meats for flavor and tenderness",
                    "Turn frequently for even cooking",
                    "Brush with santan or oil to prevent drying"
                ]
            },
            "steaming_banana_leaf": {
                "description": "Steaming food wrapped in banana leaf",
                "malaysian_name": "kukus daun pisang",
                "cultural_significance": "Indigenous and traditional method for natural flavoring",
                "nutritional_impact": {
                    "positive": ["Preserves water-soluble vitamins", "Adds phytonutrients", "Natural flavor enhancement"],
                    "negative": ["Minimal negative impact", "May slightly reduce mineral absorption"]
                },
                "best_for": ["Rice", "Fish", "Chicken", "Vegetables"],
                "malaysian_dishes": ["Nasi lemak kukus", "Ikan kukus", "Ayam kukus", "Ulam kukus"],
                "traditional_tips": [
                    "Use fresh banana leaves for best flavor",
                    "Wrap tightly to prevent steam escape",
                    "Steam over medium heat for even cooking",
                    "Serve in leaf for authentic presentation"
                ]
            },
            "bamboo_cooking": {
                "description": "Cooking in bamboo tubes over fire",
                "malaysian_name": "masak buluh",
                "cultural_significance": "Sarawak and Sabah indigenous method",
                "nutritional_impact": {
                    "positive": ["Natural flavor infusion", "Moisture retention", "Minimal nutrient loss"],
                    "negative": ["Potential for bamboo allergens", "Limited control over cooking temperature"]
                },
                "best_for": ["Rice", "Chicken", "Fish", "Vegetables"],
                "malaysian_dishes": ["Manok pansoh", "Lemang", "Pansuh", "Bamboo rice"],
                "traditional_tips": [
                    "Use fresh green bamboo for best flavor",
                    "Soak bamboo before use to prevent burning",
                    "Fill bamboo 3/4 full for expansion room",
                    "Cook over medium fire for even heat"
                ]
            },
            "fermentation": {
                "description": "Traditional fermentation for preservation and flavor",
                "malaysian_name": "penapaian",
                "cultural_significance": "Traditional preservation method with probiotic benefits",
                "nutritional_impact": {
                    "positive": ["Increases probiotics", "Enhances nutrient bioavailability", "Adds beneficial enzymes"],
                    "negative": ["High sodium content", "Potential for histamine in sensitive individuals", "May cause bloating"]
                },
                "best_for": ["Soy products", "Vegetables", "Fish", "Rice"],
                "malaysian_dishes": ["Tempeh", "Tapai", "Tauhu", "Acar"],
                "traditional_tips": [
                    "Use clean fermentation vessels",
                    "Control temperature for proper fermentation",
                    "Use salt or sugar for preservation",
                    "Ferment for appropriate time for desired flavor"
                ]
            },
            "assam_based": {
                "description": "Cooking with tamarind base for sour flavor",
                "malaysian_name": "masak asam",
                "cultural_significance": "Nyonya and Malay traditional method for tangy dishes",
                "nutritional_impact": {
                    "positive": ["Rich in antioxidants", "Aids digestion", "Adds vitamin C"],
                    "negative": ["May be high in sodium", "Acidic nature may affect sensitive stomachs", "Potential for dental erosion with excessive consumption"]
                },
                "best_for": ["Fish", "Vegetables", "Meat", "Soups"],
                "malaysian_dishes": ["Asam fish", "Asam pedas", "Sayur asam", "Gulai asam"],
                "traditional_tips": [
                    "Use good quality asam jawa for best flavor",
                    "Balance with sugar for proper sourness",
                    "Add asam gradually to taste",
                    "Combine with spices for complex flavor"
                ]
            },
            "rempeh": {
                "description": "Spice paste base for Malaysian dishes",
                "malaysian_name": "rempah",
                "cultural_significance": "Foundation of Malaysian flavor profiles",
                "nutritional_impact": {
                    "positive": ["Rich in antioxidants", "Anti-inflammatory properties", "Adds beneficial phytonutrients"],
                    "negative": ["High in sodium", "Potential for allergens", "May be high in calories with oil"]
                },
                "best_for": ["Curries", "Soups", "Marinades", "Stir-fries"],
                "malaysian_dishes": ["Rendang", "Kari", "Sambal", "Gulai"],
                "traditional_tips": [
                    "Toast spices for deeper flavor",
                    "Use stone mortar for best texture",
                    "Fry rempah in oil for preservation",
                    "Store in airtight container for freshness"
                ]
            }
        }
    
    def _load_traditional_equipment(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian traditional cooking equipment with nutritional impact"""
        return {
            "kuali": {
                "description": "Round-bottomed wok for high-heat cooking",
                "malaysian_name": "kuali",
                "cultural_significance": "Essential equipment for Malaysian cooking",
                "nutritional_impact": {
                    "positive": ["Even heat distribution", "Minimal oil needed", "Quick cooking preserves nutrients"],
                    "negative": ["Potential for metal leaching", "Requires proper seasoning"]
                },
                "traditional_tips": [
                    "Season new kuali before use",
                    "Heat gradually to prevent warping",
                    "Clean with bamboo brush for longevity",
                    "Use appropriate size for cooking quantity"
                ]
            },
            "lesung_tungku": {
                "description": "Stone mortar and pestle for grinding spices",
                "malaysian_name": "lesung batu",
                "cultural_significance": "Traditional tool for authentic rempah preparation",
                "nutritional_impact": {
                    "positive": ["Better flavor extraction", "No heat from grinding", "Preserves essential oils"],
                    "negative": ["Labor intensive", "Potential for stone contamination", "Inconsistent texture"]
                },
                "traditional_tips": [
                    "Use different stones for spices vs. wet ingredients",
                    "Clean thoroughly after each use",
                    "Dry completely before storage",
                    "Store in dry place to prevent mold"
                ]
            },
            "kukusan": {
                "description": "Traditional steamer for rice and dishes",
                "malaysian_name": "kukusan",
                "cultural_significance": "Traditional equipment for gentle cooking",
                "nutritional_impact": {
                    "positive": ["Gentle cooking preserves nutrients", "No direct heat contact", "Retains moisture"],
                    "negative": ["Longer cooking time", "Potential for uneven cooking", "May be less efficient"]
                },
                "traditional_tips": [
                    "Use sufficient water for steaming",
                    "Arrange food for even steam circulation",
                    "Check water level during cooking",
                    "Clean bamboo steamer after each use"
                ]
            },
            "pengisar": {
                "description": "Traditional coconut milk grater",
                "malaysian_name": "pemarut kelapa",
                "cultural_significance": "Essential tool for fresh coconut milk preparation",
                "nutritional_impact": {
                    "positive": ["Fresh coconut milk", "No additives", "Higher nutrient content"],
                    "negative": ["Labor intensive", "Potential for contamination", "Inconsistent extraction"]
                },
                "traditional_tips": [
                    "Use mature coconut for best yield",
                    "Grate with consistent pressure",
                    "Squeeze through clean cloth for filtering",
                    "Use immediately for best flavor"
                ]
            },
            "belanga": {
                "description": "Traditional clay pot for slow cooking",
                "malaysian_name": "belanga",
                "cultural_significance": "Traditional equipment for slow, even cooking",
                "nutritional_impact": {
                    "positive": ["Even heat distribution", "Natural flavor enhancement", "Moisture retention"],
                    "negative": ["Longer cooking time", "Potential for lead contamination", "Fragile and breakable"]
                },
                "traditional_tips": [
                    "Season new belanga before use",
                    "Heat gradually to prevent cracking",
                    "Avoid sudden temperature changes",
                    "Clean with mild soap and water"
                ]
            }
        }
    
    def _load_traditional_ingredient_processing(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian traditional ingredient processing methods"""
        return {
            "kering": {
                "description": "Sun-drying for preservation",
                "malaysian_name": "pengeringan",
                "cultural_significance": "Traditional preservation method for seasonal abundance",
                "nutritional_impact": {
                    "positive": ["Concentrates nutrients", "Natural preservation", "No additives needed"],
                    "negative": ["Potential for nutrient loss", "May develop harmful compounds", "High sodium content"]
                },
                "best_for": ["Fish", "Chilies", "Herbs", "Vegetables"],
                "malaysian_ingredients": ["Ikan kering", "Cili kering", "Ulam kering", "Sayur kering"],
                "traditional_tips": [
                    "Dry during sunny, low humidity weather",
                    "Use clean drying racks",
                    "Protect from insects and dust",
                    "Store in airtight containers"
                ]
            },
            "asinan": {
                "description": "Brining or salting for preservation",
                "malaysian_name": "pengasinan",
                "cultural_significance": "Traditional preservation method for fish and meat",
                "nutritional_impact": {
                    "positive": ["Natural preservation", "Enhances flavor", "Adds minerals"],
                    "negative": ["Very high sodium content", "Potential for nitrosamine formation", "May increase blood pressure"]
                },
                "best_for": ["Fish", "Meat", "Eggs", "Vegetables"],
                "malaysian_ingredients": ["Ikan masin", "Telur masin", "Daging masin", "Acar"],
                "traditional_tips": [
                    "Use appropriate salt concentration",
                    "Control fermentation time",
                    "Rinse before use to reduce salt",
                    "Store in cool, dry place"
                ]
            },
            "perap": {
                "description": "Smoking for preservation and flavor",
                "malaysian_name": "pengasapan",
                "cultural_significance": "Traditional preservation method for distinctive flavor",
                "nutritional_impact": {
                    "positive": ["Natural preservation", "Adds antioxidants", "Creates unique flavor"],
                    "negative": ["Potential carcinogens", "High sodium content", "May contain harmful compounds"]
                },
                "best_for": ["Fish", "Meat", "Cheese", "Nuts"],
                "malaysian_ingredients": ["Ikan salai", "Daging salai", "Babi salai", "Telur salai"],
                "traditional_tips": [
                    "Use hardwood for better flavor",
                    "Control smoking time",
                    "Maintain proper temperature",
                    "Store in cool, dry place"
                ]
            },
            "jeruk": {
                "description": "Pickling in vinegar or citrus",
                "malaysian_name": "pengerukan",
                "cultural_significance": "Traditional preservation method with probiotic benefits",
                "nutritional_impact": {
                    "positive": ["Adds probiotics", "Enhances nutrient absorption", "Natural preservation"],
                    "negative": ["High sodium content", "May cause bloating", "Potential for histamine"]
                },
                "best_for": ["Vegetables", "Fruits", "Eggs", "Fish"],
                "malaysian_ingredients": ["Acar", "Jeruk mangga", "Jeruk telur", "Jeruk ubi"],
                "traditional_tips": [
                    "Use clean, sterilized jars",
                    "Use appropriate vinegar concentration",
                    "Control fermentation time",
                    "Store in cool, dark place"
                ]
            }
        }
    
    def _load_traditional_food_preservation(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian traditional food preservation methods"""
        return {
            "seasonal_preservation": {
                "description": "Preserving seasonal abundance for year-round consumption",
                "malaysian_name": "pengawetan musiman",
                "cultural_significance": "Traditional wisdom for food security and sustainability",
                "nutritional_impact": {
                    "positive": ["Year-round nutrient availability", "Reduces food waste", "Adds beneficial compounds"],
                    "negative": ["Potential nutrient loss", "May develop harmful compounds", "High sodium content"]
                },
                "traditional_methods": ["Drying", "Salting", "Pickling", "Fermenting", "Smoking"],
                "malaysian_examples": ["Ikan kering", "Acar", "Tapai", "Ikan salai", "Jeruk"]
            },
            "natural_preservation": {
                "description": "Using natural methods without artificial additives",
                "malaysian_name": "pengawetan semulajadi",
                "cultural_significance": "Traditional wisdom for clean eating and health",
                "nutritional_impact": {
                    "positive": ["No artificial additives", "Adds beneficial compounds", "Maintains food integrity"],
                    "negative": ["Shorter shelf life", "Potential for contamination", "May develop off-flavors"]
                },
                "traditional_methods": ["Cool storage", "Root cellars", "Natural packaging", "Oil coating", "Sugar coating"],
                "malaysian_examples": ["Gula melaka", "Kaya", "Dodol", "Kuih muih", "Bubur"]
            },
            "community_preservation": {
                "description": "Community-based preservation for sharing and trading",
                "malaysian_name": "pengawetan komuniti",
                "cultural_significance": "Traditional community cooperation and food sharing",
                "nutritional_impact": {
                    "positive": ["Food diversity", "Community food security", "Cultural exchange"],
                    "negative": ["Potential for contamination", "Inconsistent quality", "Limited control"]
                },
                "traditional_methods": ["Community drying", "Shared fermentation", "Cooperative smoking", "Group preservation"],
                "malaysian_examples": ["Community tapai making", "Shared ikan salai", "Group jeruk making", "Cooperative kuih production"]
            }
        }
    
    async def analyze_malaysian_traditional_preparation_context(
        self,
        preparation_query: str,
        user_context: Optional[Dict] = None,
        malaysian_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze Malaysian traditional preparation context with nutritional impact
        
        Args:
            preparation_query: Cooking method or preparation technique to analyze
            user_context: User context for personalized analysis
            malaysian_context: Malaysian cultural context for culturally appropriate analysis
            
        Returns:
            Comprehensive traditional preparation analysis with nutritional impact
        """
        try:
            # Build traditional preparation context prompt
            preparation_prompt = self._build_traditional_preparation_prompt(
                preparation_query, user_context, malaysian_context
            )
            
            # Generate traditional preparation analysis
            message = HumanMessage(content=preparation_prompt)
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
                    "error": "Failed to parse traditional preparation response",
                    "raw_response": response_text
                }
            
            # Get traditional preparation method details
            method_details = self._get_traditional_preparation_method_details(preparation_query)
            
            # Get traditional equipment context
            equipment_context = self._get_traditional_equipment_context(preparation_query)
            
            # Get ingredient processing context
            processing_context = self._get_traditional_ingredient_processing_context(preparation_query)
            
            # Get food preservation context
            preservation_context = self._get_traditional_food_preservation_context(preparation_query)
            
            # Add nutritional impact analysis
            nutritional_impact = self._analyze_nutritional_impact(
                preparation_query, analysis, method_details
            )
            
            # Add practical traditional tips
            practical_tips = self._generate_practical_traditional_tips(
                preparation_query, analysis, user_context
            )
            
            # Add modern adaptations
            modern_adaptations = self._generate_modern_adaptations(
                preparation_query, analysis, user_context
            )
            
            return {
                "success": True,
                "preparation_query": preparation_query,
                "traditional_analysis": analysis,
                "method_details": method_details,
                "equipment_context": equipment_context,
                "processing_context": processing_context,
                "preservation_context": preservation_context,
                "nutritional_impact": nutritional_impact,
                "practical_tips": practical_tips,
                "modern_adaptations": modern_adaptations,
                "medical_disclaimer": self._get_medical_disclaimer(),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian traditional preparation context analysis failed: {str(e)}",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    def _build_traditional_preparation_prompt(
        self,
        preparation_query: str,
        user_context: Optional[Dict],
        malaysian_context: Optional[Dict]
    ) -> str:
        """Build traditional preparation context analysis prompt"""
        base_prompt = f"""
        🇲🇾 MALAYSIAN TRADITIONAL PREPARATION CONTEXT ANALYSIS 🇲🇾
        
        PREPARATION QUERY: {preparation_query}
        USER CONTEXT: {json.dumps(user_context, indent=2) if user_context else "None"}
        MALAYSIAN CONTEXT: {json.dumps(malaysian_context, indent=2) if malaysian_context else "None"}
        
        TRADITIONAL PREPARATION ANALYSIS REQUIREMENTS:
        1. METHOD IDENTIFICATION:
           - Identify specific Malaysian traditional preparation method
           - Recognize regional variations and cultural significance
           - Note traditional names and terminology
           - Identify associated Malaysian dishes and ingredients
        
        2. CULTURAL SIGNIFICANCE:
           - Explain cultural and historical context
           - Note regional and ethnic variations
           - Recognize ceremonial and festive applications
           - Identify traditional wisdom and knowledge
        
        3. TECHNICAL PROCESS:
           - Detail step-by-step traditional preparation
           - Note traditional equipment and tools required
           - Explain traditional timing and temperature control
           - Identify traditional quality indicators and techniques
        
        4. NUTRITIONAL IMPACT:
           - Analyze effect on nutrient retention and bioavailability
           - Note potential health benefits and concerns
           - Consider traditional nutritional wisdom
           - Identify potential allergens and sensitivities
        
        5. INGREDIENT PROCESSING:
           - Explain traditional ingredient preparation methods
           - Note traditional ingredient combinations and pairings
           - Identify traditional flavor enhancement techniques
           - Consider seasonal and local ingredient availability
        
        6. EQUIPMENT CONTEXT:
           - Describe traditional cooking equipment and tools
           - Explain traditional equipment maintenance and care
           - Note modern alternatives and adaptations
           - Consider equipment safety and hygiene
        
        7. PRACTICAL IMPLEMENTATION:
           - Provide practical tips for home cooking
           - Suggest modern kitchen adaptations
           - Note time and labor requirements
           - Consider accessibility and cost factors
        
        8. MODERN ADAPTATIONS:
           - Suggest modern equipment alternatives
           - Provide time-saving adaptations
           - Consider health and safety improvements
           - Maintain traditional flavors and cultural authenticity
        
        MEDICAL RESPONSIBILITY:
        - NEVER provide medical diagnoses or treatments
        - ALWAYS include medical disclaimer for health concerns
        - Focus exclusively on nutritional and cultural aspects
        - Refer to healthcare professionals for medical issues
        - Identify potential allergens and dietary conflicts
        
        Provide comprehensive traditional preparation analysis in JSON format.
        """
        
        return base_prompt
    
    def _get_medical_disclaimer(self) -> str:
        """Get standardized medical disclaimer"""
        return "🔬 This traditional preparation analysis is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Please consult a qualified healthcare professional for medical concerns, diagnoses, or treatment recommendations."
    
    def _get_traditional_preparation_method_details(self, preparation_query: str) -> Optional[Dict[str, Any]]:
        """Get details of traditional preparation method"""
        query_lower = preparation_query.lower()
        
        for method_name, method_details in self.traditional_preparation_methods.items():
            if (method_name in query_lower or 
                method_details["malaysian_name"] in query_lower or
                any(dish.lower() in query_lower for dish in method_details["malaysian_dishes"])):
                return method_details
        
        return None
    
    def _get_traditional_equipment_context(self, preparation_query: str) -> Optional[Dict[str, Any]]:
        """Get traditional equipment context for preparation method"""
        query_lower = preparation_query.lower()
        
        for equipment_name, equipment_details in self.traditional_equipment.items():
            if (equipment_name in query_lower or 
                equipment_details["malaysian_name"] in query_lower):
                return equipment_details
        
        return None
    
    def _get_traditional_ingredient_processing_context(self, preparation_query: str) -> Optional[Dict[str, Any]]:
        """Get traditional ingredient processing context"""
        query_lower = preparation_query.lower()
        
        for processing_name, processing_details in self.traditional_ingredient_processing.items():
            if (processing_name in query_lower or 
                processing_details["malaysian_name"] in query_lower or
                any(ingredient.lower() in query_lower for ingredient in processing_details["malaysian_ingredients"])):
                return processing_details
        
        return None
    
    def _get_traditional_food_preservation_context(self, preparation_query: str) -> Optional[Dict[str, Any]]:
        """Get traditional food preservation context"""
        query_lower = preparation_query.lower()
        
        for preservation_name, preservation_details in self.traditional_food_preservation.items():
            if (preservation_name in query_lower or 
                preservation_details["malaysian_name"] in query_lower):
                return preservation_details
        
        return None
    
    def _analyze_nutritional_impact(
        self,
        preparation_query: str,
        analysis: Dict,
        method_details: Optional[Dict]
    ) -> Dict[str, Any]:
        """Analyze nutritional impact of traditional preparation method"""
        nutritional_impact = {
            "nutrient_retention": {},
            "health_benefits": [],
            "health_concerns": [],
            "allergen_considerations": [],
            "cooking_safety": []
        }
        
        if method_details:
            # Add nutrient retention information
            nutritional_impact["nutrient_retention"] = method_details.get("nutritional_impact", {})
            
            # Add health benefits
            positive_impact = method_details.get("nutritional_impact", {}).get("positive", [])
            nutritional_impact["health_benefits"] = positive_impact
            
            # Add health concerns
            negative_impact = method_details.get("nutritional_impact", {}).get("negative", [])
            nutritional_impact["health_concerns"] = negative_impact
        
        # Add cooking safety considerations
        query_lower = preparation_query.lower()
        
        if "grilling" in query_lower or "bakar" in query_lower:
            nutritional_impact["cooking_safety"].extend([
                "Avoid excessive charring to reduce carcinogen formation",
                "Use medium heat rather than high heat",
                "Turn food frequently for even cooking",
                "Monitor cooking time to prevent overcooking"
            ])
        
        if "fermentation" in query_lower or "fermen" in query_lower:
            nutritional_impact["cooking_safety"].extend([
                "Use clean equipment to prevent contamination",
                "Control fermentation time and temperature",
                "Use appropriate salt concentration",
                "Store in proper conditions to prevent spoilage"
            ])
        
        if "santan" in query_lower or "coconut" in query_lower:
            nutritional_impact["cooking_safety"].extend([
                "Use fresh coconut milk to prevent spoilage",
                "Refrigerate unused coconut milk promptly",
                "Avoid reheating coconut milk multiple times",
                "Balance with vegetables for complete nutrition"
            ])
        
        return nutritional_impact
    
    def _generate_practical_traditional_tips(
        self,
        preparation_query: str,
        analysis: Dict,
        user_context: Optional[Dict]
    ) -> List[str]:
        """Generate practical traditional preparation tips"""
        tips = []
        
        # General traditional tips
        tips.extend([
            "Follow traditional techniques for authentic flavors",
            "Use fresh, high-quality ingredients for best results",
            "Respect traditional timing and temperature guidelines",
            "Practice traditional methods to develop skills and understanding"
        ])
        
        # Method-specific tips
        query_lower = preparation_query.lower()
        
        if "wok" in query_lower or "stir" in query_lower:
            tips.extend([
                "Preheat wok until smoking hot for best results",
                "Use high smoke point oil (peanut, palm) for wok cooking",
                "Cook in small batches for even heat distribution",
                "Toss continuously for even cooking and wok hei development"
            ])
        
        if "santan" in query_lower or "coconut" in query_lower:
            tips.extend([
                "Use fresh coconut milk for best flavor and nutrition",
                "Simmer gently to prevent curdling and separation",
                "Balance rich coconut milk dishes with vegetables",
                "Store coconut milk properly to maintain freshness"
            ])
        
        if "grilling" in query_lower or "bakar" in query_lower:
            tips.extend([
                "Marinate meats before grilling for flavor and tenderness",
                "Use medium heat rather than high heat to prevent burning",
                "Turn food frequently for even cooking",
                "Brush with oil or santan to prevent drying"
            ])
        
        if "steam" in query_lower or "kukus" in query_lower:
            tips.extend([
                "Use fresh banana leaves for best flavor infusion",
                "Wrap food tightly to prevent steam escape",
                "Arrange food for even steam circulation",
                "Serve in leaf for authentic presentation and flavor"
            ])
        
        # User-specific tips
        if user_context:
            dietary_restrictions = user_context.get("dietary_restrictions", [])
            
            if "low_sodium" in user_context.get("health_goals", []):
                tips.extend([
                    "Reduce salt in traditional preparations when possible",
                    "Rinse salted ingredients before use",
                    "Balance salty traditional foods with fresh vegetables",
                    "Use herbs and spices instead of salt for flavor"
                ])
            
            if "weight_loss" in user_context.get("health_goals", []):
                tips.extend([
                    "Choose grilling or steaming over frying when possible",
                    "Control portions of rich traditional dishes",
                    "Balance high-calorie traditional foods with vegetables",
                    "Use traditional methods with less oil and fat"
                ])
        
        return tips
    
    def _generate_modern_adaptations(
        self,
        preparation_query: str,
        analysis: Dict,
        user_context: Optional[Dict]
    ) -> List[str]:
        """Generate modern adaptations for traditional preparation methods"""
        adaptations = []
        
        # General modern adaptations
        adaptations.extend([
            "Use modern kitchen equipment while maintaining traditional flavors",
            "Adapt traditional methods for busy modern lifestyles",
            "Incorporate food safety principles with traditional techniques",
            "Balance traditional wisdom with modern nutritional science"
        ])
        
        # Method-specific adaptations
        query_lower = preparation_query.lower()
        
        if "wok" in query_lower or "stir" in query_lower:
            adaptations.extend([
                "Use non-stick wok or pan for easier cooking and cleanup",
                "Consider induction wok for energy efficiency",
                "Use pre-cut vegetables to reduce preparation time",
                "Adapt traditional recipes for available ingredients"
            ])
        
        if "santan" in query_lower or "coconut" in query_lower:
            adaptations.extend([
                "Use light coconut milk for lower fat content",
                "Consider coconut milk alternatives for dietary restrictions",
                "Balance traditional coconut milk dishes with plant-based options",
                "Use modern blenders for smoother coconut milk"
            ])
        
        if "grilling" in query_lower or "bakar" in query_lower:
            adaptations.extend([
                "Use indoor grill or grill pan for weather-independent cooking",
                "Consider air fryer for lower fat version of grilled foods",
                "Use meat thermometer for proper cooking temperature",
                "Adapt traditional grilling recipes for available equipment"
            ])
        
        if "steam" in query_lower or "kukus" in query_lower:
            adaptations.extend([
                "Use modern steamer for convenience and efficiency",
                "Consider microwave steaming for faster cooking",
                "Use parchment paper as alternative to banana leaves",
                "Adapt traditional steaming recipes for modern equipment"
            ])
        
        # User-specific adaptations
        if user_context:
            dietary_restrictions = user_context.get("dietary_restrictions", [])
            
            if "vegetarian" in dietary_restrictions:
                adaptations.extend([
                    "Use plant-based alternatives in traditional Malaysian dishes",
                    "Adapt traditional recipes with tempeh and tofu",
                    "Use coconut milk alternatives for dairy-free options",
                    "Maintain traditional flavors with vegetarian ingredients"
                ])
            
            if "low_fat" in user_context.get("health_goals", []):
                adaptations.extend([
                    "Use less oil in traditional Malaysian cooking methods",
                    "Choose grilling or steaming over frying",
                    "Use light coconut milk instead of full-fat versions",
                    "Balance rich traditional dishes with fresh vegetables"
                ])
        
        return adaptations

# Create singleton instance
malaysian_traditional_preparation_context = MalaysianTraditionalPreparationContext()