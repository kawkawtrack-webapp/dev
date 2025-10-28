#!/usr/bin/env python3
"""
Direct API Testing for Authentication Endpoints
Tests the FastAPI authentication system without browser automation
"""

import requests
import json
from typing import Dict, Any

# Base URL for the API
BASE_URL = "http://localhost:8000"

def test_auth_endpoints():
    """Test authentication endpoints directly via HTTP requests"""
    
    print("🧪 Testing KawKaw Track Authentication API")
    print("=" * 50)
    
    # Test 1: Health check (using ping endpoint)
    print("\n1. Testing Health Endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/ping")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print(f"   Response: {response.json()}")
            print("   ✅ Health check passed")
        else:
            print("   ❌ Health check failed")
    except Exception as e:
        print(f"   ❌ Health check error: {e}")
    
    # Test 2: Register a new user
    print("\n2. Testing User Registration...")
    register_data = {
        "username": "testuser123",
        "email": "test@example.com",
        "password": "testpassword123",
        "first_name": "Test",
        "last_name": "User",
        "pdpa_consent": True,
        "marketing_consent": False,
        "data_processing_consent": True
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        
        if response.status_code == 200:
            print("   ✅ Registration successful")
        elif response.status_code == 400:
            print("   ⚠️  User might already exist")
        else:
            print("   ❌ Registration failed")
    except Exception as e:
        print(f"   ❌ Registration error: {e}")
    
    # Test 3: Login with the user
    print("\n3. Testing User Login...")
    login_data = {
        "username": "testuser123",  # FastAPI OAuth2 uses 'username' field
        "password": "testpassword123"
    }
    
    try:
        # Use form data for OAuth2 login (correct endpoint is /auth/token)
        response = requests.post(f"{BASE_URL}/auth/token", data=login_data)
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            token_data = response.json()
            print(f"   Response: {token_data}")
            access_token = token_data.get("access_token")
            
            if access_token:
                print("   ✅ Login successful")
                print(f"   🔑 Access Token: {access_token[:20]}...")
                
                # Test 4: Use the token to access protected endpoint
                print("\n4. Testing Protected Endpoint Access...")
                headers = {"Authorization": f"Bearer {access_token}"}
                
                try:
                    # Test the current user endpoint
                    response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
                    print(f"   Status: {response.status_code}")
                    
                    if response.status_code == 200:
                        user_data = response.json()
                        print(f"   User Data: {user_data}")
                        print("   ✅ Protected endpoint access successful")
                    else:
                        print(f"   ❌ Protected endpoint access failed: {response.text}")
                        
                except Exception as e:
                    print(f"   ❌ Protected endpoint error: {e}")
                    
                # Test 5: Test user profile endpoint
                print("\n5. Testing User Profile Endpoint...")
                try:
                    response = requests.get(f"{BASE_URL}/auth/profile", headers=headers)
                    print(f"   Status: {response.status_code}")
                    
                    if response.status_code == 200:
                        profile_data = response.json()
                        print(f"   Profile Data: {profile_data}")
                        print("   ✅ Profile endpoint access successful")
                    else:
                        print(f"   ❌ Profile endpoint access failed: {response.text}")
                        
                except Exception as e:
                    print(f"   ❌ Profile endpoint error: {e}")
            else:
                print("   ❌ No access token received")
        else:
            print(f"   ❌ Login failed: {response.text}")
            
    except Exception as e:
        print(f"   ❌ Login error: {e}")
    
    # Test 6: Test invalid login
    print("\n6. Testing Invalid Login...")
    invalid_login_data = {
        "username": "invalid@example.com",
        "password": "wrongpassword"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/token", data=invalid_login_data)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.text}")
        
        if response.status_code == 401:
            print("   ✅ Invalid login correctly rejected")
        else:
            print("   ❌ Invalid login handling unexpected")
            
    except Exception as e:
        print(f"   ❌ Invalid login test error: {e}")
    
    print("\n" + "=" * 50)
    print("🏁 Authentication API Testing Complete")

if __name__ == "__main__":
    test_auth_endpoints()