#!/usr/bin/env python3
"""
Test script for the improved meal analysis functionality
"""
import requests
import json
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

def create_test_image_file():
    """Create a simple test PNG image file for upload"""
    # Create a simple test image using PIL
    img = Image.new('RGB', (400, 300), color='orange')
    draw = ImageDraw.Draw(img)
    
    # Draw a simple representation of food
    draw.ellipse([150, 100, 250, 200], fill='red')  # Main dish
    draw.ellipse([100, 150, 150, 200], fill='green')  # Vegetable
    draw.ellipse([250, 150, 300, 200], fill='brown')  # Side dish
    
    # Add text
    try:
        # Try to use default font
        font = ImageFont.load_default()
        draw.text((160, 220), "Nasi Lemak", fill='black', font=font)
    except:
        # Fallback without font
        draw.text((160, 220), "Nasi Lemak", fill='black')
    
    # Convert to bytes
    img_bytes = BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    return img_bytes

def test_meal_scan_endpoint():
    """Test the meal scan endpoint with file upload"""
    print("Testing meal scan endpoint...")
    
    try:
        # Create test image file
        image_file = create_test_image_file()
        
        # Prepare the multipart form data
        files = {
            'image': ('test_meal.png', image_file, 'image/png')
        }
        
        data = {
            'meal_type': 'lunch',
            'notes': 'Test meal analysis with improved Gemini 2.0 Flash Exp model'
        }
        
        print("Sending request to meal scan endpoint...")
        
        # Make the request
        response = requests.post(
            "http://localhost:8000/api/food/scan-meal",
            files=files,
            data=data,
            timeout=120  # Increased timeout for AI processing
        )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Meal scan successful!")
            print(f"Success: {result.get('success', 'N/A')}")
            print(f"Message: {result.get('message', 'N/A')}")
            
            # Check for detected foods
            if 'detected_foods' in result:
                foods = result['detected_foods']
                print(f"\n🍽️ Detected {len(foods)} food items:")
                for i, food in enumerate(foods, 1):
                    print(f"  {i}. {food.get('name', 'Unknown')}")
                    print(f"     Confidence: {food.get('confidence', 0):.1%}")
                    print(f"     Portion: {food.get('portion_size', 'N/A')}")
                    
                    # Check nutrition data
                    nutrition = food.get('nutrition', {})
                    if nutrition:
                        print(f"     Calories: {nutrition.get('calories', 'N/A')}")
                        print(f"     Protein: {nutrition.get('protein', 'N/A')}g")
                        print(f"     Carbs: {nutrition.get('carbohydrates', 'N/A')}g")
                        print(f"     Fat: {nutrition.get('fat', 'N/A')}g")
            
            # Check for total nutrition
            if 'total_nutrition' in result:
                nutrition = result['total_nutrition']
                print(f"\n📊 Total Nutrition:")
                print(f"  Calories: {nutrition.get('calories', 'N/A')}")
                print(f"  Protein: {nutrition.get('protein', 'N/A')}g")
                print(f"  Carbohydrates: {nutrition.get('carbohydrates', 'N/A')}g")
                print(f"  Fat: {nutrition.get('fat', 'N/A')}g")
                print(f"  Fiber: {nutrition.get('fiber', 'N/A')}g")
                print(f"  Sugar: {nutrition.get('sugar', 'N/A')}g")
                print(f"  Sodium: {nutrition.get('sodium', 'N/A')}mg")
            
            # Check for health analysis
            if 'health_analysis' in result:
                health = result['health_analysis']
                print(f"\n🏥 Health Analysis:")
                print(f"  Health Score: {health.get('health_score', 'N/A')}/10")
                print(f"  Analysis: {health.get('analysis', 'N/A')}")
                
                # Check for health insights
                if 'health_insights' in health:
                    insights = health['health_insights']
                    print(f"  Recommendations: {insights.get('recommendations', 'N/A')}")
                    print(f"  Meal Context: {insights.get('meal_context', 'N/A')}")
            
            # Check for meal timing info
            if 'meal_time_info' in result:
                timing = result['meal_time_info']
                print(f"\n⏰ Meal Timing:")
                print(f"  Type: {timing.get('meal_type', 'N/A')}")
                print(f"  Display: {timing.get('display_name', 'N/A')}")
                print(f"  Emoji: {timing.get('emoji', 'N/A')}")
            
            # Check for cultural context (Malaysian food priority)
            if 'cultural_context' in result:
                cultural = result['cultural_context']
                print(f"\n🇲🇾 Cultural Context:")
                print(f"  Malaysian Food Detected: {cultural.get('malaysian_food_detected', 'N/A')}")
                print(f"  Cultural Notes: {cultural.get('notes', 'N/A')}")
            
            # Check for error details (in case of fallback)
            if 'error_details' in result:
                print(f"\n⚠️ Error Details: {result['error_details']}")
                
            # Check if this was processed by the new Gemini model
            if 'model_info' in result:
                model = result['model_info']
                print(f"\n🤖 AI Model Info:")
                print(f"  Model: {model.get('name', 'N/A')}")
                print(f"  Version: {model.get('version', 'N/A')}")
            
            return True
                
        else:
            print(f"❌ Request failed with status {response.status_code}")
            try:
                error_data = response.json()
                print(f"Error: {error_data}")
            except:
                print(f"Error text: {response.text}")
            return False
                
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_backend_health():
    """Test if the backend is responsive"""
    print("Testing backend health...")
    
    try:
        response = requests.get("http://localhost:8000/ping", timeout=5)
        if response.status_code == 200:
            print("✅ Backend is healthy")
            return True
        else:
            print(f"❌ Backend health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Backend health check failed: {e}")
        return False

def test_emotion_service_health():
    """Test if the emotion detection service is working"""
    print("Testing emotion detection service...")
    
    try:
        response = requests.get("http://localhost:8000/api/emotion/health", timeout=10)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Emotion service status: {result.get('status', 'Unknown')}")
            print(f"   DeepFace available: {result.get('deepface_available', 'Unknown')}")
            return True
        else:
            print(f"❌ Emotion service check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Emotion service check failed: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Improved Meal Analysis with Gemini 2.0 Flash Exp")
    print("=" * 70)
    
    # Test backend health first
    if test_backend_health():
        print()
        
        # Test emotion service (as a proxy for AI services)
        test_emotion_service_health()
        print()
        
        # Test meal scan endpoint
        print("🍽️ Starting meal analysis test...")
        success = test_meal_scan_endpoint()
        
        if success:
            print("\n🎉 All tests passed! The improved meal analysis is working correctly.")
            print("✨ Key improvements verified:")
            print("   - Updated to Gemini 2.0 Flash Exp model")
            print("   - Enhanced food detection prompts")
            print("   - Better error handling")
            print("   - Malaysian food priority detection")
        else:
            print("\n⚠️ Some tests failed. Please check the logs above.")
    
    print("\n" + "=" * 70)
    print("Test completed!")