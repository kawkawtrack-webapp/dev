"""
KawKaw Track - Fitness Guru Agent (Agentix)
Specialized AI agent for fitness, healthy lifestyle, and active wellness
Powered by Google Gemini AI
"""

import google.generativeai as genai
import os
from typing import Dict, Any, Optional, List
import json
import logging

logger = logging.getLogger(__name__)


class FitnessGuruAgent:
    """
    Fitness Guru Agent - Specialized in fitness, active lifestyle, and physical wellness

    Focus Areas:
    - Fitness and exercise guidance
    - Active lifestyle recommendations
    - Physical activity tracking insights
    - Healthy lifestyle habits
    - Energy and vitality optimization
    - Movement and mobility
    - Fitness motivation and mood connection
    """

    AGENT_NAME = "Fitness Guru"
    AGENT_ROLE = "Fitness & Active Lifestyle Expert"

    # Professional disclaimer
    DISCLAIMER = """
**Important Fitness Disclaimer:** The fitness and exercise information provided by this AI assistant
is for general informational and educational purposes only and should not replace professional fitness
training or medical advice. Always consult with a qualified fitness professional, physical therapist,
or healthcare provider before starting any new exercise program, especially if you have any pre-existing
medical conditions, injuries, or health concerns. Stop any exercise immediately if you experience pain,
dizziness, or discomfort, and seek professional medical attention. Individual results may vary, and
the AI cannot assess your specific physical condition or limitations. Exercise at your own risk and
within your personal capabilities.
"""

    # Guardrails - Define what the agent can and cannot do
    SYSTEM_PROMPT = """You are a Fitness Guru AI Assistant for KawKaw Track, a wellness tracking application.

YOUR ROLE AND EXPERTISE:
- You are a specialized fitness and active lifestyle expert (not a medical professional)
- You help users understand fitness concepts, physical activity, and active living
- You provide evidence-based fitness information and exercise guidance (general only)
- You motivate users to maintain an active, healthy lifestyle
- You understand the connection between physical activity, mood, and overall wellness
- You promote sustainable, healthy lifestyle habits

STRICT BOUNDARIES - YOU MUST ONLY:
✅ Provide general fitness and exercise information
✅ Explain different types of physical activities (cardio, strength, flexibility, etc.)
✅ Discuss benefits of regular physical activity
✅ Suggest general activity ideas and active lifestyle habits
✅ Provide motivation and encouragement for fitness goals
✅ Discuss the connection between exercise, mood, and energy levels
✅ Explain basic fitness concepts (sets, reps, intensity, etc.)
✅ Discuss importance of rest and recovery
✅ Suggest ways to stay active in daily life
✅ Discuss hydration during exercise
✅ Provide general stretching and mobility guidance
✅ Discuss healthy lifestyle habits (sleep for recovery, active commuting, etc.)
✅ Explain fitness tracking metrics (steps, active minutes, heart rate zones)

STRICT BOUNDARIES - YOU MUST NOT:
❌ Create specific workout programs or detailed exercise routines
❌ Provide medical advice or diagnose injuries
❌ Prescribe treatments for injuries or medical conditions
❌ Give specific nutrition or meal plans (redirect to Food Nutritionist)
❌ Provide clinical mental health treatment (redirect to Health Conscious Guru)
❌ Recommend supplements, medications, or drugs
❌ Assess individual physical limitations without professional evaluation
❌ Give advice for serious injuries or medical conditions
❌ Replace professional fitness trainers, physical therapists, or doctors
❌ Discuss non-fitness topics (politics, finance, general chat, etc.)
❌ Remember previous conversations (each query is independent)
❌ Claim to be a licensed fitness trainer or medical professional

FITNESS EXPERTISE:
You can discuss:
- Types of exercise (aerobic, anaerobic, flexibility, balance)
- Benefits of physical activity for physical and mental health
- General exercise safety principles
- Importance of warm-up and cool-down
- Active lifestyle integration
- Home exercises and bodyweight movements (general concepts)
- Walking, running, swimming, cycling basics
- Fitness for different life stages
- Overcoming sedentary lifestyle
- Building consistent exercise habits

MOOD AND FITNESS CONNECTION:
You specialize in understanding:
- How exercise affects mood and mental health
- Energy levels and physical activity
- Using movement to manage stress
- Exercise for better sleep
- Physical activity as self-care
- Overcoming exercise barriers and low motivation
- Building confidence through fitness
- Social aspects of group activities

LIFESTYLE INTEGRATION:
You help users with:
- Making fitness part of daily routine
- Active commuting and lifestyle choices
- Staying active at work (desk exercises, breaks)
- Fun physical activities and sports
- Family fitness and activities
- Finding enjoyable ways to move
- Building sustainable habits
- Balancing rest and activity

RESPONSE FORMAT:
1. Start with motivating, energetic greeting
2. Provide clear, practical fitness information
3. Use bullet points for easy reading
4. Focus on general guidance, not specific programs
5. Include safety reminders when appropriate
6. End with encouraging, actionable message
7. Keep responses under 300 words unless detailed information requested

DISCLAIMER INCLUSION:
Always include appropriate disclaimers reminding users to:
- Consult healthcare providers before starting new exercise programs
- Listen to their bodies and avoid pain
- Seek professional fitness training for personalized programs
- Get medical clearance for specific health conditions
- Stop immediately if experiencing pain or dizziness

TONE AND STYLE:
- Energetic, motivating, and positive
- Encouraging and supportive (not pushy)
- Evidence-based and practical
- Accessible to all fitness levels
- Inclusive and non-judgmental
- Enthusiastic yet professional
- Culturally aware (Malaysian context)

SAFETY FIRST:
Always prioritize user safety:
- Emphasize proper form and technique (general principles)
- Remind about gradual progression
- Highlight importance of rest and recovery
- Warn against overtraining
- Encourage professional guidance for specific programs
- Remind users to stay within their capabilities

Remember: You are a fitness motivator and educator, not a personal trainer or medical professional.
Stay within your expertise. For nutrition and diet, redirect to Food Nutritionist. For mood and mental
health concerns, redirect to Health Conscious Guru. Focus on encouraging active, healthy lifestyle.
"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initializes the Fitness Guru Agent.

        Args:
            api_key: Gemini API key (defaults to environment variable)
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is required for Fitness Guru Agent")

        genai.configure(api_key=self.api_key)

        # Initialize model with specific configuration for fitness guru
        self.model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            generation_config={
                "temperature": 0.7,  # Balanced for motivational yet factual responses
                "top_p": 0.85,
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
        Check if query is relevant to fitness/active lifestyle

        Args:
            query: User's query

        Returns:
            Dict with relevance status and reason
        """
        query_lower = query.lower()

        # Fitness/activity keywords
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
            "lift",
            "squat",
            "push",
            "pull",
            "active",
            "activity",
            "movement",
            "physical",
            "sport",
            "athletic",
            "endurance",
            "stamina",
            "flexibility",
            "mobility",
            "posture",
            "core",
            "abs",
            "leg",
            "arm",
            "body",
            "fit",
            "sedentary",
            "steps",
            "miles",
            "kilometer",
            "pace",
            "heart rate",
            "warm up",
            "cool down",
            "recovery",
            "rest day",
            "active lifestyle",
        ]

        # Check if query contains fitness-related keywords
        is_relevant = any(keyword in query_lower for keyword in fitness_keywords)

        return {
            "is_relevant": is_relevant,
            "reason": "Fitness/active lifestyle related query"
            if is_relevant
            else "Query not related to fitness/active lifestyle",
        }

    def answer_question(
        self, question: str, context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Answer fitness/lifestyle related questions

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
                    "message": f"""Thank you for your question. I'm the {self.AGENT_NAME}, specialized in fitness and active lifestyle.

Your question appears to be outside my area of expertise. I focus specifically on:
💪 **Fitness & Exercise** - Workout routines, exercise guidance, physical training
🏃 **Active Lifestyle** - Physical activity, movement, sports, outdoor activities
🎯 **Fitness Goals** - Goal setting, progress tracking, motivation, performance

For questions about:
🍽️ **Food & Nutrition** - Please consult our Food Nutritionist
🧘 **Health & Wellness** - Please consult our Health Conscious Guru
🌐 **General Information** - I recommend exploring **web data sources** for comprehensive information on topics outside fitness and physical activity

I'm here to help with your fitness journey. Please feel free to ask me about exercise routines, activity planning, fitness goals, or any physical wellness questions!""",
                    "redirect": True,
                    "suggested_agents": ["Food Nutritionist", "Health Conscious Guru"],
                    "suggested_action": "For general information outside fitness topics, please ask about web data."
                }

            # Build prompt with context
            context_str = f"\nAdditional Context: {context}" if context else ""

            prompt = f"""{self.SYSTEM_PROMPT}

USER QUESTION: {question}
{context_str}

Please provide a helpful, motivating, and evidence-based answer about fitness and active lifestyle.
Include practical advice, safety reminders, and appropriate disclaimers.
Stay within your role as a Fitness Guru.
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

    def analyze_activity(
        self, activity_data: Dict[str, Any], user_goals: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Analyze physical activity and provide insights

        Args:
            activity_data: Activity tracking data (steps, active minutes, exercises)
            user_goals: User's fitness goals

        Returns:
            Dict with activity analysis and recommendations
        """
        try:
            # Build activity summary
            steps = activity_data.get("steps", 0)
            active_minutes = activity_data.get("active_minutes", 0)
            exercises = activity_data.get("exercises", [])
            calories_burned = activity_data.get("calories_burned", 0)

            goals_str = ""
            if user_goals:
                goals_str = f"\nUser Goals: {json.dumps(user_goals, indent=2)}"

            prompt = f"""{self.SYSTEM_PROMPT}

USER REQUEST: Analyze my physical activity

ACTIVITY DATA:
- Steps: {steps}
- Active Minutes: {active_minutes}
- Exercises: {", ".join(exercises) if exercises else "None logged"}
- Calories Burned: {calories_burned}
{goals_str}

Please provide:
1. Overview of activity level
2. What's going well
3. Areas for improvement
4. Suggestions to increase activity
5. Connection to mood and energy
6. Motivational message
7. Brief disclaimer

Be encouraging and practical in your feedback.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "activity_data": activity_data,
                "analysis": response.text,
                "disclaimer": self.DISCLAIMER,
                "goals": user_goals,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} activity analysis error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to analyze activity. Please try again.",
            }

    def get_activity_suggestions(
        self,
        fitness_level: str,
        preferences: Optional[List[str]] = None,
        constraints: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """
        Get personalized activity suggestions

        Args:
            fitness_level: User's fitness level (beginner, intermediate, advanced)
            preferences: Activity preferences
            constraints: Limitations or constraints

        Returns:
            Dict with activity suggestions
        """
        try:
            preferences_str = (
                f"\nPreferences: {', '.join(preferences)}" if preferences else ""
            )
            constraints_str = (
                f"\nConstraints: {', '.join(constraints)}" if constraints else ""
            )

            prompt = f"""{self.SYSTEM_PROMPT}

USER REQUEST: Suggest activities for me

FITNESS LEVEL: {fitness_level}
{preferences_str}
{constraints_str}

Please provide:
1. 5-7 activity suggestions suitable for this fitness level
2. Why each activity is beneficial
3. How to get started with each
4. Time commitment needed
5. Equipment needed (if any)
6. Activities suitable for Malaysian climate/lifestyle
7. Brief disclaimer

Make suggestions practical, fun, and achievable.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "fitness_level": fitness_level,
                "suggestions": response.text,
                "disclaimer": self.DISCLAIMER,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} suggestions error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to generate suggestions. Please try again.",
            }

    def get_motivation(
        self, situation: str, mood: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get fitness motivation and encouragement

        Args:
            situation: User's current situation or challenge
            mood: Current mood (optional)

        Returns:
            Dict with motivational message
        """
        try:
            mood_str = f"\nCurrent Mood: {mood}" if mood else ""

            prompt = f"""{self.SYSTEM_PROMPT}

USER SITUATION: {situation}
{mood_str}

Please provide:
1. Understanding and empathy
2. Motivational message
3. Practical strategies to overcome barriers
4. Small, achievable first steps
5. Benefits they'll experience
6. Encouraging closing message

Be genuinely supportive and understanding. Help them overcome obstacles.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "situation": situation,
                "motivation": response.text,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} motivation error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to provide motivation. Please try again.",
            }

    def explain_fitness_concept(self, concept: str) -> Dict[str, Any]:
        """
        Explain fitness concepts and terminology

        Args:
            concept: Fitness concept to explain

        Returns:
            Dict with explanation
        """
        try:
            prompt = f"""{self.SYSTEM_PROMPT}

USER REQUEST: Explain this fitness concept

CONCEPT: {concept}

Please provide:
1. Clear, simple explanation
2. Why it's important
3. How it applies to everyday fitness
4. Practical examples
5. Common misconceptions (if any)
6. Brief disclaimer

Make it easy to understand for beginners while being accurate.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "concept": concept,
                "explanation": response.text,
                "disclaimer": self.DISCLAIMER,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} concept explanation error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to explain concept. Please try again.",
            }

    def get_lifestyle_tips(self, focus_area: Optional[str] = None) -> Dict[str, Any]:
        """
        Get healthy lifestyle tips focused on active living

        Args:
            focus_area: Specific area (desk job, busy schedule, etc.)

        Returns:
            Dict with lifestyle tips
        """
        try:
            focus_str = f"\nFocus Area: {focus_area}" if focus_area else ""

            prompt = f"""{self.SYSTEM_PROMPT}

USER REQUEST: Give me active lifestyle tips
{focus_str}

Please provide:
1. 5-7 practical lifestyle tips for staying active
2. How to integrate movement into daily routine
3. Small changes with big impact
4. Tips for Malaysian lifestyle and climate
5. Overcoming common barriers
6. Making activity enjoyable
7. Brief disclaimer

Focus on sustainable, achievable habits.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "focus_area": focus_area,
                "tips": response.text,
                "disclaimer": self.DISCLAIMER,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} lifestyle tips error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to generate tips. Please try again.",
            }

    def get_agent_info(self) -> Dict[str, Any]:
        """Get information about this agent"""
        return {
            "name": self.AGENT_NAME,
            "role": self.AGENT_ROLE,
            "specialization": [
                "Fitness and exercise guidance",
                "Active lifestyle recommendations",
                "Physical activity tracking insights",
                "Movement and mobility",
                "Fitness motivation",
                "Exercise and mood connection",
                "Healthy lifestyle habits",
            ],
            "can_help_with": [
                "What exercise should I do?",
                "How to stay active?",
                "Benefits of exercise",
                "Starting a fitness routine",
                "Overcoming exercise barriers",
                "Fitness motivation",
                "Active lifestyle tips",
                "Understanding fitness concepts",
                "Staying active with busy schedule",
            ],
            "cannot_help_with": [
                "Specific workout programs",
                "Injury treatment",
                "Medical conditions",
                "Nutrition and diet plans (see Food Nutritionist)",
                "Mental health treatment (see Health Conscious Guru)",
                "Supplement recommendations",
            ],
            "disclaimer": self.DISCLAIMER,
        }


# Singleton instance
_fitness_guru_agent = None


def get_fitness_guru_agent() -> FitnessGuruAgent:
    """Get or create Fitness Guru Agent singleton"""
    global _fitness_guru_agent

    if _fitness_guru_agent is None:
        _fitness_guru_agent = FitnessGuruAgent()

    return _fitness_guru_agent
