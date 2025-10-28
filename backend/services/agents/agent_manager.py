"""
KawKaw Track - Agent Manager (Agentix)
Routes user queries to the appropriate specialized AI agent
Powered by Google Gemini AI
"""

import logging
from typing import Dict, Any, Optional, List
from .food_nutritionist_agent import get_food_nutritionist_agent, FoodNutritionistAgent
from .health_guru_agent import get_health_guru_agent, HealthGuruAgent
from .fitness_guru_agent import get_fitness_guru_agent, FitnessGuruAgent

logger = logging.getLogger(__name__)


class AgentManager:
    """
    Agent Manager - Routes queries to appropriate specialized agents

    Available Agents:
    1. Food Nutritionist - Meal scanner, food analysis, nutrition
    2. Health Conscious Guru - Mood tracking, general health, wellness
    3. Fitness Guru - Exercise, active lifestyle, physical fitness
    """

    def __init__(self):
        """Initialize Agent Manager with all specialized agents"""
        self.food_agent = get_food_nutritionist_agent()
        self.health_agent = get_health_guru_agent()
        self.fitness_agent = get_fitness_guru_agent()

        logger.info("✅ Agent Manager initialized with 3 specialized agents")

    def _classify_query(self, query: str) -> Dict[str, Any]:
        """
        Classify query to determine which agent should handle it

        Args:
            query: User's query

        Returns:
            Dict with classification results
        """
        query_lower = query.lower()

        # Food/Nutrition keywords (Food Nutritionist)
        food_keywords = [
            "food",
            "meal",
            "eat",
            "nutrition",
            "calorie",
            "protein",
            "carb",
            "fat",
            "diet",
            "recipe",
            "ingredient",
            "cook",
            "nasi",
            "roti",
            "mee",
            "chicken",
            "rice",
            "vegetable",
            "breakfast",
            "lunch",
            "dinner",
            "snack",
            "hungry",
            "vitamin",
        ]

        # Health/Wellness keywords (Health Guru)
        health_keywords = [
            "health",
            "mood",
            "feel",
            "emotion",
            "stress",
            "anxiety",
            "sleep",
            "tired",
            "energy",
            "depressed",
            "happy",
            "sad",
            "worry",
            "nervous",
            "relax",
            "calm",
            "mental",
            "wellbeing",
            "sick",
            "pain",
            "symptom",
            "wellness",
            "mindful",
        ]

        # Fitness/Exercise keywords (Fitness Guru)
        fitness_keywords = [
            "fitness",
            "exercise",
            "workout",
            "train",
            "gym",
            "run",
            "walk",
            "jog",
            "swim",
            "cycle",
            "yoga",
            "stretch",
            "cardio",
            "strength",
            "muscle",
            "weight",
            "active",
            "movement",
            "sport",
            "physical",
            "steps",
            "athletic",
            "endurance",
        ]

        # Count keyword matches
        food_score = sum(1 for kw in food_keywords if kw in query_lower)
        health_score = sum(1 for kw in health_keywords if kw in query_lower)
        fitness_score = sum(1 for kw in fitness_keywords if kw in query_lower)

        # Check for completely out-of-scope topics
        out_of_scope_keywords = [
            "weather", "politics", "finance", "stock", "investment", "money", "bank",
            "technology", "programming", "code", "software", "computer", "phone",
            "travel", "vacation", "hotel", "flight", "booking", "tourism",
            "entertainment", "movie", "music", "game", "celebrity", "news",
            "shopping", "product", "review", "price", "discount", "sale",
            "education", "school", "university", "course", "degree", "study",
            "job", "career", "work", "employment", "salary", "interview",
            "legal", "law", "lawyer", "court", "contract", "rights",
            "religion", "spiritual", "prayer", "church", "temple", "mosque",
            "sports", "football", "soccer", "basketball", "tennis", "match",
            "history", "historical", "ancient", "war", "battle", "empire",
            "science", "physics", "chemistry", "biology", "research", "experiment"
        ]
        
        out_of_scope_score = sum(1 for kw in out_of_scope_keywords if kw in query_lower)

        # Determine best agent
        max_score = max(food_score, health_score, fitness_score)

        # If query contains out-of-scope keywords and no relevant keywords
        if out_of_scope_score > 0 and max_score == 0:
            return {
                "agent": "out_of_scope",
                "confidence": 0.9,
                "reason": "Query is outside health, nutrition, and fitness scope",
            }

        if max_score == 0:
            # No clear match, default to Health Guru for general queries
            return {
                "agent": "health",
                "confidence": 0.3,
                "reason": "General query - routing to Health Guru",
            }

        if food_score == max_score:
            return {
                "agent": "food",
                "confidence": food_score / (food_score + health_score + fitness_score),
                "reason": "Food/Nutrition related query",
            }
        elif health_score == max_score:
            return {
                "agent": "health",
                "confidence": health_score
                / (food_score + health_score + fitness_score),
                "reason": "Health/Wellness related query",
            }
        else:
            return {
                "agent": "fitness",
                "confidence": fitness_score
                / (food_score + health_score + fitness_score),
                "reason": "Fitness/Exercise related query",
            }

    def route_query(
        self,
        query: str,
        context: Optional[Dict] = None,
        preferred_agent: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Route query to the appropriate agent

        Args:
            query: User's query
            context: Optional context information
            preferred_agent: Optional agent preference ('food', 'health', 'fitness')

        Returns:
            Dict with agent response
        """
        try:
            # Use preferred agent if specified
            if preferred_agent:
                agent_type = preferred_agent.lower()
            else:
                # Auto-classify query
                classification = self._classify_query(query)
                agent_type = classification["agent"]

                logger.info(
                    f"📍 Query classified as '{agent_type}' "
                    f"(confidence: {classification['confidence']:.2f})"
                )

            # Route to appropriate agent
            if agent_type == "out_of_scope":
                logger.info(f"🚫 Query is out of scope - providing professional redirection")
                response = {
                    "success": False,
                    "agent": "Agentix System",
                    "message": """Thank you for your question. I appreciate your interest in getting information.

I'm Agentix, an AI assistant specialized in health, nutrition, and fitness guidance. Your current question appears to be outside my areas of expertise, which focus specifically on:

🍽️ **Nutrition & Food** - Meal analysis, dietary guidance, nutritional information
🧘 **Health & Wellness** - Mood tracking, stress management, general wellness
💪 **Fitness & Activity** - Exercise guidance, activity analysis, physical wellness

For questions about other topics such as technology, finance, travel, entertainment, or general information, I'd recommend exploring **web data sources** or search engines that can provide you with comprehensive and up-to-date information on those subjects.

If you have any questions related to your health, nutrition, or fitness journey, I'd be more than happy to help! Please feel free to ask me about meal planning, wellness tips, exercise guidance, or any health-related concerns.""",
                    "redirect": True,
                    "out_of_scope": True,
                    "suggested_action": "Please ask about web data for general information, or ask me about health, nutrition, or fitness topics."
                }
            elif agent_type == "food":
                logger.info(f"🍽️ Routing to Food Nutritionist")
                response = self.food_agent.answer_question(
                    query, str(context) if context else None
                )

            elif agent_type == "fitness":
                logger.info(f"💪 Routing to Fitness Guru")
                response = self.fitness_agent.answer_question(
                    query, str(context) if context else None
                )

            else:  # health
                logger.info(f"🧘 Routing to Health Conscious Guru")
                response = self.health_agent.answer_question(
                    query, str(context) if context else None
                )

            # Add routing metadata
            response["routing"] = {
                "selected_agent": agent_type,
                "auto_routed": preferred_agent is None,
            }

            return response

        except Exception as e:
            logger.error(f"❌ Agent routing error: {e}")
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to process query. Please try again.",
            }

    def analyze_meal_with_agent(
        self, meal_description: str, context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze meal using Food Nutritionist agent

        Args:
            meal_description: Description of the meal
            context: Optional context (dietary preferences, etc.)

        Returns:
            Dict with meal analysis
        """
        logger.info(f"🍽️ Analyzing meal with Food Nutritionist")
        return self.food_agent.analyze_meal(meal_description, context)

    def analyze_mood_with_agent(
        self, mood_data: Dict[str, Any], context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze mood using Health Conscious Guru agent

        Args:
            mood_data: Mood tracking data
            context: Optional context (sleep, activities, etc.)

        Returns:
            Dict with mood analysis
        """
        logger.info(f"🧘 Analyzing mood with Health Conscious Guru")
        return self.health_agent.analyze_mood(mood_data, context)

    def analyze_activity_with_agent(
        self, activity_data: Dict[str, Any], user_goals: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze activity using Fitness Guru agent

        Args:
            activity_data: Activity tracking data
            user_goals: User's fitness goals

        Returns:
            Dict with activity analysis
        """
        logger.info(f"💪 Analyzing activity with Fitness Guru")
        return self.fitness_agent.analyze_activity(activity_data, user_goals)

    def get_food_recommendations(
        self,
        preferences: List[str],
        restrictions: Optional[List[str]] = None,
        goal: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Get food recommendations from Food Nutritionist"""
        logger.info(f"🍽️ Getting food recommendations from Food Nutritionist")
        return self.food_agent.get_food_recommendations(preferences, restrictions, goal)

    def get_wellness_tips(
        self, focus_area: Optional[str] = None, user_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Get wellness tips from Health Conscious Guru"""
        logger.info(f"🧘 Getting wellness tips from Health Conscious Guru")
        return self.health_agent.get_wellness_tips(focus_area, user_context)

    def get_activity_suggestions(
        self,
        fitness_level: str,
        preferences: Optional[List[str]] = None,
        constraints: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """Get activity suggestions from Fitness Guru"""
        logger.info(f"💪 Getting activity suggestions from Fitness Guru")
        return self.fitness_agent.get_activity_suggestions(
            fitness_level, preferences, constraints
        )

    def compare_foods(self, food1: str, food2: str) -> Dict[str, Any]:
        """Compare foods using Food Nutritionist"""
        logger.info(f"🍽️ Comparing foods with Food Nutritionist")
        return self.food_agent.compare_foods(food1, food2)

    def get_fitness_motivation(
        self, situation: str, mood: Optional[str] = None
    ) -> Dict[str, Any]:
        """Get fitness motivation from Fitness Guru"""
        logger.info(f"💪 Getting motivation from Fitness Guru")
        return self.fitness_agent.get_motivation(situation, mood)

    def explain_fitness_concept(self, concept: str) -> Dict[str, Any]:
        """Explain fitness concept using Fitness Guru"""
        logger.info(f"💪 Explaining concept with Fitness Guru")
        return self.fitness_agent.explain_fitness_concept(concept)

    def get_all_agents_info(self) -> Dict[str, Any]:
        """Get information about all available agents"""
        return {
            "agents": [
                self.food_agent.get_agent_info(),
                self.health_agent.get_agent_info(),
                self.fitness_agent.get_agent_info(),
            ],
            "routing": {
                "description": "Queries are automatically routed to the most appropriate agent",
                "manual_routing": "You can specify preferred agent: food, health, or fitness",
                "default_agent": "Health Conscious Guru (for general queries)",
            },
            "features": {
                "meal_analysis": "Food Nutritionist",
                "mood_tracking": "Health Conscious Guru",
                "activity_analysis": "Fitness Guru",
                "general_chat": "Auto-routed to best agent",
            },
        }

    def get_agent_by_name(self, agent_name: str):
        """
        Get specific agent by name

        Args:
            agent_name: 'food', 'health', or 'fitness'

        Returns:
            Agent instance or None
        """
        agents = {
            "food": self.food_agent,
            "health": self.health_agent,
            "fitness": self.fitness_agent,
        }
        return agents.get(agent_name.lower())


# Singleton instance
_agent_manager = None


def get_agent_manager() -> AgentManager:
    """Get or create Agent Manager singleton"""
    global _agent_manager

    if _agent_manager is None:
        _agent_manager = AgentManager()

    return _agent_manager


# Convenience functions
def route_to_agent(
    query: str, context: Optional[Dict] = None, preferred_agent: Optional[str] = None
):
    """Quick function to route query to appropriate agent"""
    manager = get_agent_manager()
    return manager.route_query(query, context, preferred_agent)


def analyze_meal(meal_description: str, context: Optional[Dict] = None):
    """Quick function to analyze meal with Food Nutritionist"""
    manager = get_agent_manager()
    return manager.analyze_meal_with_agent(meal_description, context)


def analyze_mood(mood_data: Dict[str, Any], context: Optional[Dict] = None):
    """Quick function to analyze mood with Health Guru"""
    manager = get_agent_manager()
    return manager.analyze_mood_with_agent(mood_data, context)


def analyze_activity(activity_data: Dict[str, Any], user_goals: Optional[Dict] = None):
    """Quick function to analyze activity with Fitness Guru"""
    manager = get_agent_manager()
    return manager.analyze_activity_with_agent(activity_data, user_goals)
