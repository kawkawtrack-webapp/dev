#!/usr/bin/env python3
"""
Initialize demo user data in the database.
This script creates a comprehensive demo user with meals, badges, and nutrition data.
"""

import requests
import json
import sys
from datetime import datetime

def seed_demo_data():
    """Seed the database with demo user data via API call."""
    try:
        # Call the seed demo data endpoint
        response = requests.post('http://localhost:8000/demo/seed-demo-data')
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Demo data seeded successfully!")
            print(f"   User ID: {data['user_id']}")
            print(f"   Meals created: {data['meals_created']}")
            print(f"   Badges created: {data['badges_created']}")
            return data['user_id']
        else:
            print(f"❌ Failed to seed demo data: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to backend server. Make sure it's running on port 8000.")
        print("   Start the backend with: cd backend && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000")
        return None
    except Exception as e:
        print(f"❌ Error seeding demo data: {str(e)}")
        return None

def test_demo_endpoints(user_id):
    """Test the demo endpoints to verify data is accessible."""
    try:
        # Test getting user data
        print("\n🔍 Testing demo endpoints...")
        
        # Get user data
        response = requests.get(f'http://localhost:8000/demo/user/{user_id}')
        if response.status_code == 200:
            user_data = response.json()
            print(f"✅ User data retrieved successfully")
            print(f"   Username: {user_data['user']['username']}")
            print(f"   Total meals: {user_data['total_meals']}")
            print(f"   Total badges: {user_data['total_badges']}")
        else:
            print(f"❌ Failed to get user data: {response.status_code}")
        
        # Get nutrition summary
        response = requests.get(f'http://localhost:8000/demo/nutrition-summary/{user_id}')
        if response.status_code == 200:
            nutrition_data = response.json()
            print(f"✅ Nutrition summary retrieved successfully")
            print(f"   Daily meals: {nutrition_data['weekly_averages']['total_meals']}")
            print(f"   Avg calories: {nutrition_data['weekly_averages']['avg_calories']:.1f}")
        else:
            print(f"❌ Failed to get nutrition summary: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error testing demo endpoints: {str(e)}")

def main():
    """Main function to initialize demo data."""
    print("🚀 Initializing demo user data...")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Seed demo data
    user_id = seed_demo_data()
    
    if user_id:
        # Test the endpoints
        test_demo_endpoints(user_id)
        
        print(f"\n✅ Demo data initialization complete!")
        print(f"   Demo user ID: {user_id}")
        print(f"   Use this ID for demo mode testing")
        
        # Save user ID to file for reference
        with open('demo_user_id.txt', 'w') as f:
            f.write(str(user_id))
        print(f"   User ID saved to demo_user_id.txt")
        
    else:
        print("\n❌ Demo data initialization failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()