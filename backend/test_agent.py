#!/usr/bin/env python3
"""
Test script for KawKawTrack AI Agent
"""

import asyncio
import os
from dotenv import load_dotenv
from services.ai_ml.kkt_agent import agent

# Load environment variables
load_dotenv()

async def test_agent():
    """Test KawKawTrack AI Agent functionality"""
    try:
        print("🧪 Testing KawKawTrack AI Agent...")
        
        # Test chat functionality
        print("\n1. Testing chat interaction...")
        chat_result = await agent.chat(
            message="What are the key principles of healthy eating?",
            session_id="test-session-1"
        )
        
        if chat_result["success"]:
            print("✅ Chat test passed")
            print(f"Response: {chat_result['response']}\n")
        else:
            print(f"❌ Chat test failed: {chat_result['error']}")
        
        # Test image analysis (using a sample image)
        print("\n2. Testing image analysis...")
        sample_image_path = "tests/data/sample_meal.jpg"
        
        if os.path.exists(sample_image_path):
            with open(sample_image_path, "rb") as img_file:
                image_data = img_file.read()
                
                analysis_result = await agent.analyze_image_with_text(
                    image_data=image_data,
                    text_prompt="What's in this meal and is it nutritionally balanced?",
                    session_id="test-session-2"
                )
                
                if analysis_result["success"]:
                    print("✅ Image analysis test passed")
                    print(f"Analysis: {analysis_result['nutritional_insights']}\n")
                else:
                    print(f"❌ Image analysis test failed: {analysis_result['error']}")
        else:
            print(f"⚠️ Sample image not found at {sample_image_path}")
        
        print("\n✅ Agent testing completed!")
        
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")

if __name__ == "__main__":
    asyncio.run(test_agent())