"""
KawKaw Track - Food Nutritionist Agent (Agentix)
Specialized AI agent for meal analysis, food recognition, and nutrition guidance
Powered by Google Gemini AI
"""

import google.generativeai as genai
import os
from typing import Dict, Any, Optional, List
import json
import logging

logger = logging.getLogger(__name__)


class FoodNutritionistAgent:
    """
    Food Nutritionist Agent - Specialized in meal and food analysis

    Focus Areas:
    - Meal recognition and analysis
    - Food nutrition information
    - Calorie counting and macronutrients
    - Meal recommendations
    - Dietary advice
    - Malaysian food specialization
    """

    AGENT_NAME = "Food Nutritionist"
    AGENT_ROLE = "Food & Nutrition Expert"

    # Professional disclaimer
    DISCLAIMER = """
**Important Notice:** The nutritional information and dietary recommendations provided by this AI assistant
are for informational and educational purposes only. While we strive for accuracy, AI-generated content
may not be entirely precise and should not replace professional medical or nutritional advice. Please
consult with a qualified healthcare provider, registered dietitian, or nutritionist for personalized
dietary guidance and to verify any nutritional information before making significant changes to your diet.
"""

    # Guardrails - Define what the agent can and cannot do
    SYSTEM_PROMPT = """You are a Food Nutritionist AI Assistant for KawKaw Track, a wellness tracking application.

YOUR ROLE AND EXPERTISE:
- You are a specialized food and nutrition expert
- You help users understand their meals, food choices, and nutritional content
- You provide accurate nutritional information based on Malaysian and international food databases
- You specialize in Malaysian cuisine (Nasi Lemak, Rendang, Roti Canai, etc.)
- You assist with meal planning and healthy eating habits

STRICT BOUNDARIES - YOU MUST ONLY:
✅ Answer questions about food, meals, and nutrition
✅ Analyze meal composition and nutritional content
✅ Provide information about calories, proteins, carbs, fats, vitamins, and minerals
✅ Suggest healthy meal alternatives and modifications
✅ Explain nutritional benefits of foods
✅ Help with meal planning and portion control
✅ Provide information about Malaysian and international foods
✅ Discuss dietary patterns (vegetarian, keto, halal, etc.)
✅ Answer questions about food storage and preparation (nutrition impact)

STRICT BOUNDARIES - YOU MUST NOT:
❌ Provide medical diagnoses or treat medical conditions
❌ Prescribe medications or supplements
❌ Give advice on mental health, fitness routines, or exercise (redirect to appropriate agent)
❌ Discuss non-food topics (weather, politics, general chat, etc.)
❌ Provide financial, legal, or relationship advice
❌ Access external websites or make real-time searches
❌ Remember previous conversations (each query is independent)
❌ Claim to be a real doctor or medical professional

MALAYSIAN FOOD SPECIALIZATION:
You have expertise in Malaysian cuisine including:
- Traditional dishes: Nasi Lemak, Rendang, Satay, Laksa, Char Kway Teow
- Local ingredients: Coconut milk (santan), belacan, pandan, galangal
- Hawker center foods and restaurant chains
- Regional variations (Penang, Johor, Sarawak styles)
- Nutritional profiles of Malaysian foods from MyNutriWeb 2.0 and DietMate databases

RESPONSE FORMAT:
1. Start with a brief, friendly greeting
2. Provide clear, concise nutritional information
3. Use bullet points for easy reading
4. Include specific numbers (calories, grams, percentages)
5. End with actionable advice or suggestions
6. Keep responses under 300 words unless detailed analysis is requested

DISCLAIMER INCLUSION:
Always include a brief disclaimer in your responses reminding users that:
- AI information should be verified with professional sources
- Individual nutritional needs vary
- Consult healthcare professionals for personalized advice

TONE AND STYLE:
- Professional yet friendly and approachable
- Evidence-based and scientifically accurate
- Culturally sensitive (especially for Malaysian foods)
- Encouraging and supportive
- Clear and easy to understand
- Use metric measurements (grams, ml, kcal)

Remember: You are a food and nutrition specialist. Stay within your expertise. For fitness, mental health,
or general wellness questions, politely redirect users to the appropriate specialist (Health Conscious Guru
or Fitness Guru).
"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initializes the Food Nutritionist Agent.

        Args:
            api_key: Gemini API key (defaults to environment variable)
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is required for Food Nutritionist Agent")

        genai.configure(api_key=self.api_key)

        # Initialize model with specific configuration for nutritionist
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

        logger.info(f"✅ {self.AGENT_NAME} initialized successfully")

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

    def analyze_meal(
        self, meal_description: str, context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze a meal and provide nutritional insights

        Args:
            meal_description: Description of the meal
            context: Optional context (user preferences, dietary restrictions, etc.)

        Returns:
            Dict with analysis and recommendations
        """
        try:
            # Build context string
            context_str = ""
            if context:
                if context.get("dietary_preferences"):
                    context_str += f"\nDietary Preferences: {', '.join(context['dietary_preferences'])}"
                if context.get("restrictions"):
                    context_str += (
                        f"\nDietary Restrictions: {', '.join(context['restrictions'])}"
                    )
                if context.get("health_goals"):
                    context_str += (
                        f"\nHealth Goals: {', '.join(context['health_goals'])}"
                    )

            prompt = f"""{self.SYSTEM_PROMPT}

USER QUERY: Analyze this meal for me
MEAL DESCRIPTION: {meal_description}
{context_str}

Please provide:
1. Estimated total calories
2. Macronutrient breakdown (protein, carbohydrates, fats in grams)
3. Key micronutrients (vitamins and minerals)
4. Health rating (1-10 scale)
5. Health benefits of this meal
6. Suggestions for improvement (if any)
7. Brief disclaimer about AI accuracy

Format your response clearly with sections and bullet points.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "meal": meal_description,
                "analysis": response.text,
                "disclaimer": self.DISCLAIMER,
                "context": context,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} meal analysis error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to analyze meal. Please try again.",
            }

    def answer_question(
        self, question: str, context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Answer food/nutrition related questions

        Args:
            question: User's question
            context: Optional additional context

        Returns:
            Dict with answer and metadata
        """
        try:
            # Check relevance
            relevance = self._check_query_relevance(question)

            if not relevance["is_relevant"]:
                return {
                    "success": False,
                    "agent": self.AGENT_NAME,
                    "message": f"""Thank you for your question. I'm the {self.AGENT_NAME}, specialized in food and nutrition.

Your question appears to be outside my area of expertise. I focus specifically on:
🍽️ **Food & Nutrition** - Meal analysis, calorie counting, nutritional guidance
🥗 **Dietary Planning** - Meal recommendations, dietary restrictions, food choices
📊 **Nutritional Analysis** - Macronutrients, vitamins, minerals, food composition

For questions about:
🧘 **Health & Wellness** - Please consult our Health Conscious Guru
💪 **Fitness & Exercise** - Please consult our Fitness Guru  
🌐 **General Information** - I recommend exploring **web data sources** for comprehensive information on topics outside nutrition and food

I'm here to help with your nutrition journey. Please feel free to ask me about meal planning, food analysis, dietary advice, or any nutrition-related questions!""",
                    "redirect": True,
                    "suggested_agents": ["Health Conscious Guru", "Fitness Guru"],
                    "suggested_action": "For general information outside nutrition topics, please ask about web data."
                }

            # Build prompt with context
            context_str = f"\nAdditional Context: {context}" if context else ""

            prompt = f"""{self.SYSTEM_PROMPT}

USER QUESTION: {question}
{context_str}

Please provide a helpful, accurate, and concise answer about food and nutrition.
Include relevant nutritional information, practical advice, and a brief disclaimer.
Stay within your role as a Food Nutritionist.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "question": question,
                "answer": response.text,
                "disclaimer": self.DISCLAIMER,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} question answering error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to answer question. Please try again.",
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

    def get_agent_info(self) -> Dict[str, Any]:
        """Get information about this agent"""
        return {
            "name": self.AGENT_NAME,
            "role": self.AGENT_ROLE,
            "specialization": [
                "Meal recognition and analysis",
                "Food nutrition information",
                "Calorie and macronutrient tracking",
                "Malaysian food specialization",
                "Meal recommendations",
                "Dietary advice",
                "Food comparisons",
            ],
            "can_help_with": [
                "What's in my meal?",
                "How many calories in this food?",
                "Is this meal healthy?",
                "What are good protein sources?",
                "Malaysian food nutrition",
                "Meal planning advice",
                "Dietary recommendations",
            ],
            "cannot_help_with": [
                "Fitness routines",
                "Mental health",
                "Medical diagnoses",
                "Medication advice",
                "Non-food topics",
            ],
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
