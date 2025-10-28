#!/usr/bin/env python3
"""
Simple test to verify API Ninjas Nutrition API format
This script demonstrates the correct API usage and what to expect with a valid API key.
"""

import asyncio
import aiohttp
import os

async def test_api_format():
    """Test the API format with a placeholder key to verify request structure"""
    
    print("🧪 API Ninjas Nutrition API Format Test")
    print("=" * 50)
    
    # Using placeholder key to test request format
    api_key = "your_api_ninjas_key_here"
    base_url = "https://api.api-ninjas.com/v1"
    
    headers = {
        'X-Api-Key': api_key,
        'Content-Type': 'application/json'
    }
    
    test_queries = [
        "chicken breast",
        "1 cup rice",
        "apple"
    ]
    
    async with aiohttp.ClientSession() as session:
        for query in test_queries:
            print(f"\n🔍 Testing query: '{query}'")
            
            params = {'query': query}
            url = f"{base_url}/nutrition"
            
            try:
                async with session.get(url, headers=headers, params=params) as response:
                    print(f"   Status Code: {response.status}")
                    
                    if response.status == 401:
                        print("   ✅ Request format is correct (401 = Invalid API Key)")
                        print("   💡 Get your free API key at: https://api.api-ninjas.com/")
                    elif response.status == 400:
                        print("   ❌ Bad Request - Check request format")
                        response_text = await response.text()
                        print(f"   Response: {response_text}")
                    elif response.status == 200:
                        print("   ✅ Success! API key is valid")
                        data = await response.json()
                        print(f"   Response: {data}")
                    else:
                        print(f"   ⚠️  Unexpected status: {response.status}")
                        
            except Exception as e:
                print(f"   ❌ Error: {str(e)}")
    
    print("\n" + "=" * 50)
    print("📋 Summary:")
    print("• Request URL: https://api.api-ninjas.com/v1/nutrition")
    print("• Method: GET")
    print("• Headers: X-Api-Key (required)")
    print("• Parameters: query (food text)")
    print("• Expected Response: JSON array of nutrition objects")
    print("\n💡 To use this API:")
    print("1. Sign up at https://api.api-ninjas.com/")
    print("2. Get your free API key (50,000 requests/month)")
    print("3. Replace 'your_api_ninjas_key_here' in .env file")
    print("4. Restart the backend service")

if __name__ == "__main__":
    asyncio.run(test_api_format())