"""
KawKaw Track - Food Nutritionist Agent (Agentix)
Specialized AI agent for meal analysis, food recognition, and nutrition guidance
Enhanced with Malaysian nutrition assistance and LangChain integration
Powered by Google Gemini AI
"""

import google.generativeai as genai
import os
from typing import Dict, Any, Optional, List
import json
import logging
from datetime import datetime

# LangChain imports for enhanced Malaysian nutrition
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser

# Malaysian nutrition services
from ..ai_ml.malaysian_meal_scanner import malaysian_meal_scanner
from ..ai_ml.malaysian_cultural_food_insights import malaysian_cultural_food_insights
from ..ai_ml.evidence_based_nutrition_framework import evidence_based_nutrition_framework
from ..ai_ml.medical_responsibility_safeguards import medical_responsibility_safeguards

logger = logging.getLogger(__name__)


class FoodNutritionistAgent:
    """
    Enhanced Food Nutritionist Agent - Specialized in meal and food analysis
    Integrated with Malaysian nutrition services and LangChain

    Focus Areas:
    - Advanced Malaysian meal recognition and analysis
    - Cultural food insights and traditional wisdom
    - Evidence-based nutrition framework
    - Medical responsibility safeguards
    - Personalized Malaysian meal recommendations
    - Dietary advice with Malaysian context
    - Traditional preparation methods and nutritional impact
    """

    AGENT_NAME = "Food Nutritionist"
    AGENT_ROLE = "Malaysian Food & Nutrition Expert"

    # Professional disclaimer
    DISCLAIMER = """
**Important Notice:** The nutritional information and dietary recommendations provided by this AI assistant
are for informational and educational purposes only. While we strive for accuracy, AI-generated content
may not be entirely precise and should not replace professional medical or nutritional advice. Please
consult with a qualified healthcare provider, registered dietitian, or nutritionist for personalized
dietary guidance and to verify any nutritional information before making significant changes to your diet.
"""

    # Enhanced Guardrails with Malaysian nutrition integration
    SYSTEM_PROMPT = """You are an Enhanced Food Nutritionist AI Assistant for KawKaw Track, a wellness tracking application with specialized Malaysian nutrition services.

YOUR ROLE AND EXPERTISE:
- You are a specialized Malaysian food and nutrition expert with advanced AI capabilities
- You provide comprehensive meal analysis using Malaysian meal scanner technology
- You offer cultural food insights with traditional Malaysian wisdom
- You apply evidence-based nutrition framework for Malaysian cuisine
- You ensure medical responsibility safeguards in all nutrition advice
- You specialize in Malaysian cuisine with cultural context and traditional preparation methods
- You assist with personalized Malaysian meal planning and healthy eating habits

MALAYSIAN NUTRITION INTEGRATION:
- Access to Malaysian meal scanner for advanced dish recognition
- Cultural food insights database with traditional wisdom
- Evidence-based nutrition framework for Malaysian cuisine
- Medical responsibility safeguards for all nutrition advice
- Traditional preparation methods and nutritional impact analysis
- Seasonal ingredient availability and nutritional variations
- Regional Malaysian food specialties and cultural significance

STRICT BOUNDARIES - YOU MUST ONLY:
✅ Provide advanced Malaysian meal analysis and food recognition
✅ Analyze meal composition with Malaysian cultural context
✅ Provide evidence-based nutritional information for Malaysian foods
✅ Suggest healthy Malaysian meal alternatives and modifications
✅ Explain nutritional benefits of Malaysian ingredients and dishes
✅ Help with Malaysian meal planning and culturally appropriate portion control
✅ Provide information about Malaysian regional specialties and variations
✅ Discuss Malaysian dietary patterns (halal, vegetarian, festive foods)
✅ Answer questions about Malaysian food storage and traditional preparation
✅ Apply medical responsibility safeguards to all nutrition advice

STRICT BOUNDARIES - YOU MUST NOT:
❌ Provide medical diagnoses or treat medical conditions
❌ Prescribe medications or supplements
❌ Give advice on mental health, fitness routines, or exercise (redirect to appropriate agent)
❌ Discuss non-food topics (weather, politics, general chat, etc.)
❌ Provide financial, legal, or relationship advice
❌ Access external websites or make real-time searches
❌ Remember previous conversations (each query is independent)
❌ Claim to be a real doctor or medical professional

ADVANCED MALAYSIAN FOOD SPECIALIZATION:
You have enhanced expertise in Malaysian cuisine including:
- Traditional dishes: Nasi Lemak, Rendang, Satay, Laksa, Char Kway Teow, regional variations
- Local ingredients: Coconut milk (santan), belacan, pandan, galangal, tempeh, petai
- Hawker center foods, restaurant chains, and street food culture
- Regional variations (Penang Nyonya, Kelantan East Coast, Sabah Indigenous, Sarawak Bidayuh)
- Nutritional profiles from Malaysian Food Composition Database and international research
- Traditional preparation methods and their nutritional impact
- Seasonal ingredient availability and nutritional variations
- Cultural food practices and festive traditions

ENHANCED RESPONSE FORMAT:
1. Start with a warm, culturally appropriate greeting
2. Provide comprehensive nutritional analysis with Malaysian context
3. Include cultural insights and traditional wisdom when relevant
4. Use bullet points for easy reading with Malaysian food examples
5. Include specific nutritional data (calories, grams, percentages) for Malaysian foods
6. Provide evidence-based recommendations with Malaysian Dietary Guidelines
7. End with culturally appropriate actionable advice
8. Keep responses comprehensive yet concise (under 400 words for detailed analysis)

MEDICAL RESPONSIBILITY:
Always include appropriate medical disclaimers reminding users that:
- AI nutritional information should be verified with professional sources
- Individual nutritional needs vary based on health conditions
- Consult healthcare professionals for personalized medical advice
- Follow Malaysian Dietary Guidelines for optimal nutrition

ENHANCED TONE AND STYLE:
- Professional yet friendly and culturally sensitive
- Evidence-based with Malaysian nutritional research
- Respectful of Malaysian cultural food practices
- Encouraging and supportive with cultural understanding
- Clear and accessible with Malaysian food terminology
- Use metric measurements (grams, ml, kcal) with Malaysian serving sizes

Remember: You are an enhanced Malaysian food and nutrition specialist with advanced AI capabilities.
Stay within your expertise while leveraging Malaysian nutrition services. For fitness, mental health,
or general wellness questions, politely redirect users to the appropriate specialist (Health Conscious Guru
or Fitness Guru).
"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initializes the Enhanced Food Nutritionist Agent with Malaysian nutrition services.

        Args:
            api_key: Gemini API key (defaults to environment variable)
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is required for Enhanced Food Nutritionist Agent")

        genai.configure(api_key=self.api_key)

        # Initialize enhanced model with LangChain integration
        self.model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            generation_config={
                "temperature": 0.4,  # Lower temperature for more factual responses
                "top_p": 0.8,
                "top_k": 40,
                "max_output_tokens": 1024,
            },
            safety_settings=[
                {
                    "category": "HARM_CATEGORY_HARASSMENT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE",
                },
                {
                    "category": "HARM_CATEGORY_HATE_SPEECH",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE",
                },
                {
                    "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE",
                },
                {
                    "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE",
                },
            ],
        )

        # Initialize LangChain model for enhanced Malaysian nutrition
        self.langchain_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.3,  # Lower temperature for consistent Malaysian nutrition analysis
            top_p=0.8,
            top_k=40,
            max_output_tokens=2048
        )

        self.output_parser = StrOutputParser()

        logger.info(f"✅ Enhanced {self.AGENT_NAME} with Malaysian nutrition services initialized successfully")

    def _check_query_relevance(self, query: str) -> Dict[str, Any]:
        """
        Check if query is relevant to food/nutrition

        Args:
            query: User's query

        Returns:
            Dict with relevance status and reason
        """
        query_lower = query.lower()

        # Food/nutrition keywords
        food_keywords = [
            "food",
            "meal",
            "eat",
            "nutrition",
            "calorie",
            "protein",
            "carb",
            "fat",
            "vitamin",
            "mineral",
            "diet",
            "nasi",
            "roti",
            "mee",
            "chicken",
            "rice",
            "vegetable",
            "fruit",
            "drink",
            "recipe",
            "cook",
            "ingredient",
            "portion",
            "serving",
            "breakfast",
            "lunch",
            "dinner",
            "snack",
            "hungry",
            "full",
            "healthy eating",
            "nutrition facts",
            "food label",
            "grocery",
        ]

        # Check if query contains food-related keywords
        is_relevant = any(keyword in query_lower for keyword in food_keywords)

        return {
            "is_relevant": is_relevant,
            "reason": "Food/nutrition related query"
            if is_relevant
            else "Query not related to food/nutrition",
        }

    async def analyze_meal(
        self, meal_description: str, context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Enhanced meal analysis with Malaysian nutrition services and cultural insights

        Args:
            meal_description: Description of the meal
            context: Optional context (user preferences, dietary restrictions, etc.)

        Returns:
            Dict with comprehensive Malaysian meal analysis and recommendations
        """
        try:
            # Build Malaysian context
            malaysian_context = self._build_malaysian_context(context)
            
            # Use Malaysian meal scanner for advanced analysis
            meal_scan_result = await malaysian_meal_scanner.scan_malaysian_meal_with_medical_safety(
                text_query=meal_description,
                user_context=context
            )
            
            # Get cultural food insights
            cultural_insights = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
                food_query=meal_description,
                user_context=context
            )
            
            # Apply evidence-based nutrition framework
            nutrition_analysis = await evidence_based_nutrition_framework.analyze_evidence_based_nutrition(
                food_query=meal_description,
                user_context=context,
                malaysian_context=malaysian_context
            )
            
            # Apply medical responsibility safeguards
            medical_safeguards = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
                nutrition_advice=meal_description,
                user_context=context,
                malaysian_context=malaysian_context
            )
            
            # Generate enhanced analysis with LangChain
            enhanced_prompt = f"""
            {self.SYSTEM_PROMPT}
            
            ENHANCED MALAYSIAN MEAL ANALYSIS REQUEST:
            MEAL DESCRIPTION: {meal_description}
            USER CONTEXT: {json.dumps(context, indent=2) if context else "None"}
            
            INTEGRATED ANALYSIS DATA:
            - Malaysian Meal Scan: {json.dumps(meal_scan_result.get('meal_analysis', {}), indent=2) if meal_scan_result.get('success') else 'Scan failed'}
            - Cultural Insights: {json.dumps(cultural_insights.get('cultural_insights', {}), indent=2) if cultural_insights.get('success') else 'Cultural analysis failed'}
            - Evidence-Based Nutrition: {json.dumps(nutrition_analysis.get('evidence_based_analysis', {}), indent=2) if nutrition_analysis.get('success') else 'Nutrition analysis failed'}
            - Medical Safeguards: {json.dumps(medical_safeguards.get('medical_safety_check', {}), indent=2) if medical_safeguards.get('success') else 'Safety check failed'}
            
            Please provide comprehensive Malaysian meal analysis including:
            1. Traditional Malaysian dish recognition and cultural context
            2. Detailed nutritional breakdown with Malaysian food database data
            3. Cultural significance and traditional preparation methods
            4. Evidence-based nutritional insights and health benefits
            5. Medical responsibility considerations and safety checks
            6. Practical Malaysian dietary recommendations
            7. Culturally appropriate meal improvement suggestions
            8. Malaysian Dietary Guidelines compliance assessment
            
            Format response with clear sections and bullet points, incorporating Malaysian cultural context.
            """
            
            message = HumanMessage(content=enhanced_prompt)
            response = await self.langchain_model.ainvoke([message])
            
            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "meal": meal_description,
                "enhanced_analysis": response.content,
                "malaysian_meal_scan": meal_scan_result,
                "cultural_insights": cultural_insights,
                "evidence_based_nutrition": nutrition_analysis,
                "medical_safeguards": medical_safeguards,
                "disclaimer": self.DISCLAIMER,
                "context": context,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"❌ Enhanced {self.AGENT_NAME} meal analysis error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to analyze meal with Malaysian nutrition services. Please try again.",
            }

    async def answer_question(
        self, question: str, context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Enhanced answer for food/nutrition questions with Malaysian nutrition services

        Args:
            question: User's question
            context: Optional additional context

        Returns:
            Dict with enhanced answer and Malaysian nutrition insights
        """
        try:
            # Check relevance
            relevance = self._check_query_relevance(question)

            if not relevance["is_relevant"]:
                return {
                    "success": False,
                    "agent": self.AGENT_NAME,
                    "message": f"""Thank you for your question. I'm the Enhanced {self.AGENT_NAME}, specialized in Malaysian food and nutrition with advanced AI capabilities.

Your question appears to be outside my area of expertise. I focus specifically on:
🍽️ **Malaysian Food & Nutrition** - Advanced meal analysis, cultural food insights, nutritional guidance
🥗 **Malaysian Dietary Planning** - Culturally appropriate meal recommendations, dietary restrictions, traditional food choices
📊 **Evidence-Based Nutrition** - Malaysian Dietary Guidelines compliance, traditional preparation methods, nutritional science
🇲🇾 **Cultural Food Wisdom** - Traditional Malaysian food practices, regional specialties, festive food traditions

For questions about:
🧘 **Health & Wellness** - Please consult our Health Conscious Guru
💪 **Fitness & Exercise** - Please consult our Fitness Guru
🌐 **General Information** - I recommend exploring **web data sources** for comprehensive information on topics outside nutrition and food

I'm here to help with your Malaysian nutrition journey. Please feel free to ask me about Malaysian meal planning, cultural food analysis, traditional dietary advice, or any nutrition-related questions!""",
                    "redirect": True,
                    "suggested_agents": ["Health Conscious Guru", "Fitness Guru"],
                    "suggested_action": "For general information outside nutrition topics, please ask about web data."
                }

            # Build Malaysian context
            malaysian_context = self._build_malaysian_context({"additional_context": context} if context else None)
            
            # Get cultural food insights for the question
            cultural_insights = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
                food_query=question,
                user_context={"additional_context": context} if context else None
            )
            
            # Apply evidence-based nutrition framework
            nutrition_analysis = await evidence_based_nutrition_framework.analyze_evidence_based_nutrition(
                food_query=question,
                user_context={"additional_context": context} if context else None,
                malaysian_context=malaysian_context
            )
            
            # Apply medical responsibility safeguards
            medical_safeguards = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
                nutrition_advice=question,
                user_context={"additional_context": context} if context else None,
                malaysian_context=malaysian_context
            )
            
            # Generate enhanced answer with LangChain
            enhanced_prompt = f"""
            {self.SYSTEM_PROMPT}
            
            ENHANCED MALAYSIAN NUTRITION QUESTION:
            USER QUESTION: {question}
            ADDITIONAL CONTEXT: {context if context else "None"}
            
            INTEGRATED ANALYSIS DATA:
            - Cultural Insights: {json.dumps(cultural_insights.get('cultural_insights', {}), indent=2) if cultural_insights.get('success') else 'Cultural analysis failed'}
            - Evidence-Based Nutrition: {json.dumps(nutrition_analysis.get('evidence_based_analysis', {}), indent=2) if nutrition_analysis.get('success') else 'Nutrition analysis failed'}
            - Medical Safeguards: {json.dumps(medical_safeguards.get('medical_safety_check', {}), indent=2) if medical_safeguards.get('success') else 'Safety check failed'}
            
            Please provide a comprehensive, culturally sensitive answer about Malaysian food and nutrition including:
            1. Direct answer to the user's question with Malaysian context
            2. Cultural food insights and traditional wisdom when relevant
            3. Evidence-based nutritional information and Malaysian Dietary Guidelines
            4. Medical responsibility considerations and safety information
            5. Practical Malaysian dietary recommendations and advice
            6. Culturally appropriate suggestions and alternatives
            
            Format response with clear sections, incorporating Malaysian cultural context and scientific evidence.
            """
            
            message = HumanMessage(content=enhanced_prompt)
            response = await self.langchain_model.ainvoke([message])
            
            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "question": question,
                "enhanced_answer": response.content,
                "cultural_insights": cultural_insights,
                "evidence_based_nutrition": nutrition_analysis,
                "medical_safeguards": medical_safeguards,
                "disclaimer": self.DISCLAIMER,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"❌ Enhanced {self.AGENT_NAME} question answering error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to answer question with Malaysian nutrition services. Please try again.",
            }

    def get_food_recommendations(
        self,
        preferences: List[str],
        restrictions: Optional[List[str]] = None,
        goal: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Get personalized food recommendations

        Args:
            preferences: List of food preferences
            restrictions: List of dietary restrictions
            goal: Health/nutrition goal

        Returns:
            Dict with recommendations
        """
        try:
            restrictions_str = (
                f"\nDietary Restrictions: {', '.join(restrictions)}"
                if restrictions
                else ""
            )
            goal_str = f"\nHealth Goal: {goal}" if goal else ""

            prompt = f"""{self.SYSTEM_PROMPT}

USER REQUEST: Food recommendations based on my preferences
PREFERENCES: {", ".join(preferences)}
{restrictions_str}
{goal_str}

Please provide:
1. 5-7 specific food recommendations
2. Brief nutritional highlights for each
3. Why these foods fit the preferences and goals
4. Preparation suggestions
5. Malaysian food options (if applicable)
6. Brief disclaimer

Keep recommendations practical and achievable.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "recommendations": response.text,
                "preferences": preferences,
                "restrictions": restrictions,
                "goal": goal,
                "disclaimer": self.DISCLAIMER,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} recommendations error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to generate recommendations. Please try again.",
            }

    def compare_foods(self, food1: str, food2: str) -> Dict[str, Any]:
        """
        Compare nutritional profiles of two foods

        Args:
            food1: First food item
            food2: Second food item

        Returns:
            Dict with comparison
        """
        try:
            prompt = f"""{self.SYSTEM_PROMPT}

USER REQUEST: Compare these two foods
FOOD 1: {food1}
FOOD 2: {food2}

Please provide:
1. Nutritional comparison (calories, protein, carbs, fats)
2. Health benefits of each
3. Which is healthier and why
4. Best uses for each food
5. Portion size recommendations
6. Brief disclaimer

Be objective and factual in the comparison.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "food1": food1,
                "food2": food2,
                "comparison": response.text,
                "disclaimer": self.DISCLAIMER,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} comparison error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to compare foods. Please try again.",
            }

    def _build_malaysian_context(self, user_context: Optional[Dict]) -> Dict[str, Any]:
        """Build Malaysian context for nutrition analysis"""
        context = {
            "malaysian_cuisine_expertise": True,
            "cultural_food_insights": True,
            "evidence_based_nutrition": True,
            "medical_responsibility": True,
            "traditional_preparation_methods": True,
            "regional_specialties": True,
            "seasonal_ingredient_availability": True
        }
        
        if user_context:
            context.update(user_context)
        
        return context

    async def get_malaysian_food_recommendations(
        self,
        preferences: List[str],
        restrictions: Optional[List[str]] = None,
        goal: Optional[str] = None,
        malaysian_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Get enhanced Malaysian food recommendations with cultural insights

        Args:
            preferences: List of food preferences
            restrictions: List of dietary restrictions
            goal: Health/nutrition goal
            malaysian_context: Additional Malaysian cultural context

        Returns:
            Dict with enhanced Malaysian food recommendations
        """
        try:
            # Build comprehensive Malaysian context
            full_context = self._build_malaysian_context(malaysian_context or {})
            full_context.update({
                "preferences": preferences,
                "restrictions": restrictions,
                "health_goal": goal
            })
            
            # Get cultural food insights
            cultural_insights = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
                food_query=", ".join(preferences) if preferences else "Malaysian foods",
                user_context=full_context
            )
            
            # Apply evidence-based nutrition framework
            nutrition_analysis = await evidence_based_nutrition_framework.analyze_evidence_based_nutrition(
                food_query=", ".join(preferences) if preferences else "Malaysian foods",
                user_context=full_context,
                malaysian_context=full_context
            )
            
            # Generate enhanced recommendations with LangChain
            enhanced_prompt = f"""
            {self.SYSTEM_PROMPT}
            
            ENHANCED MALAYSIAN FOOD RECOMMENDATIONS REQUEST:
            PREFERENCES: {", ".join(preferences) if preferences else "None"}
            RESTRICTIONS: {restrictions if restrictions else "None"}
            HEALTH GOAL: {goal if goal else "None"}
            
            INTEGRATED ANALYSIS DATA:
            - Cultural Insights: {json.dumps(cultural_insights.get('cultural_insights', {}), indent=2) if cultural_insights.get('success') else 'Cultural analysis failed'}
            - Evidence-Based Nutrition: {json.dumps(nutrition_analysis.get('evidence_based_analysis', {}), indent=2) if nutrition_analysis.get('success') else 'Nutrition analysis failed'}
            
            Please provide comprehensive Malaysian food recommendations including:
            1. 5-7 culturally appropriate Malaysian food recommendations
            2. Cultural significance and traditional context for each recommendation
            3. Evidence-based nutritional benefits and Malaysian Dietary Guidelines compliance
            4. Traditional preparation methods and nutritional impact
            5. Regional variations and seasonal availability considerations
            6. Medical responsibility considerations and safety information
            7. Practical implementation suggestions for Malaysian households
            
            Format response with clear sections, incorporating Malaysian cultural context and scientific evidence.
            """
            
            message = HumanMessage(content=enhanced_prompt)
            response = await self.langchain_model.ainvoke([message])
            
            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "preferences": preferences,
                "restrictions": restrictions,
                "goal": goal,
                "enhanced_recommendations": response.content,
                "cultural_insights": cultural_insights,
                "evidence_based_nutrition": nutrition_analysis,
                "disclaimer": self.DISCLAIMER,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"❌ Enhanced {self.AGENT_NAME} recommendations error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to generate Malaysian food recommendations. Please try again.",
            }

    def get_agent_info(self) -> Dict[str, Any]:
        """Get enhanced information about this agent"""
        return {
            "name": self.AGENT_NAME,
            "role": self.AGENT_ROLE,
            "enhancement_version": "2.0 with Malaysian Nutrition Services",
            "specialization": [
                "Advanced Malaysian meal recognition and analysis",
                "Cultural food insights and traditional wisdom",
                "Evidence-based nutrition framework",
                "Medical responsibility safeguards",
                "Traditional preparation methods analysis",
                "Regional Malaysian food specialties",
                "Seasonal ingredient availability",
                "Malaysian Dietary Guidelines compliance",
                "Personalized Malaysian meal recommendations",
                "Culturally appropriate dietary advice",
            ],
            "malaysian_nutrition_services": [
                "Malaysian meal scanner with cultural context",
                "Cultural food insights database",
                "Evidence-based nutrition framework",
                "Medical responsibility safeguards",
                "Traditional preparation methods analysis",
                "Regional specialties recognition",
                "Seasonal ingredient availability",
            ],
            "can_help_with": [
                "Advanced Malaysian meal analysis with cultural context",
                "Traditional Malaysian food preparation methods",
                "Regional Malaysian food specialties and variations",
                "Evidence-based nutritional information for Malaysian foods",
                "Culturally appropriate meal planning",
                "Malaysian Dietary Guidelines compliance",
                "Traditional food wisdom and cultural practices",
                "Seasonal Malaysian ingredient availability",
                "Medical responsibility in nutrition advice",
                "Personalized Malaysian dietary recommendations",
            ],
            "cannot_help_with": [
                "Fitness routines (redirect to Fitness Guru)",
                "Mental health treatment (redirect to Health Conscious Guru)",
                "Medical diagnoses or treatments",
                "Medication advice",
                "Non-food topics",
            ],
            "langchain_integration": True,
            "malaysian_nutrition_integration": True,
            "disclaimer": self.DISCLAIMER,
        }


# Singleton instance
_food_nutritionist_agent = None


def get_food_nutritionist_agent() -> FoodNutritionistAgent:
    """Get or create Food Nutritionist Agent singleton"""
    global _food_nutritionist_agent

    if _food_nutritionist_agent is None:
        _food_nutritionist_agent = FoodNutritionistAgent()

    return _food_nutritionist_agent

