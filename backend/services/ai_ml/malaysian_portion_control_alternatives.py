"""
Malaysian Portion Control and Ingredient Alternatives Service
Comprehensive portion control guidance and ingredient alternatives for Malaysian cuisine
Optimized for Malaysian cuisine with traditional serving standards and local ingredient availability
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

class MalaysianPortionControlAlternatives:
    """
    Comprehensive Malaysian portion control and ingredient alternatives analyzer
    Specialized in Malaysian cuisine with traditional serving standards and local ingredient availability
    """
    
    def __init__(self):
        """Initialize Malaysian portion control and ingredient alternatives analyzer"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Initialize text model for portion control analysis
        self.text_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.2,  # Low temperature for consistent portion guidance
            top_p=0.8,
            top_k=40,
            max_output_tokens=4096
        )
        
        self.output_parser = StrOutputParser()
        
        # Malaysian portion control standards
        self.malaysian_portion_standards = self._load_malaysian_portion_standards()
        
        # Malaysian ingredient alternatives
        self.malaysian_ingredient_alternatives = self._load_malaysian_ingredient_alternatives()
        
        # Malaysian serving utensils
        self.malaysian_serving_utensils = self._load_malaysian_serving_utensils()
        
        # Malaysian visual portion guides
        self.malaysian_visual_portion_guides = self._load_malaysian_visual_portion_guides()
    
    def _load_malaysian_portion_standards(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian portion control standards"""
        return {
            "rice_portions": {
                "description": "Traditional Malaysian rice serving standards",
                "adult_male": "1.5-2 sudu (Malaysian serving spoons)",
                "adult_female": "1-1.5 sudu",
                "child_6-12": "0.75-1 sudu",
                "child_2-5": "0.5-0.75 sudu",
                "elderly": "1-1.5 sudu",
                "visual_guide": "Palm-sized portion, fits in cupped hand",
                "calorie_equivalent": "150-200 calories per cup cooked rice"
            },
            "protein_portions": {
                "description": "Traditional Malaysian protein serving standards",
                "adult_male": "1 palm-sized piece (100-150g)",
                "adult_female": "0.75-1 palm-sized piece (75-100g)",
                "child_6-12": "0.5 palm-sized piece (50-75g)",
                "child_2-5": "0.25-0.5 palm-sized piece (25-50g)",
                "elderly": "0.75-1 palm-sized piece (75-100g)",
                "visual_guide": "Size of palm, thickness of little finger",
                "calorie_equivalent": "200-300 calories per serving"
            },
            "vegetable_portions": {
                "description": "Traditional Malaysian vegetable serving standards",
                "adult_male": "1 cup cooked vegetables (80-120g)",
                "adult_female": "0.75-1 cup cooked vegetables (60-120g)",
                "child_6-12": "0.5-0.75 cup cooked vegetables (40-90g)",
                "child_2-5": "0.25-0.5 cup cooked vegetables (20-60g)",
                "elderly": "0.75-1 cup cooked vegetables (60-120g)",
                "visual_guide": "Size of fist, fits in cupped hands",
                "calorie_equivalent": "50-100 calories per serving"
            },
            "santan_portions": {
                "description": "Traditional Malaysian coconut milk serving standards",
                "adult_male": "0.5-0.75 cup (120-180ml)",
                "adult_female": "0.25-0.5 cup (60-120ml)",
                "child_6-12": "0.25 cup (60ml)",
                "child_2-5": "0.125-0.25 cup (30-60ml)",
                "elderly": "0.25-0.5 cup (60-120ml)",
                "visual_guide": "Size of traditional Malaysian coconut cup",
                "calorie_equivalent": "120-240 calories per serving"
            },
            "kuih_portions": {
                "description": "Traditional Malaysian kuih serving standards",
                "adult_male": "1-2 pieces (50-100g)",
                "adult_female": "1-2 pieces (50-100g)",
                "child_6-12": "0.5-1 piece (25-50g)",
                "child_2-5": "0.25-0.5 piece (12-25g)",
                "elderly": "0.5-1 piece (25-50g)",
                "visual_guide": "Size of traditional Malaysian kuih piece",
                "calorie_equivalent": "100-200 calories per serving"
            },
            "drink_portions": {
                "description": "Traditional Malaysian drink serving standards",
                "adult_male": "1-1.5 glasses (250-375ml)",
                "adult_female": "1-1.5 glasses (250-375ml)",
                "child_6-12": "0.75-1 glass (190-250ml)",
                "child_2-5": "0.5-0.75 glass (125-190ml)",
                "elderly": "0.75-1 glass (190-250ml)",
                "visual_guide": "Traditional Malaysian glass size",
                "calorie_equivalent": "0-150 calories per serving (water to sugary drinks)"
            }
        }
    
    def _load_malaysian_ingredient_alternatives(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian ingredient alternatives with nutritional context"""
        return {
            "coconut_milk_alternatives": {
                "description": "Alternatives to coconut milk in Malaysian cooking",
                "traditional_ingredient": "santan",
                "alternatives": [
                    {
                        "name": "light coconut milk",
                        "malaysian_name": "santan cair",
                        "nutritional_benefits": ["Lower in saturated fat", "Fewer calories", "Same creamy texture"],
                        "best_for": ["curries", "desserts", "soups"],
                        "usage_ratio": "1:1 replacement for most recipes",
                        "availability": "Widely available in Malaysian supermarkets"
                    },
                    {
                        "name": "almond milk",
                        "malaysian_name": "susu badam",
                        "nutritional_benefits": ["Lower in calories", "No saturated fat", "Adds protein"],
                        "best_for": ["desserts", "beverages", "light curries"],
                        "usage_ratio": "1:1 replacement for desserts, 1:0.75 for curries",
                        "availability": "Available in major Malaysian supermarkets and health stores"
                    },
                    {
                        "name": "cashew milk",
                        "malaysian_name": "susu gajus",
                        "nutritional_benefits": ["Creamy texture", "Lower in calories", "Adds healthy fats"],
                        "best_for": ["rich curries", "desserts", "creamy soups"],
                        "usage_ratio": "1:1 replacement for most recipes",
                        "availability": "Available in major Malaysian supermarkets and health stores"
                    },
                    {
                        "name": "evaporated milk with water",
                        "malaysian_name": "susu cair dengan air",
                        "nutritional_benefits": ["Lower in fat", "Higher in calcium", "Protein content"],
                        "best_for": ["curries", "desserts", "beverages"],
                        "usage_ratio": "1:0.5 milk to 0.5 water for coconut milk consistency",
                        "availability": "Widely available in Malaysian supermarkets"
                    }
                ]
            },
            "palm_oil_alternatives": {
                "description": "Alternatives to palm oil in Malaysian cooking",
                "traditional_ingredient": "minyak sawit",
                "alternatives": [
                    {
                        "name": "canola oil",
                        "malaysian_name": "minyak kanola",
                        "nutritional_benefits": ["Lower in saturated fat", "Higher in omega-3", "Neutral flavor"],
                        "best_for": ["general frying", "stir-frying", "baking"],
                        "usage_ratio": "1:1 replacement for most cooking",
                        "availability": "Widely available in Malaysian supermarkets"
                    },
                    {
                        "name": "sunflower oil",
                        "malaysian_name": "minyak bunga matahari",
                        "nutritional_benefits": ["Lower in saturated fat", "Higher in vitamin E", "Light flavor"],
                        "best_for": ["frying", "salad dressings", "baking"],
                        "usage_ratio": "1:1 replacement for most cooking",
                        "availability": "Widely available in Malaysian supermarkets"
                    },
                    {
                        "name": "olive oil",
                        "malaysian_name": "minyak zaitun",
                        "nutritional_benefits": ["High in monounsaturated fats", "Antioxidant properties", "Heart-healthy"],
                        "best_for": ["salad dressings", "light sautéing", "finishing drizzles"],
                        "usage_ratio": "1:1 replacement for low-heat cooking, not suitable for high-heat frying",
                        "availability": "Available in major Malaysian supermarkets and specialty stores"
                    },
                    {
                        "name": "peanut oil",
                        "malaysian_name": "minyak kacang",
                        "nutritional_benefits": ["Traditional Malaysian choice", "High smoke point", "Nutty flavor"],
                        "best_for": ["traditional Malaysian dishes", "stir-frying", "satay"],
                        "usage_ratio": "1:1 replacement for traditional Malaysian cooking",
                        "availability": "Widely available in Malaysian markets and supermarkets"
                    }
                ]
            },
            "white_rice_alternatives": {
                "description": "Alternatives to white rice in Malaysian cooking",
                "traditional_ingredient": "nasi putih",
                "alternatives": [
                    {
                        "name": "brown rice",
                        "malaysian_name": "nasi perang",
                        "nutritional_benefits": ["Higher in fiber", "More vitamins and minerals", "Lower glycemic index"],
                        "best_for": ["daily meals", "health-conscious diners", "diabetics"],
                        "usage_ratio": "1:1 replacement for most dishes",
                        "availability": "Widely available in Malaysian supermarkets and markets"
                    },
                    {
                        "name": "wild rice",
                        "malaysian_name": "nasi liar",
                        "nutritional_benefits": ["Higher in protein", "More nutrients", "Lower glycemic index"],
                        "best_for": ["health-conscious diners", "traditional dishes", "special occasions"],
                        "usage_ratio": "1:1 replacement for most dishes, may need longer cooking time",
                        "availability": "Available in Malaysian markets and specialty stores"
                    },
                    {
                        "name": "mixed grain rice",
                        "malaysian_name": "nasi campuran",
                        "nutritional_benefits": ["Balanced nutrition", "Varied texture", "Moderate glycemic index"],
                        "best_for": ["daily meals", "family dining", "balanced nutrition"],
                        "usage_ratio": "1:1 replacement for most dishes",
                        "availability": "Widely available in Malaysian supermarkets"
                    },
                    {
                        "name": "quinoa",
                        "malaysian_name": "quinoa",
                        "nutritional_benefits": ["Complete protein", "High in fiber", "Gluten-free"],
                        "best_for": ["health-conscious diners", "protein-focused meals", "gluten-free needs"],
                        "usage_ratio": "1:0.75 replacement for rice, may need extra liquid",
                        "availability": "Available in major Malaysian supermarkets and health stores"
                    }
                ]
            },
            "refined_sugar_alternatives": {
                "description": "Alternatives to refined sugar in Malaysian cooking",
                "traditional_ingredient": "gula pasir",
                "alternatives": [
                    {
                        "name": "palm sugar",
                        "malaysian_name": "gula melaka",
                        "nutritional_benefits": ["Traditional Malaysian choice", "Natural caramel flavor", "Less processing"],
                        "best_for": ["traditional kuih", "desserts", "sweet drinks"],
                        "usage_ratio": "1:1 replacement for most traditional recipes",
                        "availability": "Widely available in Malaysian markets and supermarkets"
                    },
                    {
                        "name": "coconut sugar",
                        "malaysian_name": "gula kelapa",
                        "nutritional_benefits": ["Natural sweetener", "Lower glycemic index", "Adds coconut flavor"],
                        "best_for": ["traditional desserts", "beverages", "kuih"],
                        "usage_ratio": "1:1.25 replacement (coconut sugar is less sweet than refined)",
                        "availability": "Available in Malaysian markets and specialty stores"
                    },
                    {
                        "name": "stevia",
                        "malaysian_name": "stevia",
                        "nutritional_benefits": ["Zero calories", "Natural sweetener", "Suitable for diabetics"],
                        "best_for": ["diabetics", "weight-conscious", "health-focused"],
                        "usage_ratio": "1:0.3 replacement (much sweeter than sugar)",
                        "availability": "Available in major Malaysian supermarkets and health stores"
                    },
                    {
                        "name": "date sugar",
                        "malaysian_name": "gula kurma",
                        "nutritional_benefits": ["Natural sweetener", "Contains minerals", "Traditional choice"],
                        "best_for": ["traditional desserts", "festive foods", "health-conscious"],
                        "usage_ratio": "1:1 replacement for most recipes",
                        "availability": "Available in Malaysian markets and specialty stores"
                    }
                ]
            },
            "high_sodium_sauce_alternatives": {
                "description": "Alternatives to high-sodium Malaysian sauces",
                "traditional_ingredient": "kicap, sos tiram",
                "alternatives": [
                    {
                        "name": "reduced-sodium soy sauce",
                        "malaysian_name": "kicap kurang garam",
                        "nutritional_benefits": ["Lower sodium content", "Same umami flavor", "Fermented benefits"],
                        "best_for": ["health-conscious", "hypertension", "general cooking"],
                        "usage_ratio": "1:1 replacement for most recipes",
                        "availability": "Widely available in Malaysian supermarkets"
                    },
                    {
                        "name": "homemade sambal",
                        "malaysian_name": "sambal buatan sendiri",
                        "nutritional_benefits": ["Controlled sodium", "Fresh ingredients", "Customizable spice level"],
                        "best_for": ["health-conscious", "fresh flavor preference", "sodium control"],
                        "usage_ratio": "1:1 replacement for most recipes",
                        "availability": "Made with fresh Malaysian ingredients"
                    },
                    {
                        "name": "herb and spice blends",
                        "malaysian_name": "campuran rempah",
                        "nutritional_benefits": ["No added salt", "Antioxidant properties", "Flavor variety"],
                        "best_for": ["health-conscious", "fresh flavor", "sodium control"],
                        "usage_ratio": "1:1 replacement for flavor, may need liquid adjustment",
                        "availability": "Made with fresh Malaysian herbs and spices"
                    },
                    {
                        "name": "citrus-based sauces",
                        "malaysian_name": "sos berasaskan jus limau",
                        "nutritional_benefits": ["No added salt", "Vitamin C content", "Bright flavor"],
                        "best_for": ["health-conscious", "fresh flavor", "sodium control"],
                        "usage_ratio": "1:1 replacement for flavor, may need thickening",
                        "availability": "Made with fresh Malaysian citrus and herbs"
                    }
                ]
            }
        }
    
    def _load_malaysian_serving_utensils(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian serving utensils for portion control"""
        return {
            "sudu": {
                "description": "Traditional Malaysian serving spoon",
                "size": "Approximately 15ml volume",
                "traditional_use": "Serving rice, curries, and side dishes",
                "portion_control_benefits": ["Consistent serving sizes", "Cultural authenticity", "Visual portion guide"],
                "modern_adaptations": ["Use measured sudu for precise portions", "Combine with kitchen scale for accuracy"],
                "availability": "Available in Malaysian kitchenware stores and markets"
            },
            "mangkuk": {
                "description": "Traditional Malaysian serving ladle",
                "size": "Approximately 30-45ml volume",
                "traditional_use": "Serving soups, curries, and liquid dishes",
                "portion_control_benefits": ["Consistent liquid portions", "Traditional serving method", "Cultural authenticity"],
                "modern_adaptations": ["Use measured mangkuk for precise portions", "Combine with kitchen scale for accuracy"],
                "availability": "Available in Malaysian kitchenware stores and markets"
            },
            "cawan": {
                "description": "Traditional Malaysian serving bowl",
                "size": "Approximately 200-300ml volume",
                "traditional_use": "Serving rice, soups, and mixed dishes",
                "portion_control_benefits": ["Visual portion guide", "Traditional presentation", "Cultural authenticity"],
                "modern_adaptations": ["Use standardized bowls for consistency", "Choose smaller bowls for portion control"],
                "availability": "Available in Malaysian kitchenware stores and markets"
            },
            "pinggan": {
                "description": "Traditional Malaysian serving plate",
                "size": "Approximately 20-25cm diameter",
                "traditional_use": "Serving complete meals with multiple components",
                "portion_control_benefits": ["Visual portion separation", "Traditional presentation", "Balanced meal structure"],
                "modern_adaptations": ["Use sectioned plates for balance", "Choose smaller plates for portion control"],
                "availability": "Available in Malaysian kitchenware stores and markets"
            }
        }
    
    def _load_malaysian_visual_portion_guides(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian visual portion guides"""
        return {
            "hand_guide": {
                "description": "Using hand as portion guide",
                "protein_portion": "Size of palm (without fingers)",
                "carb_portion": "Size of cupped hand (fingers together)",
                "vegetable_portion": "Size of fist",
                "fat_portion": "Size of thumb (from tip to first knuckle)",
                "benefits": ["Always available", "Personalized to individual", "Culturally appropriate"],
                "limitations": ["Not precise", "Varies with hand size", "Not suitable for all foods"]
            },
            "plate_method": {
                "description": "Visual plate method for balanced meals",
                "quarter_protein": "1/4 of plate for protein sources",
                "quarter_carbs": "1/4 of plate for carbohydrate sources",
                "half_vegetables": "1/2 of plate for vegetable sources",
                "benefits": ["Balanced nutrition", "Visual guide", "Easy to understand"],
                "malaysian_adaptation": "Replace quarter carbs with 1/3 rice and 1/6 other carbs",
                "limitations": ["Not suitable for liquid foods", "May not match traditional Malaysian meals"]
            },
            "malaysian_plate_model": {
                "description": "Traditional Malaysian plate model",
                "rice_base": "1/3 of plate (base layer)",
                "protein_portion": "1/3 of plate (main dish)",
                "vegetable_portion": "1/3 of plate (side dishes)",
                "sauce_portion": "Small portion on side",
                "benefits": ["Traditional structure", "Cultural authenticity", "Balanced nutrition"],
                "limitations": ["Higher in carbohydrates", "May not suit all dietary needs"]
            }
        }
    
    async def analyze_malaysian_portion_control_alternatives(
        self,
        food_query: str,
        user_context: Optional[Dict] = None,
        malaysian_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze Malaysian portion control and ingredient alternatives
        
        Args:
            food_query: Food item or dish to analyze
            user_context: User context for personalized analysis
            malaysian_context: Malaysian cultural context for culturally appropriate analysis
            
        Returns:
            Comprehensive portion control and ingredient alternatives analysis
        """
        try:
            # Build portion control and alternatives prompt
            portion_prompt = self._build_portion_control_alternatives_prompt(
                food_query, user_context, malaysian_context
            )
            
            # Generate portion control and alternatives analysis
            message = HumanMessage(content=portion_prompt)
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
                    "error": "Failed to parse portion control alternatives response",
                    "raw_response": response_text
                }
            
            # Get Malaysian food database info
            db_info = malaysian_food_db.find_food(food_query)
            
            # Add Malaysian portion standards
            portion_standards = self._apply_malaysian_portion_standards(
                food_query, analysis, db_info
            )
            
            # Add ingredient alternatives
            ingredient_alternatives = self._apply_malaysian_ingredient_alternatives(
                food_query, analysis, db_info
            )
            
            # Add serving utensils context
            serving_utensils = self._apply_malaysian_serving_utensils(
                food_query, analysis, db_info
            )
            
            # Add visual portion guides
            visual_guides = self._apply_malaysian_visual_portion_guides(
                food_query, analysis, db_info
            )
            
            # Add practical portion control tips
            practical_tips = self._generate_practical_portion_control_tips(
                food_query, analysis, user_context
            )
            
            # Add modern adaptations
            modern_adaptations = self._generate_modern_portion_control_adaptations(
                food_query, analysis, user_context
            )
            
            return {
                "success": True,
                "food_query": food_query,
                "portion_alternatives_analysis": analysis,
                "portion_standards": portion_standards,
                "ingredient_alternatives": ingredient_alternatives,
                "serving_utensils": serving_utensils,
                "visual_guides": visual_guides,
                "practical_tips": practical_tips,
                "modern_adaptations": modern_adaptations,
                "medical_disclaimer": self._get_medical_disclaimer(),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian portion control and alternatives analysis failed: {str(e)}",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    def _build_portion_control_alternatives_prompt(
        self,
        food_query: str,
        user_context: Optional[Dict],
        malaysian_context: Optional[Dict]
    ) -> str:
        """Build portion control and alternatives analysis prompt"""
        base_prompt = f"""
        🇲🇾 MALAYSIAN PORTION CONTROL AND INGREDIENT ALTERNATIVES 🇲🇾
        
        FOOD QUERY: {food_query}
        USER CONTEXT: {json.dumps(user_context, indent=2) if user_context else "None"}
        MALAYSIAN CONTEXT: {json.dumps(malaysian_context, indent=2) if malaysian_context else "None"}
        
        PORTION CONTROL AND ALTERNATIVES ANALYSIS REQUIREMENTS:
        1. PORTION SIZE ANALYSIS:
           - Identify appropriate Malaysian portion sizes
           - Apply Malaysian Dietary Guidelines (MDG) recommendations
           - Consider traditional Malaysian serving standards (sudu, mangkuk)
           - Account for age, gender, and activity level differences
           - Provide visual portion guides using Malaysian methods
        
        2. INGREDIENT ALTERNATIVES:
           - Identify traditional Malaysian ingredients in the dish
           - Suggest healthier alternatives with Malaysian availability
           - Consider nutritional impact of ingredient substitutions
           - Maintain traditional Malaysian flavors and cultural authenticity
           - Account for dietary restrictions and health goals
        
        3. SERVING UTENSILS CONTEXT:
           - Recommend traditional Malaysian serving utensils
           - Explain cultural significance of serving methods
           - Provide portion control benefits of traditional utensils
           - Suggest modern adaptations for convenience
           - Consider availability and accessibility of serving tools
        
        4. VISUAL PORTION GUIDES:
           - Provide Malaysian-appropriate visual portion guides
           - Explain hand-based portion methods for Malaysian context
           - Suggest plate-based portion control for Malaysian meals
           - Consider traditional Malaysian meal structure and presentation
           - Adapt visual guides for different Malaysian dish types
        
        5. PRACTICAL IMPLEMENTATION:
           - Provide practical tips for Malaysian households
           - Suggest modern kitchen adaptations for portion control
           - Consider Malaysian cooking methods and equipment
           - Account for Malaysian eating practices and cultural context
           - Provide time-saving and convenience adaptations
        
        6. NUTRITIONAL BALANCE:
           - Ensure portion control maintains nutritional adequacy
           - Balance traditional Malaysian dishes with fresh produce
           - Consider Malaysian climate and hydration needs
           - Account for traditional Malaysian meal timing and frequency
           - Provide balanced meal planning suggestions
        
        7. CULTURAL AUTHENTICITY:
           - Maintain traditional Malaysian flavors and textures
           - Respect Malaysian cultural eating practices and etiquette
           - Consider regional Malaysian variations and specialties
           - Preserve traditional Malaysian cooking methods and wisdom
           - Adapt alternatives to maintain cultural authenticity
        
        MEDICAL RESPONSIBILITY:
        - NEVER provide medical diagnoses or treatments
        - ALWAYS include medical disclaimer for health concerns
        - Focus exclusively on nutritional and portion aspects
        - Refer to healthcare professionals for medical issues
        - Identify potential allergens and dietary conflicts
        
        Provide comprehensive portion control and alternatives analysis in JSON format.
        """
        
        return base_prompt
    
    def _get_medical_disclaimer(self) -> str:
        """Get standardized medical disclaimer"""
        return "🔬 This portion control and ingredient alternatives analysis is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Please consult a qualified healthcare professional for medical concerns, diagnoses, or treatment recommendations."
    
    def _apply_malaysian_portion_standards(
        self,
        food_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply Malaysian portion standards to analysis"""
        standards = {
            "rice_portions": None,
            "protein_portions": None,
            "vegetable_portions": None,
            "santan_portions": None,
            "kuih_portions": None,
            "drink_portions": None
        }
        
        food_lower = food_query.lower()
        
        # Apply rice portion standards
        if "nasi" in food_lower or "rice" in food_lower:
            standards["rice_portions"] = self.malaysian_portion_standards["rice_portions"]
        
        # Apply protein portion standards
        if any(protein in food_lower for protein in ["ayam", "daging", "ikan", "fish", "udang", "sotong", "beef", "kambing"]):
            standards["protein_portions"] = self.malaysian_portion_standards["protein_portions"]
        
        # Apply vegetable portion standards
        if any(veg in food_lower for veg in ["sayur", "vegetable", "ulam", "kangkung", "bayam", "kacang", "timun", "terung"]):
            standards["vegetable_portions"] = self.malaysian_portion_standards["vegetable_portions"]
        
        # Apply santan portion standards
        if "santan" in food_lower or "coconut" in food_lower:
            standards["santan_portions"] = self.malaysian_portion_standards["santan_portions"]
        
        # Apply kuih portion standards
        if "kuih" in food_lower or "dessert" in food_lower:
            standards["kuih_portions"] = self.malaysian_portion_standards["kuih_portions"]
        
        # Apply drink portion standards
        if any(drink in food_lower for drink in ["teh", "air", "minuman", "jus", "kopi", "sirap"]):
            standards["drink_portions"] = self.malaysian_portion_standards["drink_portions"]
        
        return standards
    
    def _apply_malaysian_ingredient_alternatives(
        self,
        food_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply Malaysian ingredient alternatives to analysis"""
        alternatives = {
            "coconut_milk_alternatives": None,
            "palm_oil_alternatives": None,
            "white_rice_alternatives": None,
            "refined_sugar_alternatives": None,
            "high_sodium_sauce_alternatives": None
        }
        
        food_lower = food_query.lower()
        
        # Apply coconut milk alternatives
        if "santan" in food_lower or "coconut" in food_lower:
            alternatives["coconut_milk_alternatives"] = self.malaysian_ingredient_alternatives["coconut_milk_alternatives"]
        
        # Apply palm oil alternatives
        if "minyak" in food_lower or "oil" in food_lower:
            alternatives["palm_oil_alternatives"] = self.malaysian_ingredient_alternatives["palm_oil_alternatives"]
        
        # Apply white rice alternatives
        if "nasi" in food_lower or "rice" in food_lower:
            alternatives["white_rice_alternatives"] = self.malaysian_ingredient_alternatives["white_rice_alternatives"]
        
        # Apply refined sugar alternatives
        if "gula" in food_lower or "sugar" in food_lower or "manis" in food_lower:
            alternatives["refined_sugar_alternatives"] = self.malaysian_ingredient_alternatives["refined_sugar_alternatives"]
        
        # Apply high sodium sauce alternatives
        if "sos" in food_lower or "kicap" in food_lower or "sambal" in food_lower:
            alternatives["high_sodium_sauce_alternatives"] = self.malaysian_ingredient_alternatives["high_sodium_sauce_alternatives"]
        
        return alternatives
    
    def _apply_malaysian_serving_utensils(
        self,
        food_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply Malaysian serving utensils to analysis"""
        utensils = {
            "recommended_utensils": [],
            "portion_control_benefits": [],
            "cultural_significance": []
        }
        
        food_lower = food_query.lower()
        
        # General Malaysian serving utensils
        utensils["recommended_utensils"] = [
            {
                "utensil": "sudu",
                "description": "Traditional Malaysian serving spoon",
                "best_for": ["rice", "curries", "side dishes"]
            },
            {
                "utensil": "mangkuk",
                "description": "Traditional Malaysian serving ladle",
                "best_for": ["soups", "curries", "liquid dishes"]
            },
            {
                "utensil": "cawan",
                "description": "Traditional Malaysian serving bowl",
                "best_for": ["rice", "soups", "mixed dishes"]
            },
            {
                "utensil": "pinggan",
                "description": "Traditional Malaysian serving plate",
                "best_for": ["complete meals", "multiple dishes"]
            }
        ]
        
        utensils["portion_control_benefits"] = [
            "Consistent serving sizes with traditional utensils",
            "Visual portion guides with Malaysian serving methods",
            "Cultural authenticity with traditional serving practices",
            "Mindful eating with traditional Malaysian etiquette"
        ]
        
        utensils["cultural_significance"] = [
            "Traditional Malaysian serving methods reflect cultural values",
            "Serving utensils connect to Malaysian culinary heritage",
            "Proper use shows respect for Malaysian food culture",
            "Traditional serving enhances dining experience"
        ]
        
        return utensils
    
    def _apply_malaysian_visual_portion_guides(
        self,
        food_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply Malaysian visual portion guides to analysis"""
        guides = {
            "hand_guide": None,
            "plate_method": None,
            "malaysian_plate_model": None
        }
        
        food_lower = food_query.lower()
        
        # Apply hand guide
        guides["hand_guide"] = self.malaysian_visual_portion_guides["hand_guide"]
        
        # Apply plate method
        guides["plate_method"] = self.malaysian_visual_portion_guides["plate_method"]
        
        # Apply Malaysian plate model
        guides["malaysian_plate_model"] = self.malaysian_visual_portion_guides["malaysian_plate_model"]
        
        return guides
    
    def _generate_practical_portion_control_tips(
        self,
        food_query: str,
        analysis: Dict,
        user_context: Optional[Dict]
    ) -> List[str]:
        """Generate practical Malaysian portion control tips"""
        tips = []
        
        # General Malaysian portion control tips
        tips.extend([
            "Use traditional Malaysian serving utensils (sudu, mangkuk) for consistent portions",
            "Follow Malaysian Dietary Guidelines (MDG) for balanced nutrition",
            "Practice right-hand eating for mindful portion control",
            "Share dishes family-style for variety and automatic portion control"
        ])
        
        # Food-specific portion control tips
        food_lower = food_query.lower()
        
        if "nasi lemak" in food_lower:
            tips.extend([
                "Limit to 1 scoop rice with moderate sambal and ikan bilis",
                "Use smaller Malaysian serving spoon (sudu kecil) for rice portion",
                "Balance rich coconut milk with plenty of vegetables",
                "Share nasi lemak to reduce individual portions"
            ])
        
        if "char kway teow" in food_lower:
            tips.extend([
                "Request smaller portion with more vegetables",
                "Share with others for variety and portion control",
                "Balance high-heat cooking with fresh vegetables",
                "Use Malaysian plate method for balanced meal"
            ])
        
        if "sambal" in food_lower:
            tips.extend([
                "Use sambal as flavoring rather than main component",
                "Control portion to 1-2 Malaysian tablespoons",
                "Make homemade sambal to control sodium and oil",
                "Balance spicy sambal with cooling vegetables"
            ])
        
        # User-specific portion control tips
        if user_context:
            health_goals = user_context.get("health_goals", [])
            
            if "weight_loss" in health_goals:
                tips.extend([
                    "Use smaller Malaysian serving plates for automatic portion control",
                    "Fill half plate with vegetables, quarter with protein, quarter with carbs",
                    "Practice mindful eating with traditional Malaysian right-hand method",
                    "Limit high-calorie Malaysian dishes to smaller portions"
                ])
            
            if "muscle_gain" in health_goals:
                tips.extend([
                    "Increase protein portions using Malaysian palm-size guide",
                    "Add extra Malaysian protein sources to meals",
                    "Use traditional Malaysian timing for pre/post-workout nutrition",
                    "Balance protein with complex carbohydrates from Malaysian staples"
                ])
            
            if "heart_health" in health_goals:
                tips.extend([
                    "Control santan portions using Malaysian coconut cup guide",
                    "Choose grilled or steamed Malaysian options over fried",
                    "Limit high-sodium Malaysian condiments and sauces",
                    "Balance traditional Malaysian fats with fresh vegetables"
                ])
        
        return tips
    
    def _generate_modern_portion_control_adaptations(
        self,
        food_query: str,
        analysis: Dict,
        user_context: Optional[Dict]
    ) -> List[str]:
        """Generate modern Malaysian portion control adaptations"""
        adaptations = []
        
        # General modern adaptations
        adaptations.extend([
            "Use digital kitchen scales with Malaysian serving spoon measurements",
            "Pre-portion Malaysian meals into smaller containers for automatic control",
            "Apply Malaysian portion standards to modern serving plates",
            "Use modern Malaysian serving utensils with traditional portion sizes"
        ])
        
        # Food-specific modern adaptations
        food_lower = food_query.lower()
        
        if "nasi" in food_lower or "rice" in food_lower:
            adaptations.extend([
                "Use portion control containers for Malaysian rice servings",
                "Measure rice portions with Malaysian sudu equivalents",
                "Choose smaller Malaysian bowls for automatic portion control",
                "Pre-portion rice for meal prep with Malaysian standards"
            ])
        
        if "santan" in food_lower or "coconut" in food_lower:
            adaptations.extend([
                "Use spray bottles for controlled santan application",
                "Measure santan portions with Malaysian cup equivalents",
                "Choose light coconut milk alternatives for lower calories",
                "Pre-portion santan-based Malaysian dishes for meal prep"
            ])
        
        if "kuih" in food_lower or "dessert" in food_lower:
            adaptations.extend([
                "Cut Malaysian kuih into smaller portions for automatic control",
                "Use Malaysian kuih molds for consistent portion sizes",
                "Pre-portion Malaysian desserts into individual servings",
                "Balance sweet Malaysian kuih with fresh fruit portions"
            ])
        
        # User-specific modern adaptations
        if user_context:
            dietary_restrictions = user_context.get("dietary_restrictions", [])
            
            if "low_sodium" in user_context.get("health_goals", []):
                adaptations.extend([
                    "Use low-sodium Malaysian alternatives for traditional sauces",
                    "Measure sodium-containing Malaysian condiments carefully",
                    "Choose fresh Malaysian herbs over salted preserved foods",
                    "Use modern sodium tracking tools with Malaysian food database"
                ])
            
            if "vegetarian" in dietary_restrictions:
                adaptations.extend([
                    "Use Malaysian plant-based protein alternatives (tempeh, tauhu)",
                    "Adapt traditional Malaysian dishes with vegetarian ingredients",
                    "Use Malaysian vegetarian portion standards for protein",
                    "Choose Malaysian vegetarian restaurants with portion control options"
                ])
        
        return adaptations

# Create singleton instance
malaysian_portion_control_alternatives = MalaysianPortionControlAlternatives()