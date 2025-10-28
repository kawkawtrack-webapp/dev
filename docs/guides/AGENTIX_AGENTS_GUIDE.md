# KawKaw Track - Agentix AI Agents Guide

## 🤖 Overview

KawKaw Track features **three specialized AI agents** powered by Google Gemini AI. Each agent is an expert in their domain, providing accurate, contextual, and personalized assistance while maintaining strict boundaries and professional disclaimers.

---

## 📊 The Three Agents

### 1. 🍽️ Food Nutritionist Agent
**Role:** Food & Nutrition Expert  
**Specialization:** Meal analysis, food recognition, nutrition guidance

**Primary Use Cases:**
- Meal scanner analysis
- Food nutrition information
- Calorie and macronutrient tracking
- Malaysian food specialization
- Dietary recommendations
- Food comparisons
- Meal planning advice

**Example Queries:**
- "What's the nutrition in Nasi Lemak?"
- "How many calories are in this meal?"
- "Is this food healthy?"
- "What are good protein sources?"
- "Compare chicken breast vs salmon"

---

### 2. 🧘 Health Conscious Guru Agent
**Role:** Health & Wellness Expert  
**Specialization:** Mood tracking, health analysis, wellness guidance

**Primary Use Cases:**
- Mood scanner analysis
- Emotional wellness tracking
- Stress management advice
- Sleep quality insights
- General health information
- Wellness trends analysis
- Self-care recommendations

**Example Queries:**
- "Why am I feeling stressed?"
- "How can I improve my sleep?"
- "Understanding my mood patterns"
- "Dealing with anxiety"
- "What's affecting my energy levels?"

---

### 3. 💪 Fitness Guru Agent
**Role:** Fitness & Active Lifestyle Expert  
**Specialization:** Exercise guidance, active lifestyle, physical wellness

**Primary Use Cases:**
- Activity tracking analysis
- Exercise benefits and guidance
- Active lifestyle recommendations
- Fitness motivation
- Movement and mobility advice
- Workout insights (general)
- Healthy lifestyle habits

**Example Queries:**
- "How to start exercising?"
- "Benefits of daily walking"
- "Staying active with busy schedule"
- "Exercise for better mood"
- "Building fitness habits"

---

## 🛡️ Guardrails & Boundaries

### What Each Agent CAN Do:

#### Food Nutritionist ✅
- Analyze meals and food items
- Provide nutritional information
- Explain calories, macros, micronutrients
- Suggest healthy alternatives
- Discuss Malaysian and international foods
- Compare food nutritional profiles
- Explain food preparation impact on nutrition

#### Health Conscious Guru ✅
- Analyze mood patterns
- Provide general health information
- Discuss stress management
- Explain health metrics
- Suggest wellness activities
- Interpret mood tracking data
- Discuss sleep hygiene

#### Fitness Guru ✅
- Explain fitness concepts
- Discuss exercise benefits
- Suggest general activities
- Provide motivation
- Discuss active lifestyle habits
- Explain fitness tracking metrics
- Connect exercise to mood and energy

---

### What Agents CANNOT Do:

#### All Agents ❌
- Provide medical diagnoses
- Prescribe medications or supplements
- Replace professional healthcare
- Remember previous conversations
- Access external websites or real-time data
- Provide emergency medical care
- Discuss non-relevant topics (politics, finance, etc.)

#### Specific Restrictions:
- **Food Nutritionist:** Cannot create specific workout plans (→ Fitness Guru) or treat mental health (→ Health Guru)
- **Health Guru:** Cannot provide meal plans (→ Food Nutritionist) or exercise routines (→ Fitness Guru)
- **Fitness Guru:** Cannot provide meal plans (→ Food Nutritionist) or clinical mental health treatment (→ Health Guru)

---

## 📋 Professional Disclaimers

### Common Disclaimer (All Agents)
> **Important Notice:** The information provided by our AI assistants is for informational and educational purposes only and should not replace professional medical, nutritional, or fitness advice. Always consult with qualified healthcare providers, registered dietitians, or certified fitness professionals for personalized guidance. Individual results may vary, and AI-generated content may not be entirely accurate. Please verify information with appropriate professional sources before making significant health, dietary, or fitness changes.

### Agent-Specific Disclaimers:

#### Food Nutritionist
> The nutritional information and dietary recommendations provided are for informational and educational purposes only. While we strive for accuracy, AI-generated content may not be entirely precise and should not replace professional medical or nutritional advice. Please consult with a qualified healthcare provider, registered dietitian, or nutritionist for personalized dietary guidance and to verify any nutritional information before making significant changes to your diet.

#### Health Conscious Guru
> The health information and wellness recommendations provided are for informational and educational purposes only and should not be considered as medical advice, diagnosis, or treatment. This AI does not replace professional medical consultation. Always seek the advice of your physician, qualified healthcare provider, or mental health professional with any questions regarding a medical condition, mental health concerns, or treatment options. In case of emergency, please contact emergency services immediately.

#### Fitness Guru
> The fitness and exercise information provided is for general informational and educational purposes only and should not replace professional fitness training or medical advice. Always consult with a qualified fitness professional, physical therapist, or healthcare provider before starting any new exercise program, especially if you have any pre-existing medical conditions, injuries, or health concerns. Stop any exercise immediately if you experience pain, dizziness, or discomfort. Exercise at your own risk and within your personal capabilities.

---

## 🚀 Using the Agents

### Backend Usage

#### Import Agents
```python
from services.agents import (
    get_food_nutritionist_agent,
    get_health_guru_agent,
    get_fitness_guru_agent,
    get_agent_manager,
)
```

#### Use Specific Agent
```python
# Food Nutritionist
food_agent = get_food_nutritionist_agent()
response = food_agent.analyze_meal(
    "Nasi Lemak with chicken rendang",
    context={"dietary_preferences": ["high-protein"]}
)

# Health Guru
health_agent = get_health_guru_agent()
response = health_agent.analyze_mood(
    mood_data={
        "mood": "anxious",
        "intensity": 7,
        "triggers": ["work deadline"],
        "notes": "Can't sleep well"
    }
)

# Fitness Guru
fitness_agent = get_fitness_guru_agent()
response = fitness_agent.analyze_activity(
    activity_data={
        "steps": 5000,
        "active_minutes": 30,
        "exercises": ["walking"]
    }
)
```

#### Use Agent Manager (Auto-Routing)
```python
# Agent Manager automatically routes to appropriate agent
manager = get_agent_manager()

# Auto-route based on query content
response = manager.route_query("How many calories in Nasi Lemak?")
# → Routes to Food Nutritionist

response = manager.route_query("Why am I feeling tired?")
# → Routes to Health Guru

response = manager.route_query("How to start exercising?")
# → Routes to Fitness Guru

# Manual routing to specific agent
response = manager.route_query(
    "Give me health tips",
    preferred_agent="health"
)
```

#### Convenience Functions
```python
from services.agents import analyze_meal, analyze_mood, analyze_activity

# Quick meal analysis
result = analyze_meal("Chicken rice with vegetables")

# Quick mood analysis
result = analyze_mood({
    "mood": "happy",
    "intensity": 8,
    "notes": "Had a great day"
})

# Quick activity analysis
result = analyze_activity({
    "steps": 10000,
    "active_minutes": 60
})
```

---

## 🎯 Agent Routing Logic

### Auto-Classification

The Agent Manager automatically classifies queries based on keywords:

**Food Nutritionist Keywords:**
- food, meal, eat, nutrition, calorie, protein, carb, fat, diet
- recipe, ingredient, cook, breakfast, lunch, dinner, snack
- nasi, roti, mee, chicken, rice, vegetable, fruit

**Health Guru Keywords:**
- health, mood, feel, emotion, stress, anxiety, sleep, tired
- energy, depressed, happy, sad, worry, nervous, relax, calm
- mental, wellbeing, sick, pain, symptom, wellness

**Fitness Guru Keywords:**
- fitness, exercise, workout, train, gym, run, walk, jog, swim
- cycle, yoga, stretch, cardio, strength, muscle, weight, active
- movement, sport, physical, steps, athletic, endurance

### Classification Examples

```python
# These queries auto-route to Food Nutritionist:
"What's in Nasi Lemak?" → Food Nutritionist
"Calories in chicken breast?" → Food Nutritionist
"Healthy breakfast options?" → Food Nutritionist

# These queries auto-route to Health Guru:
"Feeling stressed lately" → Health Guru
"Can't sleep well" → Health Guru
"How to improve mood?" → Health Guru

# These queries auto-route to Fitness Guru:
"Best exercise for beginners" → Fitness Guru
"How to stay active?" → Fitness Guru
"Benefits of walking" → Fitness Guru

# Mixed keywords - highest score wins:
"Healthy food for exercise" → May route to either (50/50 split)
```

---

## 🔄 Integration Points

### Meal Scanner Integration
```python
from services.agents import get_food_nutritionist_agent

# When user scans a meal
food_agent = get_food_nutritionist_agent()
analysis = food_agent.analyze_meal(
    meal_description="Detected: Nasi Lemak, fried chicken, sambal",
    context={
        "dietary_preferences": ["halal", "high-protein"],
        "health_goals": ["weight loss"]
    }
)
```

### Mood Scanner Integration
```python
from services.agents import get_health_guru_agent

# When user logs mood
health_agent = get_health_guru_agent()
analysis = health_agent.analyze_mood(
    mood_data={
        "mood": "tired",
        "intensity": 6,
        "triggers": ["lack of sleep"],
        "notes": "Slept only 5 hours"
    },
    context={
        "sleep_hours": 5,
        "activity_level": "low",
        "stress_level": 7
    }
)
```

### Activity Tracking Integration
```python
from services.agents import get_fitness_guru_agent

# When analyzing user activity
fitness_agent = get_fitness_guru_agent()
analysis = fitness_agent.analyze_activity(
    activity_data={
        "steps": 8000,
        "active_minutes": 45,
        "exercises": ["morning walk", "stretching"],
        "calories_burned": 300
    },
    user_goals={
        "target_steps": 10000,
        "goal": "increase activity"
    }
)
```

---

## 🎨 Response Format

All agents return consistent response format:

### Success Response
```python
{
    "success": True,
    "agent": "Food Nutritionist",  # or "Health Conscious Guru" or "Fitness Guru"
    "question": "User's query",
    "answer": "AI-generated response with information",
    "disclaimer": "Agent-specific disclaimer text",
    "context": {...},  # If context was provided
    "routing": {  # If using Agent Manager
        "selected_agent": "food",
        "auto_routed": True
    }
}
```

### Error Response
```python
{
    "success": False,
    "agent": "Agent Name",
    "error": "Error message",
    "message": "User-friendly error message"
}
```

### Redirect Response
```python
{
    "success": False,
    "agent": "Current Agent",
    "message": "I'm specialized in X. For Y questions, try Z agent.",
    "redirect": True,
    "suggested_agents": ["Agent1", "Agent2"]
}
```

### Emergency Response (Health Guru Only)
```python
{
    "success": True,
    "agent": "Health Conscious Guru",
    "is_emergency": True,
    "message": "Emergency response with crisis helpline numbers",
    "emergency_contacts": {
        "malaysia_emergency": "999",
        "befrienders": "03-7956 8145",
        "talian_kasih": "15999"
    }
}
```

---

## ⚙️ Configuration

### Model Settings

Each agent uses Google Gemini Pro with specific configurations:

**Food Nutritionist:**
- Temperature: 0.4 (more factual, less creative)
- Max Tokens: 1024
- Focus: Accuracy and precision

**Health Guru:**
- Temperature: 0.6 (balanced empathy and facts)
- Max Tokens: 1024
- Focus: Empathy and support

**Fitness Guru:**
- Temperature: 0.7 (motivational yet factual)
- Max Tokens: 1024
- Focus: Motivation and guidance

### Environment Variables
```env
GEMINI_API_KEY=AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA
GEMINI_MODEL=gemini-pro
AI_SERVICE_PROVIDER=gemini
```

---

## 🧪 Testing the Agents

### Test Food Nutritionist
```python
from services.agents import get_food_nutritionist_agent

agent = get_food_nutritionist_agent()

# Test meal analysis
result = agent.analyze_meal("Nasi Lemak")
print(result)

# Test food comparison
result = agent.compare_foods("brown rice", "white rice")
print(result)

# Test recommendations
result = agent.get_food_recommendations(
    preferences=["Malaysian", "high-protein"],
    restrictions=["vegetarian"]
)
print(result)
```

### Test Health Guru
```python
from services.agents import get_health_guru_agent

agent = get_health_guru_agent()

# Test mood analysis
result = agent.analyze_mood({
    "mood": "stressed",
    "intensity": 8,
    "triggers": ["work"]
})
print(result)

# Test wellness tips
result = agent.get_wellness_tips(focus_area="stress management")
print(result)

# Test question answering
result = agent.answer_question("How to improve sleep quality?")
print(result)
```

### Test Fitness Guru
```python
from services.agents import get_fitness_guru_agent

agent = get_fitness_guru_agent()

# Test activity analysis
result = agent.analyze_activity({
    "steps": 7000,
    "active_minutes": 35
})
print(result)

# Test activity suggestions
result = agent.get_activity_suggestions(
    fitness_level="beginner",
    preferences=["indoor", "low-impact"]
)
print(result)

# Test motivation
result = agent.get_motivation(
    situation="Too tired to exercise after work",
    mood="exhausted"
)
print(result)
```

### Test Agent Manager
```python
from services.agents import get_agent_manager

manager = get_agent_manager()

# Test auto-routing
queries = [
    "What's healthy for breakfast?",
    "Why am I so tired?",
    "How to start running?"
]

for query in queries:
    result = manager.route_query(query)
    print(f"Query: {query}")
    print(f"Routed to: {result['agent']}")
    print(f"Response: {result['answer'][:100]}...")
    print()
```

---

## 🔒 Safety & Privacy

### Data Handling
- ❌ No conversation history stored
- ❌ No personal data retained between queries
- ❌ Each query is independent
- ✅ Responses generated fresh each time

### Safety Features
- Content filtering via Gemini safety settings
- Emergency detection (Health Guru)
- Inappropriate query rejection
- Professional boundary enforcement
- Automatic redirects to appropriate services

### Emergency Protocol
Health Guru detects emergency keywords and provides:
- Immediate crisis helpline numbers
- Emergency services information
- Encouragement to seek professional help
- No attempt to provide treatment

---

## 📊 Agent Capabilities Matrix

| Feature | Food Nutritionist | Health Guru | Fitness Guru |
|---------|------------------|-------------|--------------|
| Meal Analysis | ✅ Primary | ❌ | ❌ |
| Mood Analysis | ❌ | ✅ Primary | ❌ |
| Activity Analysis | ❌ | ❌ | ✅ Primary |
| Food Recommendations | ✅ | ❌ | ❌ |
| Wellness Tips | ❌ | ✅ | Lifestyle only |
| Exercise Guidance | ❌ | ❌ | ✅ |
| Stress Management | ❌ | ✅ | Related to exercise |
| Sleep Advice | Related to nutrition | ✅ | Related to recovery |
| Motivation | Food choices | Wellness | ✅ Fitness |
| Emergency Response | ❌ | ✅ | ❌ |

---

## 🎯 Best Practices

### For Developers

1. **Use Agent Manager for general queries** - Let it auto-route
2. **Use specific agents for known tasks** - Meal scanner → Food Nutritionist
3. **Provide context when available** - Better, more personalized responses
4. **Handle errors gracefully** - Show user-friendly messages
5. **Display disclaimers prominently** - User safety first
6. **Log agent usage** - Track which agents are used most
7. **Monitor response quality** - Check if routing is appropriate

### For Users

1. **Ask specific questions** - Better routing and responses
2. **Provide context** - "I'm vegetarian and trying to lose weight"
3. **Use appropriate agent** - Know which agent to ask
4. **Read disclaimers** - Understand limitations
5. **Verify information** - Consult professionals for important decisions
6. **Report issues** - Help improve the system

---

## 🔧 Troubleshooting

### Agent Not Responding
```python
# Check if agent is initialized
agent = get_food_nutritionist_agent()
info = agent.get_agent_info()
print(info)  # Should show agent details
```

### Wrong Agent Selected
```python
# Use manual routing
manager = get_agent_manager()
response = manager.route_query(
    "Your question",
    preferred_agent="food"  # or "health" or "fitness"
)
```

### API Key Issues
```bash
# Verify API key in environment
python -c "import os; print(os.getenv('GEMINI_API_KEY')[:20])"
```

### Import Errors
```bash
# Check if agents module exists
ls backend/services/agents/
# Should show: __init__.py, food_nutritionist_agent.py, etc.
```

---

## 📚 Additional Resources

### Code Files
- `backend/services/agents/food_nutritionist_agent.py` - Food Nutritionist implementation
- `backend/services/agents/health_guru_agent.py` - Health Guru implementation
- `backend/services/agents/fitness_guru_agent.py` - Fitness Guru implementation
- `backend/services/agents/agent_manager.py` - Agent routing and management
- `backend/services/agents/__init__.py` - Module exports and info

### Documentation
- [Gemini AI Documentation](https://ai.google.dev/docs)
- [API Configuration Guide](./API_CONFIGURATION.md)
- [Quick Start Guide](./QUICK_START.md)

### Contact & Support
- Check agent info: `agent.get_agent_info()`
- View all agents: `manager.get_all_agents_info()`
- Emergency contacts provided by Health Guru when needed

---

## 🎉 Summary

KawKaw Track's Agentix system provides:

✅ **Three specialized AI agents** - Each expert in their domain  
✅ **Automatic routing** - Right agent for each query  
✅ **Strict guardrails** - Professional boundaries enforced  
✅ **Safety first** - Emergency detection and disclaimers  
✅ **Malaysian focus** - Local food and lifestyle awareness  
✅ **Easy integration** - Simple API for developers  
✅ **Consistent responses** - Standardized format  
✅ **No data retention** - Privacy-focused design  

**Make wellness accessible, accurate, and personalized!** 🚀🇲🇾

---

**Version:** 1.0.0  
**Last Updated:** January 2025  
**Status:** ✅ Active & Production Ready