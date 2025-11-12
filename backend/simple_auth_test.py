#!/usr/bin/env python3
"""
Simple test for authentication flow without unicode characters
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_registration():
    """Test user registration"""
    print("Testing user registration...")
    
    user_data = {
        "username": "testuser123",
        "email": "test123@example.com", 
        "password": "Test123456",
        "first_name": "Test",
        "last_name": "User"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/auth/register", json=user_data)
        print(f"Registration Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("Registration successful!")
            return True
        elif response.status_code == 400 and "already" in response.text:
            print("User already exists, proceeding to login test")
            return True
        else:
            print("Registration failed")
            return False
            
    except Exception as e:
        print(f"Registration error: {e}")
        return False

def test_login():
    """Test user login"""
    print("\nTesting user login...")
    
    login_data = {
        "username": "test123@example.com",  # Using email as username
        "password": "Test123456"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/auth/token", data=login_data)
        print(f"Login Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            token_data = response.json()
            access_token = token_data.get("access_token")
            print("Login successful!")
            print(f"Access Token: {access_token[:50] if access_token else 'None'}...")
            return access_token
        else:
            print("Login failed")
            return None
            
    except Exception as e:
        print(f"Login error: {e}")
        return None

def test_profile(access_token):
    """Test getting user profile"""
    print("\nTesting user profile...")
    
    headers = {"Authorization": f"Bearer {access_token}"}
    
    try:
        response = requests.get(f"{BASE_URL}/api/auth/profile", headers=headers)
        print(f"Profile Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("Profile retrieval successful!")
            return True
        else:
            print("Profile retrieval failed")
            return False
            
    except Exception as e:
        print(f"Profile error: {e}")
        return False

def main():
    """Run all authentication tests"""
    print("Starting Authentication Flow Test")
    print("=" * 50)
    
    # Test registration
    if not test_registration():
        return
    
    # Test login
    access_token = test_login()
    if not access_token:
        return
    
    # Test profile
    test_profile(access_token)
    
    print("\nAuthentication flow test completed!")

if __name__ == "__main__":
    main()