#!/usr/bin/env python3
"""
Test script to verify Gemini API connectivity (Windows compatible)
"""

import os
import sys
import requests
import json
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from backend/.env
backend_env_path = Path(__file__).parent / "backend" / ".env"
if backend_env_path.exists():
    load_dotenv(backend_env_path)
    print(f"[OK] Loaded environment from {backend_env_path}")

# Get Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    print(f"[OK] Loaded Gemini API key: {GEMINI_API_KEY[:10]}...")
else:
    print("[ERROR] No Gemini API key found in environment")
    sys.exit(1)

def list_available_models():
    """List available Gemini models"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={GEMINI_API_KEY}"
    
    try:
        response = requests.get(url, timeout=30)
        if response.status_code == 200:
            result = response.json()
            print("[INFO] Available models:")
            for model in result.get('models', []):
                name = model.get('name', 'Unknown')
                display_name = model.get('displayName', 'Unknown')
                print(f"  - {name} ({display_name})")
            return result.get('models', [])
        else:
            print(f"[ERROR] Failed to list models: {response.status_code}")
            print(f"Response: {response.text}")
            return []
    except Exception as e:
        print(f"[ERROR] Error listing models: {e}")
        return []

def test_gemini_api():
    """Test basic Gemini API connectivity"""
    
    # First, list available models
    models = list_available_models()
    
    # Try to find a suitable model
    model_name = None
    for model in models:
        name = model.get('name', '')
        if 'gemini' in name.lower() and 'generateContent' in model.get('supportedGenerationMethods', []):
            model_name = name.replace('models/', '')
            break
    
    if not model_name:
        # Fallback to common model names
        model_name = "gemini-pro"
    
    print(f"[INFO] Using model: {model_name}")
    
    # Simple text generation endpoint
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={GEMINI_API_KEY}"
    
    payload = {
        "contents": [{
            "parts": [{
                "text": "Hello, can you respond with 'API is working'?"
            }]
        }]
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    print("[TEST] Testing Gemini API connectivity...")
    print(f"URL: {url[:80]}...")
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        
        print(f"Response status code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("[SUCCESS] Gemini API is accessible")
            
            if 'candidates' in result and result['candidates']:
                text = result['candidates'][0]['content']['parts'][0]['text']
                print(f"Response: {text}")
            else:
                print("Response structure:", json.dumps(result, indent=2))
                
        elif response.status_code == 403:
            print("[ERROR] API key is invalid or access denied")
            print(f"Response: {response.text}")
        elif response.status_code == 429:
            print("[ERROR] Rate limit exceeded")
            print(f"Response: {response.text}")
        else:
            print(f"[ERROR] Status code {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError as e:
        print(f"[ERROR] CONNECTION ERROR: {e}")
        print("This might indicate a network connectivity issue")
    except requests.exceptions.Timeout as e:
        print(f"[ERROR] TIMEOUT ERROR: {e}")
    except Exception as e:
        print(f"[ERROR] UNEXPECTED ERROR: {e}")

if __name__ == "__main__":
    print("Gemini API Connectivity Test")
    print("=" * 50)
    test_gemini_api()