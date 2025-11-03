"""
KawKaw Track - Gemini AI Service (LangChain Integration)
Provides integration with Google Gemini AI for AI-powered features using LangChain framework
"""

import os
import json
import logging
from typing import Optional, Dict, Any, List
import asyncio
from datetime import datetime
from functools import wraps
import time

# LangChain imports
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# Configure logging
logger = logging.getLogger(__name__)


class GeminiService:
    """
    Service class for interacting with Google Gemini AI using LangChain framework
    Provides AI-powered features like chat, meal analysis, and health coaching
    """

    def __init__(
        self,
        model_name: str = "gemini-2.0-flash",
        api_key: Optional[str] = None,
        temperature: float = 0.7,
        top_p: float = 0.9,
        top_k: int = 40,
        max_output_tokens: int = 2048,
    ):
        """
        Initializes the GeminiService with LangChain integration.

        Args:
            model_name: The name of the Gemini model to use.
            api_key: Gemini API key (defaults to env var)
            temperature: The temperature for sampling.
            top_p: The top-p for sampling.
            top_k: The top-k for sampling.
            max_output_tokens: The maximum number of output tokens.
        """
        self.model_name = model_name
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.temperature = temperature
        self.top_p = top_p
        self.top_k = top_k
        self.max_tokens = max_output_tokens

        # Rate limiting
        self.rate_limit = int(os.getenv("AI_RATE_LIMIT", "100"))
        self.requests_made = 0
        self.rate_limit_reset = datetime.now()

        # Validate configuration
        if not self.api_key:
            logger.error("Gemini API key not configured")
            raise ValueError("GEMINI_API_KEY environment variable is required")

        # Initialize LangChain ChatGoogleGenerativeAI
        self.llm = ChatGoogleGenerativeAI(
            model=self.model_name,
            google_api_key=self.api_key,
            temperature=self.temperature,
            top_p=self.top_p,
            top_k=self.top_k,
            max_output_tokens=self.max_tokens,
            convert_system_message_to_human=True
        )

        # Initialize output parser
        self.output_parser = StrOutputParser()

        # Create basic chain
        self.chain = self.llm | self.output_parser

        logger.info(f"LangChain Gemini service initialized with model: {self.model_name}")

    async def generate_response(self, prompt: str, system_message: Optional[str] = None, **kwargs) -> Dict[str, Any]:
        """
        Generate a response using LangChain Gemini AI
        
        Args:
            prompt: The input prompt
            system_message: Optional system message for context
            **kwargs: Additional parameters
            
        Returns:
            Dictionary containing the response and metadata
        """
        try:
            # Check rate limiting
            if self.requests_made >= self.rate_limit:
                if (datetime.now() - self.rate_limit_reset).seconds < 3600:
                    raise Exception("Rate limit exceeded. Please try again later.")
                else:
                    self.requests_made = 0
                    self.rate_limit_reset = datetime.now()

            # Prepare messages
            messages = []
            if system_message:
                messages.append(SystemMessage(content=system_message))
            messages.append(HumanMessage(content=prompt))

            # Generate response using LangChain
            response = await self.llm.ainvoke(messages)
            self.requests_made += 1

            return {
                "success": True,
                "response": response.content,
                "model": self.model_name,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"LangChain Gemini API error: {e}")
            return {
                "success": False,
                "error": str(e),
                "model": self.model_name,
                "timestamp": datetime.now().isoformat()
            }

    def chat_completion(self, message: str, system_prompt: Optional[str] = None, history: Optional[List[Dict]] = None) -> Dict[str, Any]:
        """
        Chat completion with conversation history using LangChain
        
        Args:
            message: User message
            system_prompt: System prompt for context
            history: Conversation history
            
        Returns:
            Dictionary containing the response and metadata
        """
        try:
            # Check rate limiting
            if self.requests_made >= self.rate_limit:
                if (datetime.now() - self.rate_limit_reset).seconds < 3600:
                    raise Exception("Rate limit exceeded. Please try again later.")
                else:
                    self.requests_made = 0
                    self.rate_limit_reset = datetime.now()

            # Prepare messages
            messages = []
            
            if system_prompt:
                messages.append(SystemMessage(content=system_prompt))
            
            # Add conversation history
            if history:
                for msg in history:
                    if msg.get("role") == "user":
                        messages.append(HumanMessage(content=msg.get("content", "")))
                    elif msg.get("role") == "assistant":
                        messages.append(AIMessage(content=msg.get("content", "")))
            
            # Add current message
            messages.append(HumanMessage(content=message))

            # Generate response
            response = self.llm.invoke(messages)
            self.requests_made += 1

            return {
                "success": True,
                "response": response.content,
                "model": self.model_name,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"LangChain chat completion error: {e}")
            return {
                "success": False,
                "error": str(e),
                "model": self.model_name,
                "timestamp": datetime.now().isoformat()
            }

    def get_service_info(self) -> Dict[str, Any]:
        """Get service information"""
        return {
            "service": "gemini",
            "model": self.model_name,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            "rate_limit": self.rate_limit,
            "requests_made": self.requests_made
        }