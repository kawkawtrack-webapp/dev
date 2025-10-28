"""
KawKaw Track - Agentix Out-of-Scope Response Templates
Professional responses for queries outside agent expertise areas
"""

# Main out-of-scope response for completely unrelated queries
MAIN_OUT_OF_SCOPE_RESPONSE = """Thank you for your question. I appreciate your interest in getting information.

I'm Agentix, an AI assistant specialized in health, nutrition, and fitness guidance. Your current question appears to be outside my areas of expertise, which focus specifically on:

🍽️ **Nutrition & Food** - Meal analysis, dietary guidance, nutritional information
🧘 **Health & Wellness** - Mood tracking, stress management, general wellness
💪 **Fitness & Activity** - Exercise guidance, activity analysis, physical wellness

For questions about other topics such as technology, finance, travel, entertainment, or general information, I'd recommend exploring **web data sources** or search engines that can provide you with comprehensive and up-to-date information on those subjects.

If you have any questions related to your health, nutrition, or fitness journey, I'd be more than happy to help! Please feel free to ask me about meal planning, wellness tips, exercise guidance, or any health-related concerns."""

# Food Nutritionist out-of-scope response
FOOD_NUTRITIONIST_OUT_OF_SCOPE = """Thank you for your question. I'm the Food Nutritionist, specialized in food and nutrition.

Your question appears to be outside my area of expertise. I focus specifically on:
🍽️ **Food & Nutrition** - Meal analysis, calorie counting, nutritional guidance
🥗 **Dietary Planning** - Meal recommendations, dietary restrictions, food choices
📊 **Nutritional Analysis** - Macronutrients, vitamins, minerals, food composition

For questions about:
🧘 **Health & Wellness** - Please consult our Health Conscious Guru
💪 **Fitness & Exercise** - Please consult our Fitness Guru  
🌐 **General Information** - I recommend exploring **web data sources** for comprehensive information on topics outside nutrition and food

I'm here to help with your nutrition journey. Please feel free to ask me about meal planning, food analysis, dietary advice, or any nutrition-related questions!"""

# Health Guru out-of-scope response
HEALTH_GURU_OUT_OF_SCOPE = """Thank you for your question. I'm the Health Conscious Guru, specialized in health, wellness, and mood analysis.

Your question appears to be outside my area of expertise. I focus specifically on:
🧘 **Health & Wellness** - Mood tracking, stress management, mental wellbeing
😴 **Sleep & Energy** - Sleep patterns, fatigue, energy levels  
💭 **Emotional Support** - Anxiety, stress relief, emotional wellness

For questions about:
🍽️ **Food & Nutrition** - Please consult our Food Nutritionist
💪 **Fitness & Exercise** - Please consult our Fitness Guru
🌐 **General Information** - I recommend exploring **web data sources** for comprehensive information on topics outside health and wellness

I'm here to help with your health and wellness journey. Please feel free to ask me about mood, stress, sleep, emotional wellbeing, or any health-related concerns!"""

# Fitness Guru out-of-scope response
FITNESS_GURU_OUT_OF_SCOPE = """Thank you for your question. I'm the Fitness Guru, specialized in fitness and active lifestyle.

Your question appears to be outside my area of expertise. I focus specifically on:
💪 **Fitness & Exercise** - Workout routines, exercise guidance, physical training
🏃 **Active Lifestyle** - Physical activity, movement, sports, outdoor activities
🎯 **Fitness Goals** - Goal setting, progress tracking, motivation, performance

For questions about:
🍽️ **Food & Nutrition** - Please consult our Food Nutritionist
🧘 **Health & Wellness** - Please consult our Health Conscious Guru
🌐 **General Information** - I recommend exploring **web data sources** for comprehensive information on topics outside fitness and physical activity

I'm here to help with your fitness journey. Please feel free to ask me about exercise routines, activity planning, fitness goals, or any physical wellness questions!"""

# Common web data redirection message
WEB_DATA_REDIRECTION = "For general information outside our health, nutrition, and fitness expertise, please ask about web data for comprehensive and up-to-date information."

# Professional closing for all out-of-scope responses
PROFESSIONAL_CLOSING = "Thank you for your understanding, and I look forward to helping you with topics within my area of expertise!"

def get_out_of_scope_response(agent_type: str) -> dict:
    """
    Get standardized out-of-scope response for specific agent
    
    Args:
        agent_type: Type of agent ('food', 'health', 'fitness', 'main')
    
    Returns:
        Dict with standardized out-of-scope response
    """
    responses = {
        'main': {
            'message': MAIN_OUT_OF_SCOPE_RESPONSE,
            'suggested_action': WEB_DATA_REDIRECTION,
            'agent': 'Agentix System'
        },
        'food': {
            'message': FOOD_NUTRITIONIST_OUT_OF_SCOPE,
            'suggested_action': WEB_DATA_REDIRECTION,
            'agent': 'Food Nutritionist',
            'suggested_agents': ['Health Conscious Guru', 'Fitness Guru']
        },
        'health': {
            'message': HEALTH_GURU_OUT_OF_SCOPE,
            'suggested_action': WEB_DATA_REDIRECTION,
            'agent': 'Health Conscious Guru',
            'suggested_agents': ['Food Nutritionist', 'Fitness Guru']
        },
        'fitness': {
            'message': FITNESS_GURU_OUT_OF_SCOPE,
            'suggested_action': WEB_DATA_REDIRECTION,
            'agent': 'Fitness Guru',
            'suggested_agents': ['Food Nutritionist', 'Health Conscious Guru']
        }
    }
    
    response_data = responses.get(agent_type, responses['main'])
    
    return {
        'success': False,
        'agent': response_data['agent'],
        'message': response_data['message'],
        'redirect': True,
        'out_of_scope': True,
        'suggested_action': response_data['suggested_action'],
        'suggested_agents': response_data.get('suggested_agents', [])
    }

# Keywords that indicate completely out-of-scope queries
OUT_OF_SCOPE_KEYWORDS = [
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

def is_completely_out_of_scope(query: str) -> bool:
    """
    Check if query is completely outside health/nutrition/fitness scope
    
    Args:
        query: User's query
    
    Returns:
        Boolean indicating if query is out of scope
    """
    query_lower = query.lower()
    return any(keyword in query_lower for keyword in OUT_OF_SCOPE_KEYWORDS)