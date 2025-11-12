#!/usr/bin/env python3
"""
Test script to verify LangChain integration with AI services
"""

import os
import sys
import asyncio
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAI
from langchain.chains import ConversationChain
from langchain.memory import PostgresChatMessageHistory
from config import DATABASE_URL

# Add the backend directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables
load_dotenv()

async def test_langchain_setup():
    """Test LangChain with Google Gemini Pro and PostgreSQL"""
    try:
        print("🧪 Testing LangChain integration...")
        
        # Initialize Gemini Pro
        llm = GoogleGenerativeAI(model="gemini-pro")
        print("✅ Initialized Gemini Pro model")
        
        # Create conversation chain with PostgreSQL memory
        conversation = ConversationChain(
            llm=llm,
            memory=PostgresChatMessageHistory(
                connection_string=DATABASE_URL,
                session_id="test-session"
            )
        )
        print("✅ Created conversation chain with PostgreSQL memory")
        
        # Test response generation
        test_input = "What are the benefits of tracking nutrition?"
        print(f"📤 Sending test input: {test_input}")
        
        response = await conversation.apredict(input=test_input)
        print(f"📥 Response: {response}")
        
        # Verify conversation history storage
        print("\n🧪 Checking conversation history in PostgreSQL...")
        history = conversation.memory.messages
        print(f"� Stored messages: {len(history)}")
        
        print("\n✅ LangChain integration test passed!")
        return True
        
    except Exception as e:
        print(f"❌ LangChain test failed: {e}")
        return False

if __name__ == "__main__":
    asyncio.run(test_langchain_setup())

def test_meal_recognition_service():
    """Test the refactored GeminiMealRecognitionService with LangChain"""
    try:
        from services.ai_ml.gemini_meal_recognition import GeminiMealRecognitionService
        
        print("\n🧪 Testing GeminiMealRecognitionService with LangChain...")
        
        # Initialize the service
        service = GeminiMealRecognitionService()
        
        # Test food suggestions (text-only)
        print("📤 Testing food suggestions...")
        suggestions = service.get_food_suggestions("chicken rice")
        print(f"📥 Food suggestions: {suggestions}")
        
        print("✅ GeminiMealRecognitionService LangChain integration test passed!")
        return True
        
    except Exception as e:
        print(f"❌ GeminiMealRecognitionService test failed: {e}")
        return False

def test_environment_setup():
    """Test that all required environment variables are set"""
    print("🧪 Testing environment setup...")
    
    required_vars = [
        'GEMINI_API_KEY',
        'GEMINI_MODEL'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {missing_vars}")
        return False
    
    print(f"✅ Environment variables configured:")
    print(f"   GEMINI_MODEL: {os.getenv('GEMINI_MODEL')}")
    print(f"   GEMINI_API_KEY: {'*' * 20}...{os.getenv('GEMINI_API_KEY', '')[-4:]}")
    return True

async def main():
    """Run all tests"""
    print("🚀 Starting LangChain Integration Tests\n")
    
    # Test environment setup
    env_ok = test_environment_setup()
    if not env_ok:
        print("\n❌ Environment setup failed. Please check your .env file.")
        return
    
    # Test services
    gemini_ok = await test_gemini_service()
    meal_ok = test_meal_recognition_service()
    
    print(f"\n📊 Test Results:")
    print(f"   Environment Setup: {'✅' if env_ok else '❌'}")
    print(f"   GeminiService: {'✅' if gemini_ok else '❌'}")
    print(f"   MealRecognitionService: {'✅' if meal_ok else '❌'}")
    
    if all([env_ok, gemini_ok, meal_ok]):
        print("\n🎉 All LangChain integration tests passed!")
    else:
        print("\n⚠️ Some tests failed. Please check the error messages above.")

if __name__ == "__main__":
    asyncio.run(main())