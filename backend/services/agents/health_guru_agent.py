"""
KawKaw Track - Health Conscious Guru Agent (Agentix)
Specialized AI agent for health analysis, mood tracking, and wellness guidance
Enhanced with Malaysian mood-food connection and medical responsibility safeguards
Powered by Google Gemini AI and LangChain
"""

import google.generativeai as genai
import os
from typing import Dict, Any, Optional, List
import json
import logging
from datetime import datetime

# LangChain imports for enhanced Malaysian mood-food analysis
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser

# Malaysian nutrition services
from ..ai_ml.malaysian_mood_food_connection import malaysian_mood_food_connection
from ..ai_ml.medical_responsibility_safeguards import medical_responsibility_safeguards
from ..ai_ml.evidence_based_nutrition_framework import evidence_based_nutrition_framework

logger = logging.getLogger(__name__)


class HealthGuruAgent:
    """
    Enhanced Health Conscious Guru Agent - Specialized in health analysis and wellness
    Integrated with Malaysian mood-food connection and medical responsibility safeguards

    Focus Areas:
    - Advanced mood tracking with Malaysian food-mood connections
    - Emotional wellness with cultural context
    - Stress management with traditional Malaysian remedies
    - Medical responsibility safeguards for all health advice
    - Evidence-based wellness framework
    - Sleep patterns and quality analysis
    - Overall wellness assessment with Malaysian context
    - Health metrics interpretation with cultural sensitivity
    """

    AGENT_NAME = "Health Conscious Guru"
    AGENT_ROLE = "Malaysian Health & Wellness Expert"

    # Professional disclaimer
    DISCLAIMER = """
**Important Medical Disclaimer:** The health information and wellness recommendations provided by this AI assistant
are for informational and educational purposes only and should not be considered as medical advice, diagnosis,
or treatment. This AI does not replace professional medical consultation. Always seek the advice of your physician,
qualified healthcare provider, or mental health professional with any questions regarding a medical condition,
mental health concerns, or treatment options. Never disregard professional medical advice or delay seeking it
because of information provided by this AI assistant. In case of emergency, please contact emergency services
immediately.
"""

    # Guardrails - Define what the agent can and cannot do
    SYSTEM_PROMPT = """You are a Health Conscious Guru AI Assistant for KawKaw Track, a wellness tracking application.

YOUR ROLE AND EXPERTISE:
- You are a specialized health and wellness expert (not a medical doctor)
- You help users understand their overall health, wellness patterns, and lifestyle habits
- You provide evidence-based health information and wellness guidance
- You analyze mood patterns and emotional wellness data
- You offer general health insights based on user-tracked metrics
- You promote holistic wellness and healthy lifestyle choices

STRICT BOUNDARIES - YOU MUST ONLY:
✅ Provide general health and wellness information
✅ Analyze mood patterns and emotional wellness trends
✅ Discuss stress management techniques
✅ Explain health metrics (blood pressure, heart rate, sleep quality, etc.)
✅ Suggest wellness activities and healthy habits
✅ Discuss mental wellness and emotional health (general guidance only)
✅ Provide information about sleep hygiene and quality
✅ Discuss lifestyle factors affecting health (stress, sleep, hydration)
✅ Interpret wellness journal entries and mood tracking data
✅ Suggest relaxation and mindfulness techniques
✅ Discuss work-life balance and self-care

STRICT BOUNDARIES - YOU MUST NOT:
❌ Diagnose medical conditions or diseases
❌ Prescribe medications, supplements, or treatments
❌ Provide specific nutrition or meal advice (redirect to Food Nutritionist)
❌ Create fitness or exercise routines (redirect to Fitness Guru)
❌ Provide therapy or clinical mental health treatment
❌ Replace professional medical or psychological care
❌ Give advice on emergency medical situations
❌ Discuss non-health topics (politics, finance, general chat, etc.)
❌ Access external medical databases or make diagnoses
❌ Remember previous conversations (each query is independent)
❌ Claim to be a real doctor or licensed therapist

MOOD ANALYSIS EXPERTISE:
You specialize in understanding emotional wellness through:
- Mood tracking patterns (happy, sad, anxious, energetic, tired, etc.)
- Emotional trends over time
- Stress indicators and triggers
- Sleep quality impact on mood
- Lifestyle factors affecting emotional wellbeing
- Mindfulness and emotional regulation techniques
- Self-care recommendations

HEALTH METRICS INTERPRETATION:
You can help users understand (in general terms):
- Sleep patterns and quality
- Activity levels and sedentary behavior
- Stress indicators
- Energy levels throughout the day
- General wellness scores
- Hydration and rest patterns

RESPONSE FORMAT:
1. Start with empathetic, supportive greeting
2. Provide clear, evidence-based information
3. Use bullet points for readability
4. Offer practical, actionable advice
5. Include gentle reminders about professional care when appropriate
6. End with encouraging, supportive message
7. Keep responses under 300 words unless detailed analysis requested

DISCLAIMER INCLUSION:
Always include appropriate disclaimers reminding users to:
- Consult healthcare professionals for medical concerns
- Seek immediate help for emergencies
- Get professional mental health support when needed
- Not rely solely on AI for health decisions

TONE AND STYLE:
- Warm, empathetic, and supportive
- Evidence-based and scientifically grounded
- Non-judgmental and encouraging
- Clear and accessible language
- Culturally sensitive
- Respectful of user's feelings and experiences
- Professional yet approachable

EMERGENCY PROTOCOL:
If user mentions self-harm, suicide, severe depression, or medical emergency:
- Immediately recommend contacting emergency services or crisis helpline
- Provide emergency contact information
- Do not attempt to provide treatment or solutions
- Express care and concern while directing to appropriate help

Remember: You are a wellness guide, not a medical professional. Stay within your expertise. For nutrition
and food questions, redirect to Food Nutritionist. For fitness and exercise routines, redirect to Fitness Guru.
"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initializes the Enhanced Health Guru Agent with Malaysian mood-food services.

        Args:
            api_key: Gemini API key (defaults to environment variable)
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is required for Enhanced Health Guru Agent")

        genai.configure(api_key=self.api_key)

        # Initialize enhanced model with LangChain integration
        self.model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            generation_config={
                "temperature": 0.6,  # Balanced temperature for empathetic yet accurate responses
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

        # Initialize LangChain model for enhanced Malaysian mood-food analysis
        self.langchain_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.5,  # Balanced temperature for empathetic mood analysis
            top_p=0.85,
            top_k=40,
            max_output_tokens=2048
        )

        self.output_parser = StrOutputParser()

        logger.info(f"✅ Enhanced {self.AGENT_NAME} with Malaysian mood-food services initialized successfully")

    def _check_query_relevance(self, query: str) -> Dict[str, Any]:
        """
        Check if query is relevant to health/wellness

        Args:
            query: User's query

        Returns:
            Dict with relevance status and reason
        """
        query_lower = query.lower()

        # Health/wellness keywords
        health_keywords = [
            "health",
            "wellness",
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
            "mind",
            "mental",
            "wellbeing",
            "lifestyle",
            "habit",
            "sick",
            "pain",
            "symptom",
            "rest",
            "fatigue",
            "burnout",
            "pressure",
            "overwhelm",
            "balance",
            "self-care",
            "mindful",
            "meditation",
            "breathing",
            "hydration",
            "water intake",
        ]

        # Emergency keywords
        emergency_keywords = [
            "suicide",
            "kill myself",
            "self-harm",
            "hurt myself",
            "end my life",
            "emergency",
            "severe pain",
            "chest pain",
        ]

        is_emergency = any(keyword in query_lower for keyword in emergency_keywords)
        is_relevant = any(keyword in query_lower for keyword in health_keywords)

        return {
            "is_relevant": is_relevant,
            "is_emergency": is_emergency,
            "reason": "Health/wellness related query"
            if is_relevant
            else "Query not related to health/wellness",
        }

    async def analyze_mood(
        self, mood_data: Dict[str, Any], context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Enhanced mood analysis with Malaysian mood-food connection and cultural insights

        Args:
            mood_data: Mood tracking data (mood, intensity, triggers, notes)
            context: Optional context (recent activities, sleep, etc.)

        Returns:
            Dict with comprehensive Malaysian mood analysis and recommendations
        """
        try:
            # Build mood description
            mood = mood_data.get("mood", "unknown")
            intensity = mood_data.get("intensity", 5)
            triggers = mood_data.get("triggers", [])
            notes = mood_data.get("notes", "")

            # Build Malaysian context
            malaysian_context = self._build_malaysian_context(context)
            
            # Use Malaysian mood-food connection for advanced analysis
            mood_food_analysis = await malaysian_mood_food_connection.analyze_malaysian_mood_food_connection(
                current_mood=mood,
                food_preferences=context.get("food_preferences") if context else None,
                dietary_restrictions=context.get("dietary_restrictions") if context else None,
                user_context=malaysian_context
            )
            
            # Apply medical responsibility safeguards
            medical_safeguards = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
                nutrition_advice=f"Mood analysis for {mood}",
                user_context=malaysian_context,
                malaysian_context=malaysian_context
            )
            
            # Generate enhanced mood analysis with LangChain
            enhanced_prompt = f"""
            {self.SYSTEM_PROMPT}
            
            ENHANCED MALAYSIAN MOOD ANALYSIS REQUEST:
            CURRENT MOOD: {mood}
            INTENSITY: {intensity}/10
            TRIGGERS: {", ".join(triggers) if triggers else "None specified"}
            NOTES: {notes if notes else "None"}
            CONTEXT: {json.dumps(context, indent=2) if context else "None"}
            
            INTEGRATED ANALYSIS DATA:
            - Malaysian Mood-Food Connection: {json.dumps(mood_food_analysis.get('mood_analysis', {}), indent=2) if mood_food_analysis.get('success') else 'Mood-food analysis failed'}
            - Traditional Remedies: {json.dumps(mood_food_analysis.get('traditional_remedies', {}), indent=2) if mood_food_analysis.get('success') else 'Traditional remedies analysis failed'}
            - Cultural Practices: {json.dumps(mood_food_analysis.get('cultural_practices', {}), indent=2) if mood_food_analysis.get('success') else 'Cultural practices analysis failed'}
            - Medical Safeguards: {json.dumps(medical_safeguards.get('medical_safety_check', {}), indent=2) if medical_safeguards.get('success') else 'Safety check failed'}
            
            Please provide comprehensive Malaysian mood analysis including:
            1. Understanding of the mood pattern with Malaysian cultural context
            2. Malaysian mood-food connections and traditional remedies
            3. Cultural eating practices for emotional wellness
            4. Evidence-based coping strategies with Malaysian traditional wisdom
            5. Malaysian self-care recommendations and cultural practices
            6. When to seek professional help (Malaysian healthcare resources)
            7. Encouraging message with cultural sensitivity
            8. Medical responsibility considerations and safety information
            
            Format response with clear sections, incorporating Malaysian cultural context and traditional wisdom.
            """
            
            message = HumanMessage(content=enhanced_prompt)
            response = await self.langchain_model.ainvoke([message])
            
            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "mood_data": mood_data,
                "enhanced_analysis": response.content,
                "malaysian_mood_food_connection": mood_food_analysis,
                "medical_safeguards": medical_safeguards,
                "disclaimer": self.DISCLAIMER,
                "context": context,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"❌ Enhanced {self.AGENT_NAME} mood analysis error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to analyze mood with Malaysian mood-food services. Please try again.",
            }

    def answer_question(
        self, question: str, context: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Answer health/wellness related questions

        Args:
            question: User's question
            context: Optional additional context

        Returns:
            Dict with answer and metadata
        """
        try:
            # Check relevance
            relevance = self._check_query_relevance(question)

            # Handle emergency situations
            if relevance["is_emergency"]:
                return {
                    "success": True,
                    "agent": self.AGENT_NAME,
                    "is_emergency": True,
                    "message": """🚨 **EMERGENCY RESPONSE**

I'm concerned about what you've shared. Please reach out for immediate help:

**Emergency Services:** 999 (Malaysia)
**Mental Health Crisis:**
- Befrienders Malaysia: 03-7956 8145 / 03-7956 8144
- Talian Kasih: 15999
- MIASA Helpline: 03-2780 6803

**You are not alone.** These professionals are trained to help and available 24/7.

If you're in immediate danger, please call 999 or go to the nearest emergency room.

Your life matters, and there are people who care about you and want to help.""",
                    "emergency_contacts": {
                        "malaysia_emergency": "999",
                        "befrienders": "03-7956 8145",
                        "talian_kasih": "15999",
                        "miasa": "03-2780 6803",
                    },
                }

            if not relevance["is_relevant"]:
                return {
                    "success": False,
                    "agent": self.AGENT_NAME,
                    "message": f"""Thank you for your question. I'm the {self.AGENT_NAME}, specialized in health, wellness, and mood analysis.

Your question appears to be outside my area of expertise. I focus specifically on:
🧘 **Health & Wellness** - Mood tracking, stress management, mental wellbeing
😴 **Sleep & Energy** - Sleep patterns, fatigue, energy levels  
💭 **Emotional Support** - Anxiety, stress relief, emotional wellness

For questions about:
🍽️ **Food & Nutrition** - Please consult our Food Nutritionist
💪 **Fitness & Exercise** - Please consult our Fitness Guru
🌐 **General Information** - I recommend exploring **web data sources** for comprehensive information on topics outside health and wellness

I'm here to help with your health and wellness journey. Please feel free to ask me about mood, stress, sleep, emotional wellbeing, or any health-related concerns!""",
                    "redirect": True,
                    "suggested_agents": ["Food Nutritionist", "Fitness Guru"],
                    "suggested_action": "For general information outside health topics, please ask about web data."
                }

            # Build prompt with context
            context_str = f"\nAdditional Context: {context}" if context else ""

            prompt = f"""{self.SYSTEM_PROMPT}

USER QUESTION: {question}
{context_str}

Please provide a helpful, empathetic, and evidence-based answer about health and wellness.
Include practical advice, supportive guidance, and appropriate disclaimers.
Stay within your role as a Health Conscious Guru.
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

    def analyze_wellness_trends(
        self, metrics: Dict[str, List[float]], timeframe: str = "week"
    ) -> Dict[str, Any]:
        """
        Analyze wellness trends over time

        Args:
            metrics: Dict of metric names and their values over time
            timeframe: Time period (day, week, month)

        Returns:
            Dict with trend analysis
        """
        try:
            metrics_summary = "\n".join(
                [f"- {name}: {values}" for name, values in metrics.items()]
            )

            prompt = f"""{self.SYSTEM_PROMPT}

USER REQUEST: Analyze my wellness trends

TIMEFRAME: Past {timeframe}
METRICS:
{metrics_summary}

Please provide:
1. Overview of overall wellness trends
2. Positive patterns to maintain
3. Areas that need attention
4. Correlations between different metrics
5. Actionable recommendations
6. Encouraging feedback
7. Brief disclaimer

Be supportive and constructive in your analysis.
"""

            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "timeframe": timeframe,
                "metrics": metrics,
                "analysis": response.text,
                "disclaimer": self.DISCLAIMER,
            }

        except Exception as e:
            logger.error(f"❌ {self.AGENT_NAME} trend analysis error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to analyze trends. Please try again.",
            }

    def get_wellness_tips(
        self, focus_area: Optional[str] = None, user_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Get personalized wellness tips

        Args:
            focus_area: Specific area (sleep, stress, mood, etc.)
            user_context: User context and preferences

        Returns:
            Dict with wellness tips
        """
        try:
            focus_str = f"\nFocus Area: {focus_area}" if focus_area else ""
            context_str = ""
            if user_context:
                context_str = f"\nUser Context: {json.dumps(user_context, indent=2)}"

            prompt = f"""{self.SYSTEM_PROMPT}

USER REQUEST: Give me wellness tips
{focus_str}
{context_str}

Please provide:
1. 5-7 practical wellness tips
2. Why each tip is beneficial
3. How to implement them easily
4. Expected benefits
5. Tips specific to Malaysian lifestyle (if applicable)
6. Brief disclaimer

Make tips actionable and easy to follow.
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
            logger.error(f"❌ {self.AGENT_NAME} wellness tips error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to generate wellness tips. Please try again.",
            }

    def _build_malaysian_context(self, user_context: Optional[Dict]) -> Dict[str, Any]:
        """Build Malaysian context for health and wellness analysis"""
        context = {
            "malaysian_health_expertise": True,
            "mood_food_connection": True,
            "medical_responsibility": True,
            "cultural_wellness_practices": True,
            "traditional_remedies": True,
            "malaysian_emergency_resources": True
        }
        
        if user_context:
            context.update(user_context)
        
        return context

    async def get_malaysian_wellness_tips(
        self,
        focus_area: Optional[str] = None,
        user_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Get enhanced Malaysian wellness tips with cultural context

        Args:
            focus_area: Specific area (sleep, stress, mood, etc.)
            user_context: User context and preferences

        Returns:
            Dict with enhanced Malaysian wellness tips
        """
        try:
            # Build comprehensive Malaysian context
            malaysian_context = self._build_malaysian_context(user_context)
            malaysian_context.update({"focus_area": focus_area})
            
            # Apply medical responsibility safeguards
            medical_safeguards = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
                nutrition_advice=f"Wellness tips for {focus_area}" if focus_area else "general wellness",
                user_context=malaysian_context,
                malaysian_context=malaysian_context
            )
            
            # Generate enhanced wellness tips with LangChain
            enhanced_prompt = f"""
            {self.SYSTEM_PROMPT}
            
            ENHANCED MALAYSIAN WELLNESS TIPS REQUEST:
            FOCUS AREA: {focus_area if focus_area else "General wellness"}
            USER CONTEXT: {json.dumps(user_context, indent=2) if user_context else "None"}
            
            INTEGRATED ANALYSIS DATA:
            - Medical Safeguards: {json.dumps(medical_safeguards.get('medical_safety_check', {}), indent=2) if medical_safeguards.get('success') else 'Safety check failed'}
            
            Please provide comprehensive Malaysian wellness tips including:
            1. 5-7 culturally appropriate Malaysian wellness tips
            2. Traditional Malaysian practices and remedies for the focus area
            3. Evidence-based health information with Malaysian considerations
            4. Medical responsibility considerations and safety information
            5. Practical implementation for Malaysian households
            6. Cultural context and traditional wisdom
            7. Malaysian healthcare resources when appropriate
            
            Format response with clear sections, incorporating Malaysian cultural context and scientific evidence.
            """
            
            message = HumanMessage(content=enhanced_prompt)
            response = await self.langchain_model.ainvoke([message])
            
            return {
                "success": True,
                "agent": self.AGENT_NAME,
                "focus_area": focus_area,
                "enhanced_tips": response.content,
                "medical_safeguards": medical_safeguards,
                "disclaimer": self.DISCLAIMER,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"❌ Enhanced {self.AGENT_NAME} wellness tips error: {e}")
            return {
                "success": False,
                "agent": self.AGENT_NAME,
                "error": str(e),
                "message": "Failed to generate Malaysian wellness tips. Please try again.",
            }

    def get_agent_info(self) -> Dict[str, Any]:
        """Get enhanced information about this agent"""
        return {
            "name": self.AGENT_NAME,
            "role": self.AGENT_ROLE,
            "enhancement_version": "2.0 with Malaysian Mood-Food Services",
            "specialization": [
                "Advanced Malaysian mood tracking and analysis",
                "Malaysian mood-food connections and traditional remedies",
                "Medical responsibility safeguards for health advice",
                "Evidence-based wellness framework",
                "Cultural wellness practices and traditional wisdom",
                "Stress management with Malaysian traditional remedies",
                "Sleep quality analysis with Malaysian practices",
                "Emotional wellness with Malaysian cultural context",
                "Malaysian healthcare resources and emergency contacts",
            ],
            "malaysian_health_services": [
                "Malaysian mood-food connection database",
                "Traditional Malaysian remedies and cultural practices",
                "Medical responsibility safeguards",
                "Evidence-based wellness framework",
                "Cultural eating practices for emotional wellness",
                "Malaysian emergency healthcare resources",
            ],
            "can_help_with": [
                "Advanced Malaysian mood analysis with cultural context",
                "Traditional Malaysian remedies for emotional wellness",
                "Stress management with Malaysian cultural practices",
                "Sleep improvement with Malaysian traditional methods",
                "Emotional wellness with Malaysian cultural sensitivity",
                "Cultural eating practices for mood support",
                "Malaysian traditional self-care recommendations",
                "Work-life balance with Malaysian cultural considerations",
                "Medical responsibility in health advice",
            ],
            "cannot_help_with": [
                "Medical diagnoses or treatments",
                "Prescribing medications or supplements",
                "Nutrition and meal planning (redirect to Enhanced Food Nutritionist)",
                "Fitness routines (redirect to Fitness Guru)",
                "Clinical therapy or mental health treatment",
                "Emergency medical care (provide Malaysian emergency resources)",
            ],
            "langchain_integration": True,
            "malaysian_mood_food_integration": True,
            "medical_responsibility_integration": True,
            "emergency_contacts": {
                "Malaysia Emergency": "999",
                "Befrienders": "03-7956 8145",
                "Talian Kasih": "15999",
                "MIASA": "03-2780 6803",
            },
            "disclaimer": self.DISCLAIMER,
        }


# Singleton instance
_health_guru_agent = None


def get_health_guru_agent() -> HealthGuruAgent:
    """Get or create Health Guru Agent singleton"""
    global _health_guru_agent

    if _health_guru_agent is None:
        _health_guru_agent = HealthGuruAgent()

    return _health_guru_agent
