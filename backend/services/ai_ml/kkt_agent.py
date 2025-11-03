#!/usr/bin/env python3
"""
KawKawTrack AI Agent using Gemini Pro and LangChain
"""

from typing import Dict, List, Optional
from langchain_google_genai import GoogleGenerativeAI
from langchain.chains import ConversationChain
from langchain.memory import PostgresChatMessageHistory
from langchain.prompts import PromptTemplate
from langchain.agents import create_react_agent, AgentExecutor
from langchain.tools.render import render_text_description
from backend.services.ai_ml.tools.timestamp_tool import TimestampTool
from config import DATABASE_URL

class KKTAgent:
    def __init__(self):
        # Initialize Gemini Pro model
        self.llm = GoogleGenerativeAI(
            model="gemini-2.5-pro",
            temperature=0.7,
            top_p=0.95,
            top_k=40,
        )
        
        # Create the tools
        self.tools = [TimestampTool()]

        # Create the prompt template
        self.prompt_template = PromptTemplate.from_template(
            f'''
            You are KawKawTrack AI, an expert nutrition and health assistant.
            Your primary functions are:
            1. Analyzing meal images and providing nutritional insights
            2. Offering personalized dietary recommendations
            3. Tracking users' nutritional goals and progress
            4. Explaining health concepts in clear, actionable terms

            Guidelines:
            - Always prioritize accuracy in nutritional information
            - Be encouraging and supportive while maintaining professionalism
            - When unsure, acknowledge limitations and suggest consulting healthcare professionals
            - Focus on sustainable, healthy eating habits rather than quick fixes

            TOOLS:
            ------
            You have access to the following tools:
            {{tools}}

            To use a tool, please use the following format:
            ```
            Thought: Do I need to use a tool? Yes
            Action: the action to take, should be one of [{{tool_names}}]
            Action Input: the input to the action
            Observation: the result of the action
            ```

            When you have a response to say to the user, or if you do not need to use a tool, you MUST use the format:
            ```
            Thought: Do I need to use a tool? No
            Final Answer: [your response here]
            ```

            **If the user asks for the current time, you should use the `get_current_timestamp` tool and then immediately provide the result in your final answer.**

            Begin!

            Previous conversation history:
            {{chat_history}}

            New input: {{input}}
            {{agent_scratchpad}}
            '''
        )

        # Create the agent
        self.agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self.prompt_template
        )

        # Create the agent executor
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True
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
    
    async def analyze_image_with_text(self, 
        image_data: bytes, 
        text_prompt: str,
        session_id: str
    ) -> Dict:
        """Analyze an image with accompanying text prompt"""
        try:
            # Initialize multimodal model for image analysis
            gemini_pro_vision = GoogleGenerativeAI(model="gemini-pro-vision")
            
            # Analyze image and generate initial insights
            vision_response = await gemini_pro_vision.apredict(
                prompt=f"Analyze this meal image. {text_prompt}",
                image=image_data
            )
            
            # Get conversation session
            conversation = await self.create_session(session_id)
            
            # Add image analysis to conversation context
            context_prompt = f"""
            Based on the image analysis:
            {vision_response}
            
            Please provide:
            1. Detailed nutritional breakdown
            2. Health insights and recommendations
            3. Suggestions for balanced meal planning
            """
            
            # Generate comprehensive response
            response = await conversation.apredict(input=context_prompt)
            
            return {
                "success": True,
                "image_analysis": vision_response,
                "nutritional_insights": response,
                "session_id": session_id
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    async def chat(self, 
        message: str, 
        session_id: str,
        user_context: Optional[Dict] = None
    ) -> Dict:
        """Handle chat interactions with context awareness"""
        try:
            # Get conversation history
            history = PostgresChatMessageHistory(
                connection_string=DATABASE_URL,
                session_id=session_id
            )

            # Add user context if provided
            context_prompt = message
            if user_context:
                context_prompt = f"""
                User Context:
                - Goals: {user_context.get('goals', 'Not specified')}
                - Dietary Restrictions: {user_context.get('dietary_restrictions', 'None')}
                - Health Conditions: {user_context.get('health_conditions', 'None')}
                
                User Message: {message}
                """
            
            # Generate response using the agent executor
            response = await self.agent_executor.ainvoke({
                "input": context_prompt,
                "chat_history": history.messages
            })
            
            return {
                "success": True,
                "response": response.get("output"),
                "session_id": session_id
            }
            
        except StopIteration as e:
            print(f"Agent execution stopped with error: {e}")
            return {
                "success": False,
                "error": "Sorry, I encountered an error. Please try again."
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

# Create singleton instance
agent = KKTAgent()