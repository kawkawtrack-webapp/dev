"""
Malaysian Cultural Food Insights Service
Advanced cultural food analysis with Malaysian context and medical safety
Optimized for Malaysian cuisine with traditional wisdom and cultural practices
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

class MalaysianCulturalFoodInsights:
    """
    Advanced Malaysian cultural food insights analyzer with medical safety
    Specialized in Malaysian cuisine cultural context and traditional wisdom
    """
    
    def __init__(self):
        """Initialize Malaysian cultural food insights analyzer"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Initialize text model for cultural analysis
        self.text_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.3,  # Lower temperature for consistent cultural analysis
            top_p=0.8,
            top_k=40,
            max_output_tokens=4096
        )
        
        self.output_parser = StrOutputParser()
        
        # Malaysian cultural food patterns
        self.cultural_food_patterns = self._load_malaysian_cultural_food_patterns()
        
        # Traditional food wisdom
        self.traditional_food_wisdom = self._load_traditional_food_wisdom()
        
        # Regional food specialties
        self.regional_specialties = self._load_regional_food_specialties()
        
        # Festive food traditions
        self.festive_food_traditions = self._load_festive_food_traditions()
        
        # Cultural eating practices
        self.cultural_eating_practices = self._load_cultural_eating_practices()
    
    def _load_malaysian_cultural_food_patterns(self) -> Dict[str, List[str]]:
        """Load Malaysian cultural food patterns"""
        return {
            "communal_dishes": [
                "nasi campur", "steamboat", "satay celup", "masak lemak cili api",
                "rendang", "gulai", "kari", "sup ekor", "ayam percik"
            ],
            "celebration_foods": [
                "ketupat", "lemang", "kuih raya", "biskut raya", "rendang",
                "nasi kuning", "nasi kerabu", "nasi dagang", "ayam masak merah",
                "lontong", "tapai", "puding", "kuih muih", "cendol", "ais kacang"
            ],
            "comfort_foods": [
                "congee", "bubur pulut hitam", "kaya toast", "soft boiled eggs",
                "chicken soup", "herbal tea", "barli drink", "milo",
                "warm porridge", "nasi lemak mild", "sayur lodeh"
            ],
            "street_food_culture": [
                "char kway teow", "laksa", "hokkien mee", "mee goreng mamak",
                "rojak", "cendol", "ais kacang", "teh tarik", "roti canai",
                "murtabak", "nasi lemak bungkus", "popiah", "kuih"
            ],
            "healing_foods": [
                "herbal soups", "ginger tea", "honey", "turmeric drinks",
                "barli drink", "misai kampung", "ulam", "sayur bening",
                "traditional tonics", "jamu", "air jeruk", "acar"
            ],
            "spiritual_foods": [
                "bubur asyura", "nasi kunyit", "pulut kuning", "nasi minyak",
                "kuih bakar", "tepung talam", "kuih berlauk", "lemang",
                "traditional offerings", "halal_slaughtered_meats", "prayer_foods"
            ],
            "regional_specialties": [
                "penang_nyonya", "kelantan_east_coast", "sabah_indigenous",
                "sarawak_bidayuh", "johor_southern", "melaka_portuguese",
                "perak_royal", "pahang_cameron_highlands", "negeri_sembilan"
            ]
        }
    
    def _load_traditional_food_wisdom(self) -> Dict[str, Dict[str, Any]]:
        """Load traditional Malaysian food wisdom with health context"""
        return {
            "food_balance_principles": {
                "description": "Traditional Malaysian food balance principles",
                "wisdom": [
                    "Balance hot (yang) and cold (yin) foods",
                    "Include all six tastes: sweet, sour, salty, bitter, pungent, bland",
                    "Combine different textures and cooking methods",
                    "Eat according to season and body constitution"
                ],
                "health_benefits": [
                    "Optimal digestion and nutrient absorption",
                    "Reduced food cravings and overeating",
                    "Improved energy and mood balance",
                    "Enhanced immune system function"
                ],
                "practical_implementation": [
                    "Include variety of colors and flavors in meals",
                    "Balance heavy dishes with light accompaniments",
                    "Eat slowly and mindfully",
                    "Follow traditional meal timing (breakfast 7-9am, lunch 12-2pm)"
                ]
            },
            "seasonal_eating_wisdom": {
                "description": "Traditional Malaysian seasonal eating wisdom",
                "wisdom": [
                    "Monsoon season (Nov-Mar): Eat warming, nourishing foods",
                    "Dry season (Apr-Oct): Enjoy cooling, hydrating foods",
                    "Transition periods: Adjust diet gradually with seasonal changes",
                    "Local produce: Emphasize seasonal fruits and vegetables"
                ],
                "health_benefits": [
                    "Alignment with natural body rhythms",
                    "Enhanced immunity to seasonal illnesses",
                    "Optimal nutrient availability and absorption",
                    "Reduced environmental impact of food choices"
                ],
                "practical_implementation": [
                    "Follow traditional Malaysian food calendars",
                    "Preserve seasonal abundance through traditional methods",
                    "Adjust recipes based on seasonal ingredient availability",
                    "Participate in seasonal food festivals and celebrations"
                ]
            },
            "food_combination_wisdom": {
                "description": "Traditional Malaysian food combination wisdom",
                "wisdom": [
                    "Protein-carb-fat balance in each meal",
                    "Complementary flavor combinations (sweet-sour, salty-bitter)",
                    "Digestive aid through proper food sequencing",
                    "Nutrient absorption enhancement through traditional pairings"
                ],
                "health_benefits": [
                    "Improved digestion and nutrient assimilation",
                    "Reduced digestive discomfort and bloating",
                    "Enhanced flavor satisfaction with smaller portions",
                    "Balanced energy release throughout the day"
                ],
                "practical_implementation": [
                    "Follow traditional Malaysian meal structure (rice, dish, vegetable)",
                    "Use traditional condiments (sambal, acar) for balance",
                    "Include herbal teas and digestive aids with rich meals",
                    "Practice proper food sequencing (soup first, then main dish)"
                ]
            },
            "cooking_method_wisdom": {
                "description": "Traditional Malaysian cooking method wisdom",
                "wisdom": [
                    "Wok hei: High-heat quick cooking preserves nutrients",
                    "Steaming: Gentle cooking maintains food integrity",
                    "Grilling: Fat reduction and smoky flavor enhancement",
                    "Banana leaf: Natural flavor infusion and moisture retention",
                    "Bamboo: Earthy flavors and traditional preservation"
                ],
                "health_benefits": [
                    "Maximum nutrient retention and bioavailability",
                    "Reduced formation of harmful compounds",
                    "Enhanced flavor without excessive additives",
                    "Traditional food safety and preservation"
                ],
                "practical_implementation": [
                    "Choose appropriate cooking method for each ingredient",
                    "Use traditional Malaysian cooking utensils and techniques",
                    "Balance modern convenience with traditional wisdom",
                    "Preserve and share traditional cooking knowledge"
                ]
            }
        }
    
    def _load_regional_food_specialties(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian regional food specialties with cultural context"""
        return {
            "penang": {
                "description": "Penang Nyonya and Chinese-Malaysian cuisine",
                "specialties": [
                    "char kway teow", "assam laksa", "hokkien mee", "lor bak",
                    "kaya toast", "popiah", "chendol", "teochew porridge"
                ],
                "cultural_context": "Peranakan Chinese and Malay fusion with Thai influences",
                "traditional_techniques": ["wok hei", "fermentation", "preservation"],
                "health_considerations": ["Often high in oil and sodium", "Balance with vegetables"]
            },
            "kelantan": {
                "description": "East Coast Malay cuisine with Thai influences",
                "specialties": [
                    "nasi kerabu", "nasi dagang", "ayam percik", "nasi tumpang",
                    "akok", "gulai ikan", "ketupat palas", "jala masin"
                ],
                "cultural_context": "Traditional Malay with sweet and sour flavors",
                "traditional_techniques": ["grilling", "steaming", "banana leaf wrapping"],
                "health_considerations": ["Often coconut milk rich", "Balance with fresh vegetables"]
            },
            "sabah": {
                "description": "Indigenous Borneo cuisine with unique ingredients",
                "specialties": [
                    "hinava", "ambuyat", "nasi kuning", "nasi manok",
                    "pinasakan", "tuhau", "linong", "bosou"
                ],
                "cultural_context": "Indigenous Kadazandusun and Murut traditions",
                "traditional_techniques": ["bamboo cooking", "jungle foraging", "natural preservation"],
                "health_considerations": ["High in protein and unique nutrients", "Sustainable practices"]
            },
            "sarawak": {
                "description": "Bidayuh and Iban indigenous cuisine",
                "specialties": [
                    "manok pansoh", "kolo mee", "sarawak laksa", "terung asam",
                    "kasam ikan", "pansuh", "selor lada", "midin"
                ],
                "cultural_context": "Indigenous traditions with Chinese and Malay influences",
                "traditional_techniques": ["bamboo cooking", "natural fermentation", "forest foraging"],
                "health_considerations": ["Unique probiotic sources", "Sustainable protein sources"]
            },
            "johor": {
                "description": "Southern Malay cuisine with Singaporean influences",
                "specialties": [
                    "laksa johor", "mee bandung", "nasi briyani", "kacang pool",
                    "otak-otak", "soto", "telur pindang", "pau"
                ],
                "cultural_context": "Malay cuisine with Indian and Arab influences",
                "traditional_techniques": ["slow cooking", "spice blending", "dum preparation"],
                "health_considerations": ["Rich in spices and ghee", "Balance with fresh ingredients"]
            },
            "melaka": {
                "description": "Historical Portuguese-Malay fusion cuisine",
                "specialties": [
                    "asam pedas", "cendol", "satay celup", "devil's curry",
                    "ikan bakar", "sambal udang", "itik tim", "brek custard"
                ],
                "cultural_context": "Historical trading port influences",
                "traditional_techniques": ["slow cooking", "preservation", "spice trading"],
                "health_considerations": ["Unique spice combinations", "Historical preservation methods"]
            }
        }
    
    def _load_festive_food_traditions(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian festive food traditions with cultural context"""
        return {
            "hari_raya": {
                "description": "Eid al-Fitr celebration foods",
                "traditional_foods": [
                    "rendang", "ketupat", "lemang", "satay", "nasi minyak",
                    "kuih raya", "biskut arab", "dodol", "serunding"
                ],
                "cultural_significance": "Religious celebration with family and community",
                "symbolism": [
                    "Rendang: Patience and perseverance",
                    "Ketupat: Unity and forgiveness",
                    "Lemang: Humility and gratitude",
                    "Satay: Sharing and community"
                ],
                "health_considerations": [
                    "Rich foods eaten in moderation after fasting",
                    "Balance between celebration and health",
                    "Share foods with neighbors and community"
                ]
            },
            "chinese_new_year": {
                "description": "Lunar New Year celebration foods",
                "traditional_foods": [
                    "yee sang", "nian gao", "bak kwa", "mandarin oranges",
                    "pineapple tarts", "love letters", "ang pow", "kuih kapit"
                ],
                "cultural_significance": "Prosperity and family reunion",
                "symbolism": [
                    "Yee sang: Prosperity and abundance",
                    "Nian gao: Higher position and progress",
                    "Mandarin oranges: Wealth and luck",
                    "Bak kwa: Family unity and togetherness"
                ],
                "health_considerations": [
                    "Moderate sugary foods and drinks",
                    "Balance traditional foods with fresh fruits",
                    "Practice mindful eating during celebrations"
                ]
            },
            "deepavali": {
                "description": "Festival of lights celebration foods",
                "traditional_foods": [
                    "murukku", "ladoo", "payasam", "ghee rice", "vadai",
                    "athirasam", "jalebi", "mysore pak", "halwa"
                ],
                "cultural_significance": "Light over darkness and good over evil",
                "symbolism": [
                    "Murukku: Strength and protection",
                    "Ladoo: Sweetness and happiness",
                    "Payasam: Purity and devotion",
                    "Ghee: Prosperity and purity"
                ],
                "health_considerations": [
                    "Plant-based protein sources",
                    "Natural sweeteners over refined sugar",
                    "Balanced spice combinations for digestion"
                ]
            },
            "christmas": {
                "description": "Christian celebration with Malaysian adaptations",
                "traditional_foods": [
                    "fruit cake", "roast chicken", "log cake", "gingerbread",
                    "turkey ham", "christmas cookies", "pudding", "candy cane"
                ],
                "cultural_significance": "Religious celebration with Western influences",
                "symbolism": [
                    "Fruit cake: Abundance and sharing",
                    "Roast chicken: Family gathering",
                    "Log cake: Journey and tradition"
                ],
                "health_considerations": [
                    "Balance traditional and adapted foods",
                    "Moderate rich celebration foods",
                    "Include fresh tropical fruits"
                ]
            }
        }
    
    def _load_cultural_eating_practices(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian cultural eating practices with health context"""
        return {
            "communal_eating": {
                "description": "Sharing meals with family and community",
                "practices": [
                    "Eating from shared dishes with right hand",
                    "Serving elders and guests first",
                    "Passing dishes around the table",
                    "Sharing food during celebrations and gatherings"
                ],
                "health_benefits": [
                    "Portion control through shared serving",
                    "Social connection and emotional support",
                    "Exposure to variety of foods and nutrients",
                    "Mindful eating through social interaction"
                ],
                "cultural_significance": "Malay and Islamic cultural values",
                "practical_implementation": [
                    "Use communal serving platters for variety",
                    "Practice right-hand eating with proper washing",
                    "Express gratitude before and after meals",
                    "Share leftovers with neighbors and community"
                ]
            },
            "right_hand_eating": {
                "description": "Traditional Islamic practice of eating with right hand",
                "practices": [
                    "Using right hand for eating and drinking",
                    "Left hand used for hygiene and other purposes",
                    "Proper hand washing before and after meals",
                    "Respecting food cleanliness and Islamic traditions"
                ],
                "health_benefits": [
                    "Improved hygiene and food safety",
                    "Mindful eating through physical restriction",
                    "Cultural and religious satisfaction",
                    "Reduced risk of food contamination"
                ],
                "cultural_significance": "Islamic religious practice",
                "practical_implementation": [
                    "Practice proper right-hand eating technique",
                    "Use appropriate serving utensils",
                    "Wash hands thoroughly before meals",
                    "Respect cultural and religious guidelines"
                ]
            },
            "seasonal_eating": {
                "description": "Following traditional Malaysian seasonal eating patterns",
                "practices": [
                    "Monsoon season: Warming, nourishing foods",
                    "Dry season: Cooling, hydrating foods",
                    "Fruit seasons: Emphasizing seasonal produce",
                    "Traditional food preservation and storage"
                ],
                "health_benefits": [
                    "Alignment with natural body rhythms",
                    "Enhanced immunity to seasonal illnesses",
                    "Optimal nutrient availability and absorption",
                    "Reduced environmental impact of food choices"
                ],
                "cultural_significance": "Traditional wisdom and environmental harmony",
                "practical_implementation": [
                    "Follow traditional Malaysian food calendars",
                    "Preserve seasonal abundance through traditional methods",
                    "Participate in seasonal food festivals",
                    "Adjust recipes based on seasonal ingredient availability"
                ]
            },
            "festive_eating": {
                "description": "Traditional Malaysian festive eating practices",
                "practices": [
                    "Preparing special dishes for celebrations",
                    "Sharing foods with family and community",
                    "Following traditional food preparation methods",
                    "Participating in community food distributions"
                ],
                "health_benefits": [
                    "Social connection and emotional support",
                    "Cultural preservation and identity maintenance",
                    "Moderation through traditional portion practices",
                    "Community support and sharing economy"
                ],
                "cultural_significance": "Religious and cultural celebration",
                "practical_implementation": [
                    "Prepare traditional festive dishes with care",
                    "Share celebration foods with neighbors and community",
                    "Practice moderation during festive eating",
                    "Maintain traditional food preparation methods"
                ]
            },
            "mindful_eating": {
                "description": "Traditional Malaysian mindful eating practices",
                "practices": [
                    "Expressing gratitude before and after meals",
                    "Eating slowly and chewing thoroughly",
                    "Focusing on food flavors and textures",
                    "Avoiding distractions during meals"
                ],
                "health_benefits": [
                    "Improved digestion and nutrient absorption",
                    "Reduced overeating and digestive discomfort",
                    "Enhanced satisfaction with smaller portions",
                    "Stress reduction and improved mental clarity"
                ],
                "cultural_significance": "Traditional wisdom and respect for food",
                "practical_implementation": [
                    "Practice traditional Malaysian eating etiquette",
                    "Express gratitude for food and cooks",
                    "Eat slowly and mindfully, savoring flavors",
                    "Avoid wastage through mindful portion control"
                ]
            }
        }
    
    async def analyze_malaysian_cultural_food_insights(
        self,
        food_query: str,
        user_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze Malaysian cultural food insights with medical safety
        
        Args:
            food_query: Food item or dish to analyze
            user_context: User dietary preferences, restrictions, and health context
            
        Returns:
            Comprehensive cultural food insights with Malaysian context
        """
        try:
            # Build Malaysian cultural context
            cultural_context = self._build_malaysian_cultural_context(user_context)
            
            # Analyze food with cultural context
            analysis_prompt = f"""
            {cultural_context}
            
            MALAYSIAN CULTURAL FOOD INSIGHTS ANALYSIS TASK:
            Analyze this Malaysian food with cultural expertise:
            
            "{food_query}"
            
            1. CULTURAL SIGNIFICANCE:
               - Identify cultural and religious significance
               - Note traditional and modern cultural contexts
               - Recognize regional variations and specialties
               - Identify festive or daily meal context
            
            2. TRADITIONAL WISDOM:
               - Extract traditional food wisdom and health benefits
               - Note traditional preparation methods and their impact
               - Identify traditional ingredient combinations and pairings
               - Recognize traditional serving and eating practices
            
            3. REGIONAL CONTEXT:
               - Identify regional origins and variations
               - Note regional cultural influences and adaptations
               - Recognize local ingredient availability and substitutions
               - Identify regional specialty status and popularity
            
            4. COMMUNAL ASPECTS:
               - Note communal eating and sharing practices
               - Identify social and cultural gathering contexts
               - Recognize traditional serving and presentation methods
               - Note community food sharing and distribution practices
            
            5. HEALTH WISDOM:
               - Extract traditional health benefits and considerations
               - Note traditional nutritional wisdom and balance principles
               - Identify traditional remedies and therapeutic uses
               - Note seasonal and environmental health considerations
            
            6. PRACTICAL INSIGHTS:
               - Provide culturally appropriate preparation suggestions
               - Suggest traditional serving and eating practices
               - Note ingredient substitutions based on local availability
               - Provide storage and preservation methods for Malaysian climate
            
            MEDICAL RESPONSIBILITY:
            - NEVER provide medical diagnoses or treatments
            - ALWAYS include medical disclaimer for health concerns
            - Focus exclusively on cultural and nutritional aspects
            - Refer to healthcare professionals for medical issues
            - Identify potential allergens and dietary conflicts
            
            Provide comprehensive cultural insights in JSON format.
            """
            
            message = HumanMessage(content=analysis_prompt)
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
                    "error": "Failed to parse cultural insights response",
                    "raw_response": response_text
                }
            
            # Get Malaysian food database info
            db_info = malaysian_food_db.find_food(food_query)
            
            # Add database cultural context
            if db_info:
                analysis.setdefault("database_cultural_context", {}).update({
                    "cultural_significance": db_info.cultural_significance,
                    "region": db_info.region,
                    "traditional_pairing": db_info.traditional_pairing,
                    "street_food": db_info.street_food,
                    "festive_food": db_info.festive_food
                })
            
            # Add regional specialties context
            regional_context = self._get_regional_cultural_context(food_query)
            if regional_context:
                analysis["regional_specialties"] = regional_context
            
            # Add festive traditions context
            festive_context = self._get_festive_cultural_context(food_query)
            if festive_context:
                analysis["festive_traditions"] = festive_context
            
            # Add cultural eating practices
            eating_practices = self._get_cultural_eating_practices_context(food_query)
            if eating_practices:
                analysis["cultural_eating_practices"] = eating_practices
            
            # Add traditional wisdom
            traditional_wisdom = self._get_traditional_wisdom_context(food_query)
            if traditional_wisdom:
                analysis["traditional_wisdom"] = traditional_wisdom
            
            # Add practical insights
            practical_insights = self._generate_practical_cultural_insights(
                food_query, analysis, user_context
            )
            if practical_insights:
                analysis["practical_insights"] = practical_insights
            
            # Add medical safety checks
            medical_safety = self._add_medical_safety_checks(
                food_query, analysis, user_context
            )
            if medical_safety:
                analysis["medical_safety"] = medical_safety
            
            return {
                "success": True,
                "food_query": food_query,
                "cultural_insights": analysis,
                "medical_disclaimer": self._get_medical_disclaimer(),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian cultural food insights analysis failed: {str(e)}",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    def _build_malaysian_cultural_context(self, user_context: Optional[Dict]) -> str:
        """Build Malaysian cultural context for food analysis"""
        base_context = """
        🇲🇾 MALAYSIAN CULTURAL FOOD INSIGHTS 🇲🇾
        
        CULTURAL EXPERTISE:
        - Deep understanding of Malaysian food culture and traditions
        - Knowledge of regional specialties and variations
        - Familiarity with festive food traditions and practices
        - Understanding of religious and cultural dietary requirements
        - Awareness of traditional food wisdom and health practices
        
        ANALYSIS SCOPE:
        - Cultural significance and traditional context
        - Regional variations and specialties
        - Traditional wisdom and health benefits
        - Communal eating and social practices
        - Festive traditions and celebrations
        - Practical cultural implementation suggestions
        
        MEDICAL RESPONSIBILITY:
        - NEVER provide medical diagnoses or treatments
        - ALWAYS include medical disclaimer for health concerns
        - Focus exclusively on cultural and nutritional aspects
        - Refer to healthcare professionals for medical issues
        - Identify potential allergens and dietary conflicts
        """
        
        if user_context:
            base_context += f"\n\nUSER CONTEXT:\n{json.dumps(user_context, indent=2)}"
        
        return base_context
    
    def _get_medical_disclaimer(self) -> str:
        """Get standardized medical disclaimer"""
        return "⚕️ I am not qualified to provide medical advice. Please consult a healthcare professional for medical concerns, diagnoses, or treatment recommendations."
    
    def _get_regional_cultural_context(self, food_query: str) -> Optional[Dict[str, Any]]:
        """Get regional cultural context for food"""
        food_lower = food_query.lower()
        
        for region, region_data in self.regional_specialties.items():
            if any(specialty.lower() in food_lower for specialty in region_data["specialties"]):
                return {
                    "region": region,
                    "description": region_data["description"],
                    "cultural_context": region_data["cultural_context"],
                    "traditional_techniques": region_data["traditional_techniques"],
                    "health_considerations": region_data["health_considerations"]
                }
        
        return None
    
    def _get_festive_cultural_context(self, food_query: str) -> Optional[Dict[str, Any]]:
        """Get festive cultural context for food"""
        food_lower = food_query.lower()
        
        for festival, festival_data in self.festive_food_traditions.items():
            if any(food.lower() in food_lower for food in festival_data["traditional_foods"]):
                return {
                    "festival": festival,
                    "description": festival_data["description"],
                    "cultural_significance": festival_data["cultural_significance"],
                    "symbolism": festival_data["symbolism"],
                    "health_considerations": festival_data["health_considerations"]
                }
        
        return None
    
    def _get_cultural_eating_practices_context(self, food_query: str) -> Optional[Dict[str, Any]]:
        """Get cultural eating practices context for food"""
        food_lower = food_query.lower()
        
        for practice, practice_data in self.cultural_eating_practices.items():
            if food_lower in ["communal", "shared", "family", "celebration"]:
                return {
                    "practice": practice,
                    "description": practice_data["description"],
                    "practices": practice_data["practices"],
                    "health_benefits": practice_data["health_benefits"],
                    "cultural_significance": practice_data["cultural_significance"],
                    "practical_implementation": practice_data["practical_implementation"]
                }
        
        return None
    
    def _get_traditional_wisdom_context(self, food_query: str) -> Optional[Dict[str, Any]]:
        """Get traditional wisdom context for food"""
        food_lower = food_query.lower()
        
        for wisdom, wisdom_data in self.traditional_food_wisdom.items():
            if any(keyword in food_lower for keyword in 
                  [wisdom, wisdom_data.get("description", "")]):
                return {
                    "wisdom_type": wisdom,
                    "description": wisdom_data["description"],
                    "wisdom": wisdom_data["wisdom"],
                    "health_benefits": wisdom_data["health_benefits"],
                    "practical_implementation": wisdom_data["practical_implementation"]
                }
        
        return None
    
    def _generate_practical_cultural_insights(
        self,
        food_query: str,
        analysis: Dict,
        user_context: Optional[Dict]
    ) -> List[str]:
        """Generate practical Malaysian cultural food insights"""
        insights = []
        
        # General cultural insights
        insights.extend([
            "Practice gratitude before and after meals with Malaysian cultural context",
            "Use right hand for eating following Islamic traditions",
            "Share Malaysian dishes with family and community for social connection",
            "Follow traditional Malaysian serving etiquette and practices"
        ])
        
        # Food-specific insights
        food_lower = food_query.lower()
        
        if "nasi lemak" in food_lower:
            insights.extend([
                "Enjoy nasi lemak as traditional breakfast with family",
                "Balance rich coconut milk with vegetables and ulam",
                "Practice portion control with Malaysian serving standards"
            ])
        
        if "char kway teow" in food_lower:
            insights.extend([
                "Appreciate wok hei technique in Malaysian street food culture",
                "Balance high-heat cooking with fresh vegetables",
                "Enjoy as communal meal with shared condiments"
            ])
        
        if "rendang" in food_lower:
            insights.extend([
                "Prepare rendang with patience following traditional slow-cooking methods",
                "Share during festive occasions like Hari Raya",
                "Balance rich meat dish with rice and vegetables"
            ])
        
        if "satay" in food_lower:
            insights.extend([
                "Enjoy satay as social food with peanut sauce and cucumber",
                "Practice communal grilling and sharing traditions",
                "Balance protein with fresh vegetables and herbs"
            ])
        
        # User-specific insights
        if user_context:
            dietary_restrictions = user_context.get("dietary_restrictions", [])
            
            if "halal" in dietary_restrictions:
                insights.extend([
                    "Ensure all Malaysian dishes follow halal preparation methods",
                    "Choose certified halal ingredients and products",
                    "Avoid non-halal additives and processed foods"
                ])
            
            if "vegetarian" in dietary_restrictions:
                insights.extend([
                    "Explore traditional Malaysian vegetarian dishes like tempeh and tofu",
                    "Include Malaysian legumes and vegetables for protein",
                    "Choose Malaysian dishes with vegetable-based curries"
                ])
            
            if "low_sodium" in user_context.get("health_goals", []):
                insights.extend([
                    "Request 'kurang masin' (less salty) for Malaysian dishes",
                    "Choose fresh Malaysian herbs over processed sauces",
                    "Enjoy naturally flavorful Malaysian dishes without excess salt"
                ])
        
        return insights
    
    def _add_medical_safety_checks(
        self,
        food_query: str,
        analysis: Dict,
        user_context: Optional[Dict]
    ) -> Dict[str, Any]:
        """Add medical safety checks for Malaysian food insights"""
        medical_safety = {
            "allergen_warnings": [],
            "dietary_restriction_conflicts": [],
            "health_considerations": [],
            "medical_disclaimer": self._get_medical_disclaimer()
        }
        
        # Check for common allergens in Malaysian dishes
        allergen_mapping = {
            "peanuts": ["satay", "gado-gado", "kuih", "sauce"],
            "shellfish": ["laksa", "char kway teow", "curry mee", "seafood"],
            "soy": ["tempeh", "tauhu", "sauce", "tofu"],
            "gluten": ["roti canai", "nasi lemak", "kuih", "noodles"],
            "dairy": ["teh tarik", "cendol", "kuih", "desserts"]
        }
        
        food_lower = food_query.lower()
        
        # Check allergens
        for allergen, associated_foods in allergen_mapping.items():
            if any(food in food_lower for food in associated_foods):
                medical_safety["allergen_warnings"].append({
                    "allergen": allergen,
                    "associated_foods": associated_foods,
                    "warning": f"Contains {allergen} - potential allergen"
                })
        
        # Check dietary restrictions
        if user_context:
            restrictions = user_context.get("dietary_restrictions", [])
            
            # Check for non-halal ingredients
            non_halal_ingredients = ["pork", "bacon", "ham", "alcohol"]
            found_non_halal = [ing for ing in non_halal_ingredients if ing in food_lower]
            if found_non_halal and "halal" in restrictions:
                medical_safety["dietary_restriction_conflicts"].append({
                    "restriction": "halal",
                    "conflict": "Contains non-halal ingredients",
                    "conflicting_ingredients": found_non_halal
                })
            
            # Check for vegetarian restrictions
            meat_ingredients = ["chicken", "beef", "mutton", "pork", "seafood"]
            found_meat = [ing for ing in meat_ingredients if ing in food_lower]
            if found_meat and "vegetarian" in restrictions:
                medical_safety["dietary_restriction_conflicts"].append({
                    "restriction": "vegetarian",
                    "conflict": "Contains meat ingredients",
                    "conflicting_ingredients": found_meat
                })
        
        # Add general health considerations
        medical_safety["health_considerations"] = [
            "This analysis is for cultural and nutritional information only",
            "Consult healthcare professional for medical concerns",
            "Follow Malaysian Dietary Guidelines for balanced nutrition",
            "Consider portion control for traditional Malaysian dishes",
            "Balance rich Malaysian dishes with vegetables and fruits"
        ]
        
        return medical_safety

# Create singleton instance
malaysian_cultural_food_insights = MalaysianCulturalFoodInsights()