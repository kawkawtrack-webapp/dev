#!/usr/bin/env python3
"""
Test script for the Meal Scanner API
Tests the end-to-end functionality with a realistic food image
"""

import requests
import json
import base64
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import io


def create_burger_meal_image():
    """Create a realistic burger meal image as PNG"""
    # Create a new image with white background
    width, height = 400, 300
    image = Image.new('RGB', (width, height), color='#f8f9fa')
    draw = ImageDraw.Draw(image)
    
    # Draw plate (ellipse)
    draw.ellipse([50, 200, 350, 240], fill='#e9ecef', outline='#dee2e6', width=2)
    
    # Draw burger layers from bottom to top
    # Bottom bun
    draw.ellipse([140, 185, 260, 215], fill='#deb887')
    
    # Patty
    draw.ellipse([145, 170, 255, 186], fill='#8b4513')
    
    # Cheese
    draw.ellipse([142, 162, 258, 178], fill='#ffd700')
    
    # Lettuce
    draw.ellipse([150, 156, 250, 168], fill='#90ee90')
    
    # Tomato
    draw.ellipse([155, 152, 245, 160], fill='#ff6347')
    
    # Top bun
    draw.ellipse([140, 145, 260, 175], fill='#deb887')
    
    # Sesame seeds on top bun
    draw.ellipse([185, 150, 189, 154], fill='#f5deb3')
    draw.ellipse([200, 147, 204, 151], fill='#f5deb3')
    draw.ellipse([215, 152, 219, 156], fill='#f5deb3')
    
    # French fries
    for i, x in enumerate([280, 290, 300, 310, 320]):
        height_offset = [0, -5, 5, -10, 0][i]
        draw.rectangle([x, 180 + height_offset, x + 8, 220 + height_offset], fill='#ffd700')
    
    # Drink cup
    draw.rectangle([100, 140, 140, 200], fill='#ff4444')
    draw.rectangle([105, 145, 135, 195], fill='#ffffff')
    
    # Straw
    draw.rectangle([118, 120, 122, 160], fill='#ffff00')
    
    # Convert to bytes
    img_byte_arr = io.BytesIO()
    image.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)
    
    return img_byte_arr.getvalue()


def test_meal_scanner_api():
    """Test the meal scanner API with a realistic food image"""
    
    # API endpoint
    url = "http://localhost:8000/api/food/scan-meal"
    
    # Create test food image
    print("Creating test food image...")
    image_data = create_burger_meal_image()
    
    # Prepare multipart form data
    files = {
        'image': ('test_burger.png', image_data, 'image/png')
    }
    
    data = {
        'meal_type': 'lunch',
        'notes': 'Test burger meal from automated test'
    }
    
    print("Sending request to meal scanner API...")
    print(f"URL: {url}")
    print(f"Image size: {len(image_data)} bytes")
    
    response = None
    try:
        # Send POST request
        response = requests.post(url, files=files, data=data, timeout=120)
        
        print(f"Response status code: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
        print()
        
        if response.status_code == 200:
            # Parse JSON response
            result = response.json()
            print("✅ SUCCESS! Meal scanner API is working!")
            print("=" * 50)
            print(f"Success: {result.get('success', 'N/A')}")
            print(f"Message: {result.get('message', 'N/A')}")
            
            if result.get('meal'):
                meal = result['meal']
                print(f"Meal ID: {meal.get('id', 'N/A')}")
                print(f"Meal Type: {meal.get('meal_type', 'N/A')}")
                print(f"Total Calories: {meal.get('total_calories', 'N/A')}")
                print(f"Food Items: {len(meal.get('food_items', []))}")
                
                # Print detected food items
                for i, item in enumerate(meal.get('food_items', []), 1):
                    print(f"  {i}. {item.get('name', 'Unknown')} - {item.get('calories', 'N/A')} cal")
            
            if result.get('health_analysis'):
                print(f"Health Analysis: {result['health_analysis']}")
                
        else:
            print(f"❌ ERROR! Status code: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ REQUEST ERROR: {e}")
    except json.JSONDecodeError as e:
        print(f"❌ JSON DECODE ERROR: {e}")
        if response:
            print(f"Raw response: {response.text}")
    except Exception as e:
        print(f"❌ UNEXPECTED ERROR: {e}")
    
    print("=" * 50)
    if response and response.status_code == 200:
        print("✅ Test passed!")
    else:
        print("❌ Test failed!")
        print("Please check the backend logs for more details.")


if __name__ == "__main__":
    print("🧪 Testing Meal Scanner API with Real Food Image")
    print("=" * 50)
    test_meal_scanner_api()