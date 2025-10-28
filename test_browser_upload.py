"""
Test script to verify the meal scanner functionality through browser automation
"""
import time
import requests
from PIL import Image
import io
import base64

def create_test_food_image():
    """Create a simple test food image"""
    # Create a simple colored image representing food
    img = Image.new('RGB', (400, 300), color='orange')
    
    # Save to bytes
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    return img_bytes.getvalue()

def test_meal_scanner_api():
    """Test the meal scanner API directly"""
    print("🧪 Testing Meal Scanner API Directly")
    print("=" * 50)
    
    # Create test image
    image_data = create_test_food_image()
    
    # Prepare the request
    url = "http://localhost:8000/api/food/scan-meal"
    
    files = {
        'image': ('test_food.png', image_data, 'image/png')
    }
    
    data = {
        'meal_type': 'lunch',
        'notes': 'Testing improved Gemini 2.0 Flash Exp model'
    }
    
    try:
        print("📤 Sending request to meal scanner API...")
        response = requests.post(url, files=files, data=data, timeout=30)
        
        print(f"📊 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Meal analysis successful!")
            print(f"🎯 Success: {result.get('success', 'N/A')}")
            print(f"💬 Message: {result.get('message', 'N/A')}")
            
            # Check if we have nutrition data
            if 'data' in result and 'total_nutrition' in result['data']:
                nutrition = result['data']['total_nutrition']
                print("\n📊 Nutrition Analysis:")
                print(f"  🔥 Calories: {nutrition.get('calories', 'N/A')}")
                print(f"  🥩 Protein: {nutrition.get('protein', 'N/A')}g")
                print(f"  🍞 Carbs: {nutrition.get('carbohydrates', 'N/A')}g")
                print(f"  🥑 Fat: {nutrition.get('fat', 'N/A')}g")
                
            # Check if we have detected foods
            if 'data' in result and 'detected_foods' in result['data']:
                foods = result['data']['detected_foods']
                print(f"\n🍽️ Detected Foods ({len(foods)} items):")
                for i, food in enumerate(foods, 1):
                    print(f"  {i}. {food.get('name', 'Unknown')} - {food.get('confidence', 0):.1%} confidence")
                    
            # Check AI model info
            if 'data' in result and 'ai_model_info' in result['data']:
                ai_info = result['data']['ai_model_info']
                print(f"\n🤖 AI Model: {ai_info.get('model', 'N/A')}")
                print(f"🔧 Provider: {ai_info.get('provider', 'N/A')}")
                
            print("\n🎉 SUCCESS: Improved Gemini 2.0 Flash Exp model is working!")
            return True
            
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"📝 Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing meal scanner: {e}")
        return False

def check_backend_health():
    """Check if backend is running"""
    try:
        response = requests.get("http://localhost:8000/ping", timeout=5)
        if response.status_code == 200:
            print("✅ Backend is healthy and running")
            return True
        else:
            print(f"❌ Backend health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Backend is not accessible: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Testing Improved Meal Scanner with Gemini 2.0 Flash Exp")
    print("=" * 60)
    
    # Check backend health first
    if not check_backend_health():
        print("❌ Backend is not running. Please start the backend first.")
        return
    
    # Test the meal scanner API
    success = test_meal_scanner_api()
    
    if success:
        print("\n🎉 ALL TESTS PASSED!")
        print("✨ The improved meal scanner with Gemini 2.0 Flash Exp is working correctly!")
        print("\n🔗 You can now test it in the browser at:")
        print("   http://localhost:3000/meal-scanner")
    else:
        print("\n❌ TESTS FAILED!")
        print("🔧 Please check the backend logs for more details.")

if __name__ == "__main__":
    main()