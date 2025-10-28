#!/usr/bin/env python3
"""
Test script for API Ninjas Nutrition API connectivity and functionality
"""

import os
import sys
import asyncio
from dotenv import load_dotenv

# Add the backend directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables
load_dotenv()

from services.nutrition.nutriweb_service import NutriWebService

async def test_api_ninjas_nutrition():
    """Test the API Ninjas Nutrition API functionality"""
    
    print("🧪 Testing API Ninjas Nutrition API Integration")
    print("=" * 50)
    
    # Initialize the service
    service = NutriWebService()
    
    # Test 1: Check service configuration
    print("\n1. Service Configuration Check")
    print("-" * 30)
    status = service.get_api_status()
    print(f"Service: {status['service']}")
    print(f"Configured: {status['configured']}")
    print(f"API Key Present: {status['api_key_present']}")
    print(f"Base URL: {status['base_url']}")
    print(f"Status: {status['status']}")
    
    if not status['configured']:
        print("❌ API not configured. Please add your API Ninjas key to .env file.")
        print("💡 Get your free API key at: https://api.api-ninjas.com/")
        return
    
    # Test 2: Search for various foods
    print("\n2. Food Search Tests")
    print("-" * 30)
    
    test_foods = [
        "chicken breast",
        "rice",
        "apple",
        "nasi lemak",
        "rendang"
    ]
    
    for food in test_foods:
        print(f"\nSearching for: {food}")
        try:
            results = await service.search_foods(food, limit=3)
            if results:
                print(f"✅ Found {len(results)} results for '{food}'")
                for i, result in enumerate(results, 1):
                    nutrition = result.get('nutrition_preview', {})
                    print(f"  {i}. {result.get('name', 'Unknown')} - {nutrition.get('calories', 0)} cal")
            else:
                print(f"⚠️  No results found for '{food}'")
        except Exception as e:
            print(f"❌ Search failed for '{food}': {e}")
    
    # Test 3: Get detailed food information with quantities
    print("\n3. Food Details Test with Quantities")
    print("-" * 30)
    
    test_items = [
        ("chicken breast", "100g"),
        ("rice", "1 cup"),
        ("apple", "1 medium"),
        ("banana", "2 large")
    ]
    
    for food_name, quantity in test_items:
        print(f"\nGetting details for: {quantity} of {food_name}")
        try:
            details = await service.get_food_details(food_name, quantity)
            
            if details:
                print("✅ Food details retrieved successfully")
                print(f"  Name: {details.get('name')}")
                print(f"  Serving Size: {details.get('serving_size')}")
                
                nutrition = details.get('nutrition', {})
                print("  Nutrition:")
                print(f"    Calories: {nutrition.get('calories', 0)}")
                print(f"    Protein: {nutrition.get('protein', 0)}g")
                print(f"    Carbs: {nutrition.get('carbohydrates', 0)}g")
                print(f"    Fat: {nutrition.get('fat', 0)}g")
                print(f"    Fiber: {nutrition.get('fiber', 0)}g")
                print(f"    Sodium: {nutrition.get('sodium', 0)}mg")
            else:
                print("⚠️  No detailed information available")
                
        except Exception as e:
            print(f"❌ Food details test failed for '{food_name}': {e}")
    
    # Test 4: Test natural language queries
    print("\n4. Natural Language Query Test")
    print("-" * 30)
    
    natural_queries = [
        "1 cup of cooked white rice",
        "2 slices of whole wheat bread",
        "1 medium banana and 1 apple"
    ]
    
    for query in natural_queries:
        print(f"\nTesting query: '{query}'")
        try:
            results = await service.search_foods(query, limit=2)
            if results:
                print(f"✅ Found {len(results)} results")
                for result in results:
                    nutrition = result.get('nutrition_preview', {})
                    print(f"  - {result.get('name')}: {nutrition.get('calories', 0)} cal")
            else:
                print("⚠️  No results found")
        except Exception as e:
            print(f"❌ Query failed: {e}")
    
    # Clean up
    await service.close()
    
    print("\n" + "=" * 50)
    print("🏁 API Ninjas Nutrition API Test Complete")
    print("💡 To use this API, get your free key at: https://api.api-ninjas.com/")

if __name__ == "__main__":
    asyncio.run(test_api_ninjas_nutrition())