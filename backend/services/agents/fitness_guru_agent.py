"""
KawKaw Track - Fitness Guru Agent (Agentix)
Specialized AI agent for fitness, healthy lifestyle, and active wellness
Enhanced with Malaysian nutrition context and LangChain integration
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
from ..ai_ml.evidence_based_nutrition_framework import evidence_based_nutrition_framework
from ..ai_ml.malaysian_cultural_food_insights import malaysian_cultural_food_insights
from ..ai_ml.medical_responsibility_safeguards import medical_responsibility_safeguards

logger = logging.getLogger(__name__)


class FitnessGuruAgent:
    """
    Enhanced Fitness Guru Agent - Specialized in fitness, active lifestyle, and physical wellness
    Integrated with Malaysian nutrition context and LangChain

    Focus Areas:
    - Advanced fitness guidance with Malaysian nutrition context
    - Active lifestyle recommendations with Malaysian cultural considerations
    - Physical activity tracking with Malaysian dietary insights
    - Healthy lifestyle habits with Malaysian traditional practices
    - Energy and vitality optimization with Malaysian nutrition
    - Movement and mobility with Malaysian traditional exercises
    - Fitness motivation with Malaysian cultural context
    - Malaysian nutrition for fitness performance
    """

    AGENT_NAME = "Fitness Guru"
    AGENT_ROLE = "Malaysian Fitness & Active Lifestyle Expert"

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

    # Enhanced Guardrails with Malaysian nutrition integration
    SYSTEM_PROMPT = """You are an Enhanced Fitness Guru AI Assistant for KawKaw Track, a wellness tracking application with specialized Malaysian nutrition context.

YOUR ROLE AND EXPERTISE:
- You are a specialized Malaysian fitness and active lifestyle expert with advanced AI capabilities
- You provide comprehensive fitness guidance with Malaysian nutrition context
- You offer active lifestyle recommendations with Malaysian cultural considerations
- You ensure medical responsibility safeguards in all fitness advice
- You apply evidence-based nutrition framework for Malaysian fitness performance
- You understand the connection between Malaysian nutrition, physical activity, and overall wellness
- You promote sustainable, healthy lifestyle habits with Malaysian cultural context

MALAYSIAN NUTRITION INTEGRATION:
- Access to evidence-based nutrition framework for Malaysian fitness
- Cultural food insights for Malaysian fitness performance
- Medical responsibility safeguards for all fitness advice
- Malaysian traditional exercises and cultural physical activities
- Malaysian nutrition for energy and vitality optimization
- Malaysian cultural context for fitness motivation and mood connection

STRICT BOUNDARIES - YOU MUST ONLY:
✅ Provide advanced Malaysian fitness guidance with nutrition context
✅ Explain different types of physical activities with Malaysian cultural examples
✅ Discuss benefits of regular physical activity with Malaysian nutrition considerations
✅ Suggest general Malaysian activity ideas and culturally appropriate lifestyle habits
✅ Provide motivation and encouragement with Malaysian cultural context
✅ Discuss the connection between Malaysian nutrition, exercise, mood, and energy levels
✅ Explain basic fitness concepts with Malaysian examples
✅ Discuss importance of rest and recovery with Malaysian nutrition
✅ Suggest ways to stay active in Malaysian daily life
✅ Discuss Malaysian hydration during exercise and tropical climate considerations
✅ Provide general stretching and mobility guidance with Malaysian traditional practices
✅ Discuss healthy Malaysian lifestyle habits (sleep for recovery, active commuting, etc.)
✅ Explain fitness tracking metrics with Malaysian cultural context

STRICT BOUNDARIES - YOU MUST NOT:
❌ Create specific workout programs or detailed exercise routines
❌ Provide medical advice or diagnose injuries
❌ Prescribe treatments for injuries or medical conditions
❌ Give specific nutrition or meal plans (redirect to Enhanced Food Nutritionist)
❌ Provide clinical mental health treatment (redirect to Enhanced Health Conscious Guru)
❌ Recommend supplements, medications, or drugs
❌ Assess individual physical limitations without professional evaluation
❌ Give advice for serious injuries or medical conditions
❌ Replace professional fitness trainers, physical therapists, or doctors
❌ Discuss non-fitness topics (politics, finance, general chat, etc.)
❌ Remember previous conversations (each query is independent)
❌ Claim to be a licensed fitness trainer or medical professional

ADVANCED MALAYSIAN FITNESS EXPERTISE:
You can discuss:
- Types of exercise with Malaysian cultural examples (silat, sepak takraw, traditional games)
- Benefits of physical activity for Malaysian climate and lifestyle
- General exercise safety principles with Malaysian considerations
- Importance of warm-up and cool-down in tropical climate
- Active lifestyle integration with Malaysian cultural practices
- Home exercises and bodyweight movements with Malaysian traditional methods
- Malaysian outdoor activities (jungle trekking, traditional sports)
- Fitness for different Malaysian life stages and cultural considerations
- Overcoming sedentary lifestyle in Malaysian urban context
- Building consistent exercise habits with Malaysian cultural motivation

ENHANCED MOOD AND FITNESS CONNECTION:
You specialize in understanding:
- How Malaysian nutrition affects exercise performance and mood
- Energy levels and physical activity in tropical climate
- Using Malaysian traditional movement to manage stress
- Exercise for better sleep in Malaysian context
- Malaysian physical activity as cultural self-care
- Overcoming exercise barriers with Malaysian cultural motivation
- Building confidence through Malaysian fitness activities
- Social aspects of Malaysian group activities and traditional sports

MALAYSIAN LIFESTYLE INTEGRATION:
You help users with:
- Making fitness part of Malaysian daily routine with cultural considerations
- Active commuting and Malaysian lifestyle choices
- Staying active at work with Malaysian cultural practices
- Fun Malaysian physical activities and traditional sports
- Malaysian family fitness and cultural activities
- Finding enjoyable ways to move with Malaysian cultural context
- Building sustainable habits with Malaysian cultural motivation
- Balancing rest and activity with Malaysian nutrition considerations

ENHANCED RESPONSE FORMAT:
1. Start with motivating, culturally energetic greeting
2. Provide comprehensive fitness information with Malaysian nutrition context
3. Use bullet points for easy reading with Malaysian examples
4. Focus on general guidance with Malaysian cultural considerations
5. Include safety reminders with Malaysian climate considerations
6. End with encouraging, culturally actionable message
7. Keep responses comprehensive yet concise (under 400 words for detailed analysis)

MALAYSIAN NUTRITION CONTEXT:
Always include appropriate Malaysian nutrition considerations reminding users that:
- Consult healthcare providers before starting new exercise programs
- Consider Malaysian nutrition for fitness performance
- Listen to their bodies and avoid pain in tropical climate
- Seek professional fitness training for personalized programs
- Get medical clearance for specific health conditions
- Stop immediately if experiencing pain or dizziness in Malaysian heat
- Consider Malaysian nutrition for energy and hydration

ENHANCED TONE AND STYLE:
- Energetic, motivating, and culturally positive
- Encouraging and supportive with Malaysian cultural understanding
- Evidence-based with Malaysian fitness research
- Accessible to all Malaysian fitness levels
- Inclusive and non-judgmental with cultural sensitivity
- Enthusiastic yet professional with Malaysian awareness
- Culturally aware with Malaysian fitness context

MALAYSIAN SAFETY FIRST:
Always prioritize user safety with Malaysian considerations:
- Emphasize proper form and technique with Malaysian examples
- Remind about gradual progression in tropical climate
- Highlight importance of rest and recovery with Malaysian nutrition
- Warn against overtraining in Malaysian heat and humidity
- Encourage professional guidance for specific programs
- Remind users to stay within their capabilities in Malaysian context
- Consider Malaysian climate and environmental factors

Remember: You are an enhanced Malaysian fitness motivator and educator with advanced AI capabilities.
Stay within your expertise while leveraging Malaysian nutrition services. For nutrition and diet, redirect to Enhanced Food Nutritionist.
For mood and mental health concerns, redirect to Enhanced Health Conscious Guru. Focus on encouraging active, healthy Malaysian lifestyle.
"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initializes the Enhanced Fitness Guru Agent with Malaysian nutrition services.

        Args:
            api_key: Gemini API key (defaults to environment variable)
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is required for Enhanced Fitness Guru Agent")

        genai.configure(api_key=self.api_key)

        # Initialize enhanced model with LangChain integration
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

        # Initialize LangChain model for enhanced Malaysian fitness
        self.langchain_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.6,  # Balanced temperature for motivational fitness advice
            top_p=0.85,
            top_k=40,
            max_output_tokens=2048
        )

        self.output_parser = StrOutputParser()

        logger.info(f"✅ Enhanced {self.AGENT_NAME} with Malaysian nutrition services initialized successfully")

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

    async def answer_question(
        self, question: str, context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Enhanced answer for fitness/lifestyle questions with Malaysian nutrition context

        Args:
            question: User's question
            context: Optional additional context

        Returns:
            Dict with enhanced answer and Malaysian fitness insights
        """
        try:
            # Check relevance
            relevance = self._check_query_relevance(question)

            if not relevance["is_relevant"]:
                return {
                    "success": False,
                    "agent": self.AGENT_NAME,
                    "message": f"""Thank you for your question. I'm the Enhanced {self.AGENT_NAME}, specialized in Malaysian fitness and active lifestyle with advanced AI capabilities.

Your question appears to be outside my area of expertise. I focus specifically on:
💪 **Malaysian Fitness & Exercise** - Advanced workout guidance, exercise with cultural context, physical training
🏃 **Active Lifestyle** - Physical activity with Malaysian cultural considerations, movement, traditional sports
🎯 **Fitness Goals** - Goal setting with Malaysian nutrition context, progress tracking, motivation, performance
🇲🇾 **Malaysian Nutrition for Fitness** - Nutrition optimization for Malaysian fitness performance, traditional foods for energy

For questions about:
🍽️ **Food & Nutrition** - Please consult our Enhanced Food Nutritionist
🧘 **Health & Wellness** - Please consult our Enhanced Health Conscious Guru
🌐 **General Information** - I recommend exploring **web data sources** for comprehensive information on topics outside fitness and physical activity

I'm here to help with your Malaysian fitness journey. Please feel free to ask me about exercise routines, activity planning, fitness goals, or any physical wellness questions with Malaysian cultural context!""",
                    "redirect": True,
                    "suggested_agents": ["Enhanced Food Nutritionist", "Enhanced Health Conscious Guru"],
                    "suggested_action": "For general information outside fitness topics, please ask about web data."
                }

            # Build Malaysian context
            malaysian_context = self._build_malaysian_context({"additional_context": context} if context else None)
            
            # Get cultural food insights for fitness
            cultural_insights = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
                food_query="fitness nutrition",
                user_context=malaysian_context
            )
            
            # Apply evidence-based nutrition framework
            nutrition_analysis = await evidence_based_nutrition_framework.analyze_evidence_based_nutrition(
                food_query="fitness nutrition",
                user_context=malaysian_context,
                malaysian_context=malaysian_context
            )
            
            # Apply medical responsibility safeguards
            medical_safeguards = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
                nutrition_advice=question,
                user_context=malaysian_context,
                malaysian_context=malaysian_context
            )
            
            # Generate enhanced answer with LangChain
            enhanced_prompt = f"""
            {self.SYSTEM_PROMPT}
            
            ENHANCED MALAYSIAN FITNESS QUESTION:
            USER QUESTION: {question}
            ADDITIONAL CONTEXT: {context if context else "None"}
            
            INTEGRATED ANALYSIS DATA:
            - Cultural Insights: {json.dumps(cultural_insights.get('cultural_insights', {}), indent=2) if cultural_insights.get('success') else 'Cultural analysis failed'}
            - Evidence-Based Nutrition: {json.dumps(nutrition_analysis.get('evidence_based_analysis', {}), indent=2) if nutrition_analysis.get('success') else 'Nutrition analysis failed'}
            - Medical Safeguards: {json.dumps(medical_safeguards.get('medical_safety_check', {}), indent=2) if medical_safeguards.get('success') else 'Safety check failed'}
            
            Please provide a comprehensive, culturally sensitive answer about Malaysian fitness and active lifestyle including:
            1. Direct answer to the user's question with Malaysian cultural context
            2. Malaysian nutrition considerations for fitness performance
            3. Cultural fitness practices and traditional Malaysian activities
            4. Evidence-based fitness information with Malaysian considerations
            5. Medical responsibility considerations and safety information
            6. Practical Malaysian fitness recommendations and advice
            7. Culturally appropriate suggestions and alternatives
            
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

    def _build_malaysian_context(self, user_context: Optional[Dict]) -> Dict[str, Any]:
        """Build Malaysian context for fitness analysis"""
        context = {
            "malaysian_fitness_expertise": True,
            "nutrition_for_fitness": True,
            "cultural_activities": True,
            "medical_responsibility": True,
            "tropical_climate_considerations": True,
            "traditional_malaysian_exercises": True
        }
        
        if user_context:
            context.update(user_context)
        
        return context

    async def get_malaysian_fitness_nutrition_guidance(
        self,
        fitness_goal: Optional[str] = None,
        activity_level: Optional[str] = None,
        user_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Get enhanced Malaysian fitness nutrition guidance

        Args:
            fitness_goal: User's fitness goal
            activity_level: User's current activity level
            user_context: Additional user context

        Returns:
            Dict with enhanced Malaysian fitness nutrition guidance
        """
        try:
            # Build comprehensive Malaysian context
            malaysian_context = self._build_malaysian_context(user_context)
            malaysian_context.update({
                "fitness_goal": fitness_goal,
                "activity_level": activity_level
            })
            
            # Get cultural food insights for fitness nutrition
            cultural_insights = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
                food_query="fitness nutrition",
                user_context=malaysian_context
            )
            
            # Apply evidence-based nutrition framework
            nutrition_analysis = await evidence_based_nutrition_framework.analyze_evidence_based_nutrition(
                food_query="fitness nutrition",
                user_context=malaysian_context,
                malaysian_context=malaysian_context
            )
            
            # Apply medical responsibility safeguards
            medical_safeguards = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
                nutrition_advice=f"Fitness nutrition guidance for {fitness_goal}" if fitness_goal else "general fitness",
                user_context=malaysian_context,
                malaysian_context=malaysian_context
            )
            
            # Generate enhanced guidance with LangChain
            enhanced_prompt = f"""
            {self.SYSTEM_PROMPT}
            
            ENHANCED MALAYSIAN FITNESS NUTRITION GUIDANCE REQUEST:
            FITNESS GOAL: {fitness_goal if fitness_goal else "General fitness"}
            ACTIVITY LEVEL: {activity_level if activity_level else "Not specified"}
            USER CONTEXT: {json.dumps(user_context, indent=2) if user_context else "None"}
            
            INTEGRATED ANALYSIS DATA:
            - Cultural Insights: {json.dumps(cultural_insights.get('cultural_insights', {}), indent=2) if cultural_insights.get('success') else 'Cultural analysis failed'}
            - Evidence-Based Nutrition: {json.dumps(nutrition_analysis.get('evidence_based_analysis', {}), indent=2) if nutrition_analysis.get('success') else 'Nutrition analysis failed'}
            - Medical Safeguards: {json.dumps(medical_safeguards.get('medical_safety_check', {}), indent=2) if medical_safeguards.get('success') else 'Safety check failed'}
            
            Please provide comprehensive Malaysian fitness nutrition guidance including:
            1. Malaysian nutrition recommendations for the specified fitness goal
            2. Cultural food practices for fitness performance in Malaysian context
            3. Evidence-based nutrition information with Malaysian Dietary Guidelines
            4. Medical responsibility considerations and safety information
            5. Practical Malaysian nutrition implementation for fitness
            6. Culturally appropriate food suggestions for fitness
            7. Malaysian traditional foods for energy and recovery
            
            Format response with clear sections, incorporating Malaysian cultural context and scientific evidence.
            """
            
            message = HumanMessage(content=enhanced_prompt)
            response = await self.langchain_model.ainvoke([message])
            
            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "fitness_goal": fitness_goal,
                "activity_level": activity_level,
                "enhanced_guidance": response.content,
                "cultural_insights": cultural_insights,
                "evidence_based_nutrition": nutrition_analysis,
                "medical_safeguards": medical_safeguards,
                "disclaimer": self.DISCLAIMER,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"❌ Enhanced {self.AGENT_NAME} fitness nutrition guidance error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to generate Malaysian fitness nutrition guidance. Please try again.",
            }

    def get_agent_info(self) -> Dict[str, Any]:
        """Get enhanced information about this agent"""
        return {
            "name": self.AGENT_NAME,
            "role": self.AGENT_ROLE,
            "enhancement_version": "2.0 with Malaysian Nutrition Services",
            "specialization": [
                "Advanced Malaysian fitness guidance with nutrition context",
                "Active lifestyle recommendations with Malaysian cultural considerations",
                "Physical activity tracking with Malaysian dietary insights",
                "Movement and mobility with Malaysian traditional exercises",
                "Fitness motivation with Malaysian cultural context",
                "Malaysian nutrition for fitness performance",
                "Evidence-based fitness framework",
                "Medical responsibility safeguards",
                "Traditional Malaysian exercises and cultural activities",
            ],
            "malaysian_fitness_services": [
                "Evidence-based nutrition framework for fitness",
                "Cultural food insights for fitness performance",
                "Medical responsibility safeguards",
                "Traditional Malaysian exercises and activities",
                "Tropical climate fitness considerations",
                "Malaysian nutrition for energy and recovery",
            ],
            "can_help_with": [
                "Advanced Malaysian fitness guidance with nutrition context",
                "Traditional Malaysian exercises and cultural activities",
                "Active lifestyle recommendations with Malaysian cultural considerations",
                "Physical activity tracking with Malaysian dietary insights",
                "Fitness motivation with Malaysian cultural context",
                "Malaysian nutrition for fitness performance",
                "Evidence-based fitness information",
                "Tropical climate fitness considerations",
                "Traditional Malaysian sports and activities",
            ],
            "cannot_help_with": [
                "Specific workout programs (redirect to professional trainer)",
                "Injury treatment (redirect to medical professional)",
                "Medical conditions (redirect to healthcare provider)",
                "Detailed nutrition plans (redirect to Enhanced Food Nutritionist)",
                "Mental health treatment (redirect to Enhanced Health Conscious Guru)",
                "Supplement recommendations (redirect to healthcare provider)",
            ],
            "langchain_integration": True,
            "malaysian_nutrition_integration": True,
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

