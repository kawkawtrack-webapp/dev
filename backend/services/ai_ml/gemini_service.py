"""
KawKaw Track - Gemini AI Service
Provides integration with Google Gemini AI for AI-powered features
"""

import os
import json
import logging
from typing import Optional, Dict, Any, List
import asyncio
from datetime import datetime
import google.generativeai as genai
from functools import wraps
import time

# Configure logging
logger = logging.getLogger(__name__)


class GeminiService:
    """
    Service class for interacting with Google Gemini AI
    Provides AI-powered features like chat, meal analysis, and health coaching
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        max_tokens: int = 2000,
        temperature: float = 0.7,
        timeout: int = 30,
    ):
        """
        Initialize Gemini service

        Args:
            api_key: Gemini API key (defaults to env var)
            model: Model to use (defaults to env var)
            max_tokens: Maximum tokens for completion
            temperature: Sampling temperature (0-1)
            timeout: Request timeout in seconds
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA")
        self.model_name = model or os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        self.max_tokens = max_tokens
        self.temperature = temperature
        self.timeout = timeout

        # Rate limiting
        self.rate_limit = int(os.getenv("AI_RATE_LIMIT", "100"))
        self.requests_made = 0
        self.rate_limit_reset = datetime.now()

        # Validate configuration
        if not self.api_key:
            logger.error("Gemini API key not configured")
            raise ValueError("GEMINI_API_KEY environment variable is required")

        # Configure Gemini
        genai.configure(api_key=self.api_key)

        # Initialize model
        self.model = genai.GenerativeModel(
            model_name=self.model_name,
            generation_config={
                "temperature": self.temperature,
                "top_p": 0.8,
                "top_k": 40,
                "max_output_tokens": self.max_tokens,
            },
            safety_settings=[
                {
                    "category": "HARM_CATEGORY_HARASSMENT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
                {
                    "category": "HARM_CATEGORY_HATE_SPEECH",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
                {
                    "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
                {
                    "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                }
            ]
        )

        logger.info(f"Gemini service initialized with model: {self.model_name}")

    async def generate_response(self, prompt: str, **kwargs) -> Dict[str, Any]:
        """
        Generate a response using Gemini AI
        
        Args:
            prompt: The input prompt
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

            # Generate response
            response = self.model.generate_content(prompt)
            self.requests_made += 1

            return {
                "success": True,
                "response": response.text,
                "model": self.model_name,
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"Gemini API error: {e}")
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
