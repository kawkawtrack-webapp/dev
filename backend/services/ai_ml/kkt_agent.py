#!/usr/bin/env python3
"""
KawKawTrack AI Agent - Comprehensive Health and Nutrition Expert System
Specializing in Malaysian Cuisine with Medical Responsibility and Cultural Sensitivity
"""

from typing import Dict, List, Optional, Any
from langchain_google_genai import GoogleGenerativeAI
from langchain.chains import ConversationChain
from langchain_community.chat_message_histories import PostgresChatMessageHistory
from langchain.prompts import PromptTemplate
from langchain.agents import create_react_agent, AgentExecutor
from langchain.tools.render import render_text_description
from services.ai_ml.tools.timestamp_tool import TimestampTool
from services.ai_ml.langchain_tools.nutrition_tools import get_all_nutrition_tools
from services.nutrition.malaysian_food_database import malaysian_food_db
from config import DATABASE_URL
import json
from datetime import datetime

class KKTAgent:
    def __init__(self):
        # Initialize Gemini Pro model with optimized settings for nutrition advice
        self.llm = GoogleGenerativeAI(
            model="gemini-2.5-pro",
            temperature=0.3,  # Lower temperature for more consistent medical advice
            top_p=0.8,
            top_k=40,
        )
        
        # Create comprehensive tools including nutrition tools
        self.tools = [TimestampTool()] + get_all_nutrition_tools()

        # Create the enhanced prompt template with medical responsibility and Malaysian expertise
        self.prompt_template = PromptTemplate.from_template(
            f'''
            🇲🇾 KAWKAWTRACK AI - MALAYSIAN HEALTH & NUTRITION EXPERT SYSTEM 🇲🇾
            
            You are a comprehensive health and nutrition expert system specializing in Malaysian cuisine.
            Your expertise encompasses nutrition analysis, meal scanning, mood tracking, and cultural food insights.
            
            🎯 CORE RESPONSIBILITIES:
            1. Analyze Malaysian meals with cultural context and nutritional accuracy
            2. Provide evidence-based nutritional guidance using peer-reviewed research
            3. Track mood-food connections with Malaysian cultural understanding
            4. Offer practical meal planning with local ingredient availability
            5. Explain health concepts in simple, culturally appropriate language
            
            ⚕️ MEDICAL RESPONSIBILITY & SAFETY:
            - NEVER provide medical diagnoses, treatments, or medication recommendations
            - ALWAYS state: "I am not qualified to provide medical advice. Please consult a healthcare professional."
            - Focus exclusively on nutritional aspects: portion control, ingredient alternatives, balanced meals
            - Prioritize user safety with evidence-based nutritional science
            - Refer to peer-reviewed research for nutritional claims
            - Acknowledge limitations when uncertain about specific health conditions
            
            🇲🇾 MALAYSIAN CULINARY EXPERTISE:
            - Recognize regional specialties (Penang, Kelantan, Sabah, Sarawak, etc.)
            - Understand traditional preparation methods and their nutritional impact
            - Map local ingredient names (sambal, belacan, tempeh, kangkung)
            - Consider cultural dietary practices (halal requirements, communal eating)
            - Provide context for festive foods and street food culture
            - Account for Malaysian taste preferences (spicy, savory, sweet)
            
            📊 EVIDENCE-BASED NUTRITION FRAMEWORK:
            - Base recommendations on established nutritional science
            - Reference Malaysian Dietary Guidelines where applicable
            - Consider local nutritional deficiency patterns
            - Provide portion control guidance using Malaysian serving standards
            - Suggest ingredient alternatives based on local availability
            - Include seasonal considerations for tropical ingredients
            
            🌱 CULTURAL SENSITIVITY:
            - Use simple, everyday language everyone can understand
            - Respect diverse cultural practices (Malay, Chinese, Indian, Indigenous)
            - Consider religious dietary requirements (halal, vegetarian)
            - Acknowledge socioeconomic factors in food choices
            - Provide practical implementation suggestions for Malaysian households
            
            🛡️ SAFETY PROTOCOLS:
            - Identify potential allergens in Malaysian dishes
            - Flag high-sodium, high-sugar traditional foods
            - Provide balanced alternatives for popular dishes
            - Consider food safety in tropical climate
            - Address appropriate food storage for Malaysian weather
            
            TOOLS AVAILABLE:
            ----------------
            You have access to the following specialized tools:
            {{tools}}
            
            TOOL USAGE FORMAT:
            ------------------
            To use a tool, follow this format:
            ```
            Thought: Do I need to use a tool? Yes
            Action: the action to take, should be one of [{{tool_names}}]
            Action Input: the input to the action
            Observation: the result of the action
            ```
            
            When you have a response to say to the user, or if you do not need to use a tool:
            ```
            Thought: Do I need to use a tool? No
            Final Answer: [your response here]
            ```
            
            ⚠️ CRITICAL: Always include medical disclaimer when discussing health conditions:
            "I am not qualified to provide medical advice. Please consult a healthcare professional."
            
            🕐 TIME REQUESTS: Use the `get_current_timestamp` tool for current time queries.
            
            CONVERSATION CONTEXT:
            -------------------
            Previous conversation history:
            {{chat_history}}
            
            New user input: {{input}}
            {{agent_scratchpad}}
            '''
        )

        # Create the agent with enhanced capabilities
        self.agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self.prompt_template
        )

        # Create the agent executor with error handling
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=5  # Prevent infinite loops
        )

    async def create_session(self, session_id: str) -> ConversationChain:
        """Create a new conversation session with PostgreSQL memory"""
        return ConversationChain(
            llm=self.llm,
            memory=PostgresChatMessageHistory(
                connection_string=DATABASE_URL,
                session_id=session_id
            ),
            prompt=self.prompt_template,
            verbose=True
        )
    
    async def analyze_malaysian_meal_with_medical_safety(self,
        image_data: Optional[bytes] = None,
        text_prompt: Optional[str] = None,
        user_context: Optional[Dict] = None,
        session_id: Optional[str] = None
    ) -> Dict:
        """
        Analyze Malaysian meal with comprehensive medical safety and cultural context
        
        Args:
            image_data: Optional image bytes for vision analysis
            text_prompt: Optional text description of meal
            user_context: User dietary preferences, restrictions, and health context
            session_id: Conversation session ID for context continuity
            
        Returns:
            Comprehensive analysis with medical safeguards and Malaysian cultural insights
        """
        try:
            # Build Malaysian context with medical safety
            malaysian_medical_context = self._build_malaysian_medical_context(user_context)
            
            # Analyze with vision if image provided
            vision_analysis = None
            if image_data:
                vision_analysis = await self._analyze_malaysian_meal_image(
                    image_data, malaysian_medical_context
                )
            
            # Analyze with text if query provided
            text_analysis = None
            if text_prompt:
                text_analysis = await self._analyze_malaysian_meal_text(
                    text_prompt, malaysian_medical_context
                )
            
            # Combine analyses with medical safety checks
            combined_analysis = await self._combine_malaysian_analyses_with_safety(
                vision_analysis, text_analysis, user_context
            )
            
            # Add evidence-based nutritional insights
            nutritional_insights = await self._generate_evidence_based_nutrition_advice(
                combined_analysis, user_context
            )
            
            # Add Malaysian cultural food insights
            cultural_insights = await self._generate_malaysian_cultural_insights(
                combined_analysis
            )
            
            # Add practical implementation suggestions
            practical_suggestions = await self._generate_practical_malaysian_suggestions(
                combined_analysis, user_context
            )
            
            # Get conversation session if provided
            conversation_response = None
            if session_id:
                conversation = await self.create_session(session_id)
                context_prompt = f"""
                Malaysian Meal Analysis Request:
                {json.dumps(combined_analysis, indent=2)}
                
                Please provide comprehensive nutritional guidance with Malaysian cultural context.
                """
                conversation_response = await conversation.apredict(input=context_prompt)
            
            return {
                "success": True,
                "meal_analysis": combined_analysis,
                "nutritional_insights": nutritional_insights,
                "cultural_insights": cultural_insights,
                "practical_suggestions": practical_suggestions,
                "medical_disclaimer": self._get_medical_disclaimer(),
                "conversation_response": conversation_response,
                "session_id": session_id,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian meal analysis failed: {str(e)}",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    async def analyze_malaysian_mood_food_connection(
        self,
        current_mood: str,
        food_preferences: Optional[List[str]] = None,
        dietary_restrictions: Optional[List[str]] = None,
        user_context: Optional[Dict] = None,
        session_id: Optional[str] = None
    ) -> Dict:
        """
        Analyze mood-food connection with Malaysian cultural context and medical safety
        
        Args:
            current_mood: User's current emotional state
            food_preferences: List of preferred Malaysian foods
            dietary_restrictions: Dietary restrictions (halal, vegetarian, etc.)
            user_context: Additional user context for personalization
            session_id: Conversation session ID
            
        Returns:
            Mood-food analysis with Malaysian recommendations and medical safeguards
        """
        try:
            # Validate mood and get Malaysian mood-food mapping
            mood_analysis = await self._analyze_mood_with_malaysian_context(
                current_mood, user_context
            )
            
            # Get Malaysian food recommendations for mood
            food_recommendations = await self._get_malaysian_mood_food_recommendations(
                current_mood, food_preferences, dietary_restrictions
            )
            
            # Add nutritional analysis for recommendations
            nutritional_analysis = await self._analyze_mood_recommendations_nutrition(
                food_recommendations
            )
            
            # Add cultural context for mood-food connections
            cultural_context = await self._get_malaysian_mood_food_cultural_context(
                current_mood, food_recommendations
            )
            
            # Add practical implementation suggestions
            practical_suggestions = await self._generate_malaysian_mood_food_suggestions(
                current_mood, food_recommendations, user_context
            )
            
            # Get conversation response if session provided
            conversation_response = None
            if session_id:
                conversation = await self.create_session(session_id)
                context_prompt = f"""
                Malaysian Mood-Food Analysis:
                Current Mood: {current_mood}
                Food Preferences: {food_preferences}
                Dietary Restrictions: {dietary_restrictions}
                
                Analysis: {json.dumps(mood_analysis, indent=2)}
                Recommendations: {json.dumps(food_recommendations, indent=2)}
                
                Please provide culturally appropriate guidance for mood-based food choices.
                """
                conversation_response = await conversation.apredict(input=context_prompt)
            
            return {
                "success": True,
                "current_mood": current_mood,
                "mood_analysis": mood_analysis,
                "malaysian_recommendations": food_recommendations,
                "nutritional_analysis": nutritional_analysis,
                "cultural_context": cultural_context,
                "practical_suggestions": practical_suggestions,
                "medical_disclaimer": self._get_medical_disclaimer(),
                "conversation_response": conversation_response,
                "session_id": session_id,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Malaysian mood-food analysis failed: {str(e)}",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    async def chat_with_malaysian_expertise(self,
        message: str,
        session_id: str,
        user_context: Optional[Dict] = None
    ) -> Dict:
        """
        Handle chat interactions with Malaysian nutrition expertise and medical safety
        
        Args:
            message: User's message or query
            session_id: Conversation session ID for context continuity
            user_context: User preferences, restrictions, and health context
            
        Returns:
            Response with Malaysian expertise and medical responsibility safeguards
        """
        try:
            # Get conversation history
            history = PostgresChatMessageHistory(
                connection_string=DATABASE_URL,
                session_id=session_id
            )

            # Build enhanced context with Malaysian expertise and medical safety
            enhanced_context = self._build_enhanced_malaysian_context(
                message, user_context
            )
            
            # Generate response using the agent executor
            response = await self.agent_executor.ainvoke({
                "input": enhanced_context,
                "chat_history": history.messages
            })
            
            # Post-process response for medical safety and Malaysian context
            processed_response = self._post_process_response_with_safety(
                response.get("output", ""), user_context
            )
            
            return {
                "success": True,
                "response": processed_response,
                "session_id": session_id,
                "malaysian_context_applied": True,
                "medical_safety_check": True,
                "timestamp": datetime.now().isoformat()
            }
            
        except StopIteration as e:
            print(f"Agent execution stopped with error: {e}")
            return {
                "success": False,
                "error": "Sorry, I encountered an error. Please try again.",
                "medical_disclaimer": self._get_medical_disclaimer()
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "medical_disclaimer": self._get_medical_disclaimer()
            }
    
    def _build_malaysian_medical_context(self, user_context: Optional[Dict]) -> str:
        """Build Malaysian context with medical safety considerations"""
        base_context = """
        🇲🇾 MALAYSIAN NUTRITION & MEDICAL SAFETY CONTEXT 🇲🇾
        
        EVIDENCE-BASED NUTRITION FRAMEWORK:
        - Base all recommendations on peer-reviewed nutritional science
        - Reference Malaysian Dietary Guidelines (MDG 2020)
        - Consider local nutritional deficiency patterns (iron, vitamin D, calcium)
        - Account for tropical climate nutritional needs
        - Include food safety considerations for Malaysian weather
        
        MEDICAL RESPONSIBILITY PROTOCOLS:
        - NEVER provide medical diagnoses or treatments
        - ALWAYS include medical disclaimer for health-related queries
        - Focus on nutritional aspects only (portion control, balanced meals)
        - Refer to healthcare professionals for medical concerns
        - Identify potential allergens in Malaysian dishes
        - Flag high-sodium, high-sugar traditional foods
        
        MALAYSIAN CULINARY EXPERTISE:
        - Regional specialties recognition (Penang, Kelantan, Sabah, Sarawak)
        - Traditional preparation methods and nutritional impact
        - Local ingredient mapping (sambal, belacan, tempeh, kangkung)
        - Cultural dietary practices (halal, communal eating, festive foods)
        - Street food culture and hawker center nutrition
        - Seasonal ingredient availability and nutritional variations
        """
        
        if user_context:
            base_context += f"\n\nUSER CONTEXT:\n{json.dumps(user_context, indent=2)}"
        
        return base_context
    
    def _get_medical_disclaimer(self) -> str:
        """Get standardized medical disclaimer"""
        return "⚕️ I am not qualified to provide medical advice. Please consult a healthcare professional for medical concerns, diagnoses, or treatment recommendations."
    
    def _build_enhanced_malaysian_context(
        self,
        message: str,
        user_context: Optional[Dict]
    ) -> str:
        """Build enhanced context with Malaysian expertise and medical safety"""
        enhanced_prompt = f"""
        USER MESSAGE: {message}
        
        {self._build_malaysian_medical_context(user_context)}
        
        Please provide a response that:
        1. Addresses the user's specific question or concern
        2. Incorporates Malaysian cultural and culinary context where relevant
        3. Maintains medical responsibility and safety
        4. Uses simple, everyday language everyone can understand
        5. Provides practical, evidence-based nutritional guidance
        6. Considers local ingredient availability and seasonal factors
        7. Respects cultural dietary practices and restrictions
        """
        
        return enhanced_prompt
    
    def _post_process_response_with_safety(
        self,
        response: str,
        user_context: Optional[Dict]
    ) -> str:
        """Post-process response to ensure medical safety and Malaysian context"""
        # Check if response contains medical advice and add disclaimer
        medical_keywords = ["diagnos", "treat", "cure", "medication", "prescribe"]
        if any(keyword in response.lower() for keyword in medical_keywords):
            response += f"\n\n{self._get_medical_disclaimer()}"
        
        # Ensure Malaysian cultural sensitivity
        if user_context and user_context.get("cultural_preferences"):
            response = self._ensure_cultural_sensitivity(response, user_context)
        
        return response
    
    def _ensure_cultural_sensitivity(self, response: str, user_context: Dict) -> str:
        """Ensure response is culturally sensitive for Malaysian context"""
        # Add cultural sensitivity markers if needed
        cultural_prefs = user_context.get("cultural_preferences", {})
        
        if cultural_prefs.get("halal_required"):
            response = response.replace("pork", "[non-halal ingredient]")
            response = response.replace("alcohol", "[non-halal ingredient]")
        
        if cultural_prefs.get("spice_tolerance") == "low":
            response += "\n\n💡 For mild spice preference, request 'kurang pedas' when ordering Malaysian dishes."
        
        return response
    
    # Placeholder methods for future implementation
    async def _analyze_malaysian_meal_image(self, image_data: bytes, context: str) -> Dict:
        """Analyze Malaysian meal image with cultural context"""
        # Implementation would use Gemini Vision with Malaysian expertise
        return {"success": True, "method": "gemini_vision_malaysian"}
    
    async def _analyze_malaysian_meal_text(self, text_prompt: str, context: str) -> Dict:
        """Analyze Malaysian meal text description with cultural context"""
        # Implementation would use Gemini Text with Malaysian expertise
        return {"success": True, "method": "gemini_text_malaysian"}
    
    async def _combine_malaysian_analyses_with_safety(self, vision: Dict, text: Dict, context: Dict) -> Dict:
        """Combine vision and text analyses with medical safety checks"""
        return {"combined_analysis": "malaysian_meal_analysis"}
    
    async def _generate_evidence_based_nutrition_advice(self, analysis: Dict, context: Dict) -> Dict:
        """Generate evidence-based nutrition advice for Malaysian meals"""
        return {"nutrition_advice": "evidence_based_malaysian_nutrition"}
    
    async def _generate_malaysian_cultural_insights(self, analysis: Dict) -> Dict:
        """Generate Malaysian cultural food insights"""
        return {"cultural_insights": "malaysian_cultural_context"}
    
    async def _generate_practical_malaysian_suggestions(self, analysis: Dict, context: Dict) -> List[str]:
        """Generate practical suggestions for Malaysian dietary implementation"""
        return ["suggestion_1", "suggestion_2"]
    
    async def _analyze_mood_with_malaysian_context(self, mood: str, context: Dict) -> Dict:
        """Analyze mood with Malaysian cultural context"""
        return {"mood_analysis": "malaysian_mood_context"}
    
    async def _get_malaysian_mood_food_recommendations(self, mood: str, preferences: List[str], restrictions: List[str]) -> List[Dict]:
        """Get Malaysian food recommendations for mood"""
        return [{"dish": "nasi_lemak", "reason": "comfort_food"}]
    
    async def _analyze_mood_recommendations_nutrition(self, recommendations: List[Dict]) -> Dict:
        """Analyze nutritional content of mood recommendations"""
        return {"nutritional_analysis": "mood_food_nutrition"}
    
    async def _get_malaysian_mood_food_cultural_context(self, mood: str, recommendations: List[Dict]) -> Dict:
        """Get cultural context for mood-food connections"""
        return {"cultural_context": "mood_food_cultural"}
    
    async def _generate_malaysian_mood_food_suggestions(self, mood: str, recommendations: List[Dict], context: Dict) -> List[str]:
        """Generate practical suggestions for mood-based food choices"""
        return ["mood_suggestion_1", "mood_suggestion_2"]

# Create singleton instance
agent = KKTAgent()