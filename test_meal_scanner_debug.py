#!/usr/bin/env python3
"""
Test script to debug the meal scanner API issue
"""

import requests
import json
from PIL import Image
import io

def create_test_image():
    """Create a simple test image"""
    # Create a simple colored image
    img = Image.new('RGB', (300, 300), color='red')
    
    # Save to bytes
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)
    
    return img_bytes

def test_meal_scanner():
    """Test the meal scanner endpoint"""
    print("🧪 Testing Meal Scanner API...")
    print("=" * 50)
    
    try:
        # Create test image
        test_image = create_test_image()
        
        # Prepare the request
        files = {
            'image': ('test_meal.jpg', test_image, 'image/jpeg')
        }
        
        data = {
            'meal_type': 'lunch',
            'notes': 'Test meal analysis',
            'user_id': '123'
        }
        
        print("📤 Sending request to /api/food/scan-meal...")
        
        # Make the request
        response = requests.post(
            "http://localhost:8000/api/food/scan-meal",
            files=files,
            data=data,
            timeout=60
        )
        
        print(f"📊 Response Status: {response.status_code}")
        print(f"📋 Response Headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            try:
                result = response.json()
                print("✅ Request successful!")
                print(f"🔍 Success: {result.get('success', 'N/A')}")
                print(f"📝 Message: {result.get('message', 'N/A')}")
                
                # Check for analysis_notes (where the error would appear)
                if 'analysis_notes' in result:
                    print(f"📄 Analysis Notes: {result['analysis_notes']}")
                
                # Check enhanced_food_items
                if 'enhanced_food_items' in result:
                    foods = result['enhanced_food_items']
                    print(f"🍽️ Detected Foods: {len(foods)} items")
                    for i, food in enumerate(foods[:3], 1):  # Show first 3
                        print(f"  {i}. {food.get('name', 'Unknown')}")
                
                # Check for raw response or error indicators
                if 'AI response parsing failed' in str(result):
                    print("❌ Found parsing error in response!")
                    print("🔍 Full response structure:")
                    print(json.dumps(result, indent=2)[:1000] + "...")
                else:
                    print("✅ No parsing errors detected")
                
                return True
                
            except json.JSONDecodeError as e:
                print(f"❌ Failed to parse JSON response: {e}")
                print(f"📄 Raw response: {response.text[:500]}...")
                return False
                
        else:
            print(f"❌ Request failed with status {response.status_code}")
            try:
                error_data = response.json()
                print(f"📄 Error response: {json.dumps(error_data, indent=2)}")
            except:
                print(f"📄 Raw error: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    success = test_meal_scanner()
    if success:
        print("\n✅ Test completed successfully!")
    else:
        print("\n❌ Test failed!")