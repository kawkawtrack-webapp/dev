#!/usr/bin/env python3
"""
Simple script to list available Gemini models
"""

import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv("backend/.env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def list_available_models():
    """List available Gemini models"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={GEMINI_API_KEY}"
    
    try:
        response = requests.get(url, timeout=30)
        if response.status_code == 200:
            result = response.json()
            print("📋 Available Gemini models:")
            print("=" * 50)
            for model in result.get('models', []):
                name = model.get('name', 'Unknown')
                display_name = model.get('displayName', 'Unknown')
                supported_methods = model.get('supportedGenerationMethods', [])
                print(f"  - {name}")
                print(f"    Display Name: {display_name}")
                print(f"    Supported Methods: {', '.join(supported_methods)}")
                print()
            return result.get('models', [])
        else:
            print(f"❌ Failed to list models: {response.status_code}")
            print(f"Response: {response.text}")
            return []
    except Exception as e:
        print(f"❌ Error listing models: {e}")
        return []

if __name__ == "__main__":
    print("🔍 Listing Available Gemini Models")
    print("=" * 50)
    models = list_available_models()
    
    if models:
        print(f"\n✅ Found {len(models)} models")
        
        # Find models that support generateContent
        content_models = []
        for model in models:
            if 'generateContent' in model.get('supportedGenerationMethods', []):
                content_models.append(model.get('name', '').replace('models/', ''))
        
        if content_models:
            print(f"\n🎯 Models supporting generateContent:")
            for model in content_models:
                print(f"  - {model}")
            
            print(f"\n💡 Recommended model to use: {content_models[0]}")
        else:
            print("\n❌ No models found that support generateContent")
    else:
        print("\n❌ No models found")