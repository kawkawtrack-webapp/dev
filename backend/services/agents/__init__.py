"""
KawKaw Track - Agentix AI Agents Module
Three specialized AI agents powered by Google Gemini AI
"""

from .food_nutritionist_agent import (
    FoodNutritionistAgent,
    get_food_nutritionist_agent,
)
from .health_guru_agent import (
    HealthGuruAgent,
    get_health_guru_agent,
)
from .fitness_guru_agent import (
    FitnessGuruAgent,
    get_fitness_guru_agent,
)
from .agent_manager import (
    AgentManager,
    get_agent_manager,
    route_to_agent,
    analyze_meal,
    analyze_mood,
    analyze_activity,
)

__all__ = [
    # Agent Classes
    "FoodNutritionistAgent",
    "HealthGuruAgent",
    "FitnessGuruAgent",
    "AgentManager",
    # Singleton Getters
    "get_food_nutritionist_agent",
    "get_health_guru_agent",
    "get_fitness_guru_agent",
    "get_agent_manager",
    # Convenience Functions
    "route_to_agent",
    "analyze_meal",
    "analyze_mood",
    "analyze_activity",
]

# Agent Information
AGENTS = {
    "food_nutritionist": {
        "name": "Food Nutritionist",
        "role": "Food & Nutrition Expert",
        "focus": "Meal analysis, food recognition, nutrition guidance",
        "emoji": "🍽️",
    },
    "health_guru": {
        "name": "Health Conscious Guru",
        "role": "Health & Wellness Expert",
        "focus": "Mood tracking, health analysis, wellness guidance",
        "emoji": "🧘",
    },
    "fitness_guru": {
        "name": "Fitness Guru",
        "role": "Fitness & Active Lifestyle Expert",
        "focus": "Exercise guidance, active lifestyle, physical wellness",
        "emoji": "💪",
    },
}

# Professional Disclaimer (Common to all agents)
COMMON_DISCLAIMER = """
**Important Notice:** The information provided by our AI assistants is for
informational and educational purposes only and should not replace professional
medical, nutritional, or fitness advice. Always consult with qualified healthcare
providers, registered dietitians, or certified fitness professionals for
personalized guidance. Individual results may vary, and AI-generated content
may not be entirely accurate. Please verify information with appropriate
professional sources before making significant health, dietary, or fitness changes.
"""

__version__ = "1.0.0"
__author__ = "KawKaw Track Development Team"
