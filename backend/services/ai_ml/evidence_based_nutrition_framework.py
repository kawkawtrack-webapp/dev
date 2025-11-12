"""
Evidence-Based Nutrition Framework for Malaysian Cuisine
Comprehensive nutritional analysis based on peer-reviewed research and Malaysian Dietary Guidelines
Optimized for Malaysian cuisine with scientific evidence and cultural context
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

class EvidenceBasedNutritionFramework:
    """
    Evidence-based nutrition framework for Malaysian cuisine
    Comprehensive nutritional analysis based on peer-reviewed research and Malaysian Dietary Guidelines
    """
    
    def __init__(self):
        """Initialize evidence-based nutrition framework"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Initialize text model for evidence-based analysis
        self.text_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.1,  # Very low temperature for evidence-based consistency
            top_p=0.8,
            top_k=40,
            max_output_tokens=4096
        )
        
        self.output_parser = StrOutputParser()
        
        # Evidence-based nutrition patterns
        self.evidence_based_patterns = self._load_evidence_based_patterns()
        
        # Malaysian Dietary Guidelines
        self.malaysian_dietary_guidelines = self._load_malaysian_dietary_guidelines()
        
        # Peer-reviewed research database
        self.peer_reviewed_research = self._load_peer_reviewed_research()
        
        # Nutritional science principles
        self.nutritional_science_principles = self._load_nutritional_science_principles()
    
    def _load_evidence_based_patterns(self) -> Dict[str, Dict[str, Any]]:
        """Load evidence-based nutrition patterns for Malaysian cuisine"""
        return {
            "macronutrient_balance": {
                "description": "Evidence-based macronutrient balance principles",
                "research": [
                    "WHO/FAO macronutrient distribution guidelines",
                    "Malaysian Dietary Guidelines (MDG) 2020 recommendations",
                    "Institute for Medical Research (IMR) Malaysia studies",
                    "Southeast Asian Nutrition Surveys (SEANUTS) data"
                ],
                "principles": [
                    "45-65% carbohydrates from total calories",
                    "15-25% protein from total calories",
                    "20-35% fat from total calories",
                    "Adjust based on age, gender, activity level"
                ],
                "malaysian_considerations": [
                    "Higher carbohydrate needs for tropical climate",
                    "Protein quality considerations for Malaysian diets",
                    "Fat source preferences (plant vs. animal) in Malaysian cuisine"
                ]
            },
            "micronutrient_adequacy": {
                "description": "Evidence-based micronutrient adequacy principles",
                "research": [
                    "WHO micronutrient requirements",
                    "Malaysian National Health and Morbidity Survey (NHMS)",
                    "Southeast Asian micronutrient deficiency studies",
                    "Local food composition analysis from Malaysian Food Composition Database"
                ],
                "common_deficiencies": [
                    "Iron deficiency (anemia) - especially in women and children",
                    "Vitamin D deficiency - due to tropical climate and indoor lifestyle",
                    "Calcium deficiency - particularly in elderly",
                    "Iodine deficiency - in certain inland regions",
                    "Vitamin A deficiency - in low-income groups"
                ],
                "malaysian_food_sources": [
                    "Iron: tempeh, ikan bilis, green leafy vegetables",
                    "Vitamin D: fatty fish, egg yolk, fortified foods",
                    "Calcium: ikan bilis, dairy products, green vegetables",
                    "Iodine: seafood, iodized salt, seaweed"
                ]
            },
            "food_combination_synergy": {
                "description": "Evidence-based food combination synergy principles",
                "research": [
                    "Protein complementarity studies",
                    "Iron absorption enhancement research",
                    "Antioxidant synergy research",
                    "Glycemic index combination studies"
                ],
                "principles": [
                    "Combine plant proteins (rice, legumes) for complete amino acid profile",
                    "Add vitamin C sources to enhance iron absorption",
                    "Combine antioxidants for synergistic health effects",
                    "Balance high and low glycemic index foods"
                ],
                "malaysian_applications": [
                    "Rice + lentils/beans for complete protein",
                    "Sambal + ulam (local herbs) for enhanced nutrient absorption",
                    "Teh tarik + kaya toast for balanced energy release",
                    "Nasi lemak + vegetables for balanced meal"
                ]
            },
            "traditional_preparation_nutrition": {
                "description": "Evidence-based traditional preparation nutrition impact",
                "research": [
                    "Cooking method nutrient retention studies",
                    "Traditional fermentation nutrition research",
                    "Spice bioavailability studies",
                    "Food safety and nutrition preservation research"
                ],
                "methods": [
                    "Steaming: Retains water-soluble vitamins (B, C)",
                    "Grilling: Reduces fat content, adds antioxidants",
                    "Fermentation: Enhances probiotic content, nutrient bioavailability",
                    "Banana leaf: Adds phytonutrients, natural flavoring"
                ],
                "malaysian_applications": [
                    "Steamed fish preserves omega-3 fatty acids",
                    "Grilled satay reduces fat while preserving protein",
                    "Fermented tempeh enhances protein digestibility",
                    "Banana leaf wrapped rice adds antioxidants"
                ]
            },
            "portion_control_evidence": {
                "description": "Evidence-based portion control principles",
                "research": [
                    "Portion size and health outcome studies",
                    "Malaysian portion size research",
                    "Visual portion control studies",
                    "Cultural portion size adaptation research"
                ],
                "principles": [
                    "Use smaller plates for automatic portion control",
                    "Follow Malaysian serving size guidelines",
                    "Balance energy density with portion size",
                    "Adapt portions to individual energy needs"
                ],
                "malaysian_applications": [
                    "Use Malaysian standard serving spoons (sudu) for measurement",
                    "Divide plates into quarters: 1/4 protein, 1/4 carbs, 1/4 vegetables",
                    "Practice right-hand eating for mindful portion control",
                    "Share dishes family-style for variety and portion control"
                ]
            }
        }
    
    def _load_malaysian_dietary_guidelines(self) -> Dict[str, Dict[str, Any]]:
        """Load Malaysian Dietary Guidelines (MDG) 2020"""
        return {
            "general_guidelines": {
                "description": "Malaysian Dietary Guidelines (MDG) 2020",
                "authority": "Ministry of Health Malaysia",
                "evidence_base": "National nutrition surveys and international research",
                "target_population": "Malaysian adults and children"
            },
            "macronutrient_recommendations": {
                "carbohydrates": "45-65% of total calories",
                "protein": "15-25% of total calories",
                "fat": "20-35% of total calories",
                "fiber": "25-30g per day for adults",
                "added_sugars": "Less than 10% of total calories"
            },
            "food_group_recommendations": {
                "grains": "4-8 servings per day (preferably whole grains)",
                "vegetables": "3-5 servings per day (including legumes)",
                "fruits": "2 servings per day",
                "protein_foods": "1-2 servings per day (lean protein sources)",
                "milk_dairy": "1-2 servings per day (or calcium-rich alternatives)",
                "fats_oils": "5-7 teaspoons per day (preferably unsaturated)"
            },
            "malaysian_specific_guidelines": {
                "rice_consumption": "Moderate consumption, prefer brown rice",
                "coconut_milk": "Moderate consumption due to saturated fat content",
                "salty_foods": "Limit high-sodium condiments and processed foods",
                "sugary_drinks": "Limit sugary drinks, choose water or unsweetened beverages",
                "local_fruits": "Encourage consumption of local seasonal fruits",
                "traditional_foods": "Maintain traditional foods in balanced diet"
            },
            "special_population_guidelines": {
                "children": "Adequate protein and calories for growth and development",
                "elderly": "Increased calcium, vitamin D, and protein for bone health",
                "pregnant_women": "Increased iron, folic acid, and protein for fetal development",
                "adolescents": "Increased calcium and iron for bone growth and development"
            }
        }
    
    def _load_peer_reviewed_research(self) -> Dict[str, Dict[str, Any]]:
        """Load peer-reviewed research relevant to Malaysian nutrition"""
        return {
            "malaysian_nutrition_studies": {
                "description": "Peer-reviewed Malaysian nutrition studies",
                "research_topics": [
                    "Rice consumption and health outcomes in Malaysian population",
                    "Coconut oil and cardiovascular health in tropical climates",
                    "Traditional fermented foods and gut health in Malaysia",
                    "Micronutrient deficiencies in Malaysian population groups",
                    "Effect of urbanization on Malaysian dietary patterns"
                ],
                "key_findings": [
                    "Balanced traditional Malaysian diet can meet nutritional requirements",
                    "Urban dietary shift increases chronic disease risk",
                    "Traditional fermented foods support gut microbiome health",
                    "Micronutrient deficiencies remain public health concern"
                ]
            },
            "tropical_climate_nutrition": {
                "description": "Peer-reviewed tropical climate nutrition research",
                "research_topics": [
                    "Nutrient needs in hot, humid climates",
                    "Food preservation and nutrient retention in tropical climates",
                    "Hydration needs and electrolyte balance in tropical climates",
                    "Local food availability and nutritional adequacy"
                ],
                "key_findings": [
                    "Increased fluid and electrolyte needs in tropical climates",
                    "Traditional food preservation methods maintain nutrient integrity",
                    "Local seasonal foods provide optimal nutrition for climate",
                    "Sweating increases need for sodium and potassium balance"
                ]
            },
            "malaysian_food_composition": {
                "description": "Peer-reviewed Malaysian food composition research",
                "research_topics": [
                    "Nutrient analysis of traditional Malaysian dishes",
                    "Bioavailability of nutrients in Malaysian food combinations",
                    "Glycemic index of Malaysian staple foods",
                    "Antioxidant content of Malaysian herbs and spices"
                ],
                "key_findings": [
                    "Traditional Malaysian food combinations provide complete protein",
                    "Local herbs and spices add significant antioxidant content",
                    "Rice-based meals have moderate to high glycemic index",
                    "Fermented Malaysian foods enhance probiotic content"
                ]
            }
        }
    
    def _load_nutritional_science_principles(self) -> Dict[str, Dict[str, Any]]:
        """Load nutritional science principles for Malaysian cuisine"""
        return {
            "nutrient_bioavailability": {
                "description": "Nutrient bioavailability principles",
                "scientific_basis": "Nutrient absorption and utilization research",
                "principles": [
                    "Vitamin C enhances iron absorption",
                    "Fat-soluble vitamins need fat for absorption",
                    "Protein complementarity improves amino acid profile",
                    "Fermentation enhances nutrient bioavailability"
                ],
                "malaysian_applications": [
                    "Combine sambal (vitamin C) with ikan bilis (iron)",
                    "Use coconut milk (fat) for fat-soluble vitamin absorption",
                    "Combine rice (limiting amino acid) with beans (complementary)",
                    "Fermented tempeh enhances protein and mineral bioavailability"
                ]
            },
            "glycemic_control": {
                "description": "Glycemic control principles",
                "scientific_basis": "Blood sugar regulation and glycemic index research",
                "principles": [
                    "Balance high and low glycemic index foods",
                    "Include fiber and protein to slow glucose absorption",
                    "Time carbohydrate intake for sustained energy",
                    "Consider food preparation effects on glycemic response"
                ],
                "malaysian_applications": [
                    "Balance nasi lemak (high GI) with vegetables (low GI)",
                    "Include legumes and beans in meals for fiber content",
                    "Choose whole grain rice over polished rice when possible",
                    "Add protein sources to meals to slow glucose absorption"
                ]
            },
            "antioxidant_synergy": {
                "description": "Antioxidant synergy principles",
                "scientific_basis": "Antioxidant interaction and combination research",
                "principles": [
                    "Different antioxidants provide complementary protection",
                    "Whole food sources provide antioxidant complexes",
                    "Traditional spice combinations provide synergistic effects",
                    "Food preparation affects antioxidant availability"
                ],
                "malaysian_applications": [
                    "Combine turmeric, ginger, and galangal for synergistic anti-inflammatory effects",
                    "Include colorful local vegetables for varied antioxidant profile",
                    "Use traditional Malaysian herbs for antioxidant benefits",
                    "Preserve antioxidants through traditional preparation methods"
                ]
            },
            "protein_quality": {
                "description": "Protein quality principles",
                "scientific_basis": "Protein digestibility and amino acid profile research",
                "principles": [
                    "Complete protein contains all essential amino acids",
                    "Protein digestibility affects nutritional value",
                    "Animal and plant proteins have different amino acid profiles",
                    "Food preparation affects protein digestibility"
                ],
                "malaysian_applications": [
                    "Combine rice (limiting lysine) with beans (high lysine)",
                    "Include fish and eggs for high-quality complete protein",
                    "Fermented tempeh provides digestible plant protein",
                    "Traditional Malaysian meals provide balanced amino acid profiles"
                ]
            }
        }
    
    async def analyze_evidence_based_nutrition(
        self,
        food_query: str,
        user_context: Optional[Dict] = None,
        malaysian_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze evidence-based nutrition for Malaysian cuisine
        
        Args:
            food_query: Food item or dish to analyze
            user_context: User context for personalized analysis
            malaysian_context: Malaysian cultural context for culturally appropriate analysis
            
        Returns:
            Evidence-based nutrition analysis with Malaysian context
        """
        try:
            # Build evidence-based nutrition prompt
            evidence_prompt = self._build_evidence_based_nutrition_prompt(
                food_query, user_context, malaysian_context
            )
            
            # Generate evidence-based analysis
            message = HumanMessage(content=evidence_prompt)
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
                    "error": "Failed to parse evidence-based nutrition response",
                    "raw_response": response_text
                }
            
            # Get Malaysian food database info
            db_info = malaysian_food_db.find_food(food_query)
            
            # Add evidence-based patterns
            evidence_patterns = self._apply_evidence_based_patterns(
                food_query, analysis, db_info
            )
            
            # Add Malaysian Dietary Guidelines context
            dietary_guidelines = self._apply_malaysian_dietary_guidelines(
                food_query, analysis, db_info
            )
            
            # Add peer-reviewed research context
            research_context = self._apply_peer_reviewed_research(
                food_query, analysis, db_info
            )
            
            # Add nutritional science principles
            science_principles = self._apply_nutritional_science_principles(
                food_query, analysis, db_info
            )
            
            # Add practical evidence-based recommendations
            practical_recommendations = self._generate_evidence_based_recommendations(
                food_query, analysis, user_context, malaysian_context
            )
            
            return {
                "success": True,
                "food_query": food_query,
                "evidence_based_analysis": analysis,
                "evidence_patterns": evidence_patterns,
                "dietary_guidelines": dietary_guidelines,
                "research_context": research_context,
                "science_principles": science_principles,
                "practical_recommendations": practical_recommendations,
                "medical_disclaimer": self._get_medical_disclaimer(),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Evidence-based nutrition analysis failed: {str(e)}",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    def _build_evidence_based_nutrition_prompt(
        self,
        food_query: str,
        user_context: Optional[Dict],
        malaysian_context: Optional[Dict]
    ) -> str:
        """Build evidence-based nutrition analysis prompt"""
        base_prompt = f"""
        🔬 EVIDENCE-BASED NUTRITION FRAMEWORK FOR MALAYSIAN CUISINE 🔬
        
        FOOD QUERY: {food_query}
        USER CONTEXT: {json.dumps(user_context, indent=2) if user_context else "None"}
        MALAYSIAN CONTEXT: {json.dumps(malaysian_context, indent=2) if malaysian_context else "None"}
        
        EVIDENCE-BASED ANALYSIS REQUIREMENTS:
        1. SCIENTIFIC EVIDENCE:
           - Base analysis on peer-reviewed nutrition research
           - Reference Malaysian Dietary Guidelines (MDG) 2020
           - Cite specific studies and research findings
           - Distinguish between established facts and emerging research
           - Acknowledge scientific uncertainty and limitations
        
        2. MALAYSIAN NUTRITION RESEARCH:
           - Reference Malaysian National Health and Morbidity Survey (NHMS)
           - Include Southeast Asian Nutrition Surveys (SEANUTS) data
           - Consider tropical climate nutrition research
           - Reference Malaysian Food Composition Database
           - Include urbanization dietary impact studies
        
        3. MACRONUTRIENT ANALYSIS:
           - Apply evidence-based macronutrient balance principles
           - Consider Malaysian Dietary Guidelines recommendations
           - Analyze protein quality and amino acid profile
           - Evaluate carbohydrate quality and glycemic impact
           - Assess fat quality and fatty acid profile
        
        4. MICRONUTRIENT ADEQUACY:
           - Identify key micronutrients in Malaysian foods
           - Assess adequacy based on Malaysian requirements
           - Note common deficiencies in Malaysian population
           - Suggest Malaysian food sources for key micronutrients
           - Consider bioavailability and absorption factors
        
        5. FOOD COMBINATION SYNERGY:
           - Analyze traditional Malaysian food combinations
           - Apply protein complementarity principles
           - Consider nutrient bioavailability enhancement
           - Evaluate antioxidant synergy in Malaysian herbs and spices
           - Assess glycemic control through food combinations
        
        6. TRADITIONAL PREPARATION IMPACT:
           - Analyze nutritional impact of traditional Malaysian cooking methods
           - Consider nutrient retention in traditional preparations
           - Evaluate fermentation effects on nutritional value
           - Assess spice and herb bioavailability effects
           - Consider food safety and preservation impacts
        
        7. PRACTICAL EVIDENCE-BASED RECOMMENDATIONS:
           - Provide culturally appropriate evidence-based suggestions
           - Suggest Malaysian ingredient alternatives based on evidence
           - Recommend portion control based on Malaysian Dietary Guidelines
           - Include seasonal and local availability considerations
           - Provide practical implementation for Malaysian households
        
        MEDICAL RESPONSIBILITY:
        - NEVER provide medical diagnoses or treatments
        - ALWAYS include medical disclaimer for health concerns
        - Focus exclusively on nutritional and scientific aspects
        - Refer to healthcare professionals for medical issues
        - Distinguish nutritional guidance from medical advice
        
        Provide comprehensive evidence-based nutrition analysis in JSON format.
        """
        
        return base_prompt
    
    def _get_medical_disclaimer(self) -> str:
        """Get standardized medical disclaimer"""
        return "🔬 This nutritional analysis is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Please consult a qualified healthcare professional for medical concerns, diagnoses, or treatment recommendations."
    
    def _apply_evidence_based_patterns(
        self,
        food_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply evidence-based patterns to nutrition analysis"""
        patterns = {
            "macronutrient_balance": None,
            "micronutrient_adequacy": None,
            "food_combination_synergy": None,
            "traditional_preparation_nutrition": None,
            "portion_control_evidence": None
        }
        
        food_lower = food_query.lower()
        
        # Apply macronutrient balance patterns
        if "rice" in food_lower or "nasi" in food_lower:
            patterns["macronutrient_balance"] = {
                "pattern": "carbohydrate_primary_meal",
                "evidence": "Rice-based meals provide 45-65% carbohydrates per MDG",
                "malaysian_consideration": "Balance with protein and vegetables for complete nutrition"
            }
        
        # Apply micronutrient adequacy patterns
        if "ikan" in food_lower or "fish" in food_lower:
            patterns["micronutrient_adequacy"] = {
                "pattern": "micronutrient_dense_food",
                "evidence": "Fish provides iron, omega-3, vitamin D, and B vitamins",
                "malaysian_consideration": "Important for addressing common Malaysian micronutrient deficiencies"
            }
        
        # Apply food combination synergy patterns
        if "sambal" in food_lower or "chili" in food_lower:
            patterns["food_combination_synergy"] = {
                "pattern": "antioxidant_spice_combination",
                "evidence": "Chili provides vitamin C which enhances iron absorption from main dishes",
                "malaysian_consideration": "Traditional Malaysian flavor combination with nutritional benefits"
            }
        
        # Apply traditional preparation nutrition patterns
        if "grilled" in food_lower or "bakar" in food_lower:
            patterns["traditional_preparation_nutrition"] = {
                "pattern": "grilling_preparation_method",
                "evidence": "Grilling reduces fat content while preserving protein and adding antioxidants",
                "malaysian_consideration": "Traditional Malaysian grilling method with nutritional benefits"
            }
        
        # Apply portion control evidence patterns
        if "nasi lemak" in food_lower:
            patterns["portion_control_evidence"] = {
                "pattern": "energy_dense_food",
                "evidence": "High-calorie dishes require portion control per MDG",
                "malaysian_consideration": "Use Malaysian portion control guidelines for energy-dense traditional foods"
            }
        
        return patterns
    
    def _apply_malaysian_dietary_guidelines(
        self,
        food_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply Malaysian Dietary Guidelines to nutrition analysis"""
        guidelines = {
            "food_group_alignment": None,
            "macronutrient_compliance": None,
            "malaysian_specific_guidelines": None,
            "special_population_considerations": None
        }
        
        food_lower = food_query.lower()
        
        # Apply food group alignment
        if "vegetable" in food_lower or "sayur" in food_lower:
            guidelines["food_group_alignment"] = {
                "guideline": "vegetables_group",
                "recommendation": "3-5 servings per day (including legumes)",
                "compliance": "Vegetable dishes align with MDG recommendations",
                "malaysian_consideration": "Local Malaysian vegetables provide optimal nutrition"
            }
        
        # Apply macronutrient compliance
        if "protein" in food_lower or "ayam" in food_lower or "daging" in food_lower:
            guidelines["macronutrient_compliance"] = {
                "guideline": "protein_group",
                "recommendation": "15-25% of total calories",
                "compliance": "Protein dishes align with MDG recommendations",
                "malaysian_consideration": "Lean protein sources preferred per Malaysian guidelines"
            }
        
        # Apply Malaysian specific guidelines
        if "coconut" in food_lower or "santan" in food_lower:
            guidelines["malaysian_specific_guidelines"] = {
                "guideline": "coconut_milk_guideline",
                "recommendation": "Moderate consumption due to saturated fat content",
                "compliance": "Coconut milk dishes should be consumed in moderation per MDG",
                "malaysian_consideration": "Traditional Malaysian ingredient with nutritional considerations"
            }
        
        return guidelines
    
    def _apply_peer_reviewed_research(
        self,
        food_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply peer-reviewed research to nutrition analysis"""
        research = {
            "malaysian_nutrition_studies": None,
            "tropical_climate_nutrition": None,
            "malaysian_food_composition": None
        }
        
        food_lower = food_query.lower()
        
        # Apply Malaysian nutrition studies
        if "traditional" in food_lower or "masakan" in food_lower:
            research["malaysian_nutrition_studies"] = {
                "research_area": "traditional_malaysian_nutrition",
                "findings": "Traditional Malaysian diets can meet nutritional requirements when balanced",
                "studies": "NHMS and SEANUTS surveys show nutritional adequacy of traditional diets",
                "malaysian_consideration": "Traditional Malaysian foods have cultural and nutritional value"
            }
        
        # Apply tropical climate nutrition
        if "hydration" in food_lower or "air" in food_lower:
            research["tropical_climate_nutrition"] = {
                "research_area": "tropical_climate_hydration",
                "findings": "Increased fluid and electrolyte needs in tropical climates",
                "studies": "Research shows higher sweating and fluid requirements in Malaysian climate",
                "malaysian_consideration": "Traditional Malaysian drinks address tropical hydration needs"
            }
        
        # Apply Malaysian food composition
        if "fermented" in food_lower or "tapai" in food_lower:
            research["malaysian_food_composition"] = {
                "research_area": "fermented_malaysian_foods",
                "findings": "Fermented Malaysian foods enhance probiotic content and nutrient bioavailability",
                "studies": "Food composition analysis shows enhanced nutritional value of fermented foods",
                "malaysian_consideration": "Traditional Malaysian fermentation provides nutritional benefits"
            }
        
        return research
    
    def _apply_nutritional_science_principles(
        self,
        food_query: str,
        analysis: Dict,
        db_info
    ) -> Dict[str, Any]:
        """Apply nutritional science principles to nutrition analysis"""
        principles = {
            "nutrient_bioavailability": None,
            "glycemic_control": None,
            "antioxidant_synergy": None,
            "protein_quality": None
        }
        
        food_lower = food_query.lower()
        
        # Apply nutrient bioavailability principles
        if "sambal" in food_lower and "ikan" in food_lower:
            principles["nutrient_bioavailability"] = {
                "principle": "vitamin_c_iron_absorption",
                "application": "Sambal (vitamin C) enhances iron absorption from ikan",
                "evidence": "Research shows vitamin C significantly enhances non-heme iron absorption",
                "malaysian_consideration": "Traditional Malaysian food combination with scientific basis"
            }
        
        # Apply glycemic control principles
        if "rice" in food_lower and "sayur" in food_lower:
            principles["glycemic_control"] = {
                "principle": "glycemic_balance",
                "application": "Vegetables with rice balance glycemic response",
                "evidence": "Research shows fiber and protein slow glucose absorption from rice",
                "malaysian_consideration": "Traditional Malaysian meal combination with scientific benefits"
            }
        
        # Apply antioxidant synergy principles
        if "kunyit" in food_lower or "kunyit" in food_lower:
            principles["antioxidant_synergy"] = {
                "principle": "anti-inflammatory_spice_synergy",
                "application": "Turmeric and ginger provide synergistic anti-inflammatory effects",
                "evidence": "Research shows spice combinations provide enhanced antioxidant protection",
                "malaysian_consideration": "Traditional Malaysian herbs with scientific backing"
            }
        
        # Apply protein quality principles
        if "tempeh" in food_lower or "tauhu" in food_lower:
            principles["protein_quality"] = {
                "principle": "plant_protein_quality",
                "application": "Fermented soy products provide digestible plant protein",
                "evidence": "Research shows fermentation enhances protein digestibility and amino acid availability",
                "malaysian_consideration": "Traditional Malaysian plant protein with scientific benefits"
            }
        
        return principles
    
    def _generate_evidence_based_recommendations(
        self,
        food_query: str,
        analysis: Dict,
        user_context: Optional[Dict],
        malaysian_context: Optional[Dict]
    ) -> List[str]:
        """Generate evidence-based nutrition recommendations"""
        recommendations = []
        
        # General evidence-based recommendations
        recommendations.extend([
            "Follow Malaysian Dietary Guidelines (MDG) 2020 for balanced nutrition",
            "Choose whole grain options over refined grains when available",
            "Include a variety of local Malaysian fruits and vegetables",
            "Balance traditional Malaysian dishes with fresh produce",
            "Practice portion control using Malaysian serving guidelines"
        ])
        
        # Food-specific evidence-based recommendations
        food_lower = food_query.lower()
        
        if "nasi lemak" in food_lower:
            recommendations.extend([
                "Choose brown rice or reduce portion size for lower glycemic impact",
                "Balance rich coconut milk with plenty of vegetables",
                "Include lean protein sources to complete the meal nutritionally",
                "Practice portion control using Malaysian serving spoon (sudu) guidelines"
            ])
        
        if "char kway teow" in food_lower:
            recommendations.extend([
                "Request less oil and more vegetables for balanced nutrition",
                "Choose whole grain noodles over refined when possible",
                "Include protein sources to enhance nutritional profile",
                "Balance high-heat cooking with nutrient preservation techniques"
            ])
        
        if "sambal" in food_lower:
            recommendations.extend([
                "Enjoy sambal in moderation due to sodium content",
                "Combine with iron-rich foods to enhance nutrient absorption",
                "Choose homemade sambal to control sodium and oil content",
                "Include a variety of chili types for different antioxidant profiles"
            ])
        
        # User-specific evidence-based recommendations
        if user_context:
            health_goals = user_context.get("health_goals", [])
            
            if "weight_loss" in health_goals:
                recommendations.extend([
                    "Focus on portion control for energy-dense Malaysian dishes",
                    "Choose grilled or steamed options over fried when possible",
                    "Balance traditional Malaysian foods with plenty of vegetables",
                    "Limit high-calorie condiments and sauces"
                ])
            
            if "muscle_gain" in health_goals:
                recommendations.extend([
                    "Include protein-rich Malaysian foods in each meal",
                    "Choose complete protein combinations (rice + beans)",
                    "Time nutrient intake around physical activity",
                    "Include traditional Malaysian protein sources (fish, eggs, tempeh)"
                ])
            
            if "heart_health" in health_goals:
                recommendations.extend([
                    "Choose grilled or steamed Malaysian options over fried",
                    "Limit high-sodium Malaysian condiments and sauces",
                    "Include omega-3 rich Malaysian foods (fish, seafood)",
                    "Balance traditional Malaysian fats with unsaturated options"
                ])
        
        return recommendations

# Create singleton instance
evidence_based_nutrition_framework = EvidenceBasedNutritionFramework()