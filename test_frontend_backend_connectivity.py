#!/usr/bin/env python3
"""
Test script to verify frontend-backend connectivity
"""

import requests
import json
from urllib.parse import urljoin

def test_backend_health():
    """Test if backend is responding"""
    print("[TEST] Testing backend health...")
    
    try:
        # Test backend health endpoint
        response = requests.get("http://localhost:8000/", timeout=10)
        
        if response.status_code == 200:
            print("[SUCCESS] Backend is responding")
            print(f"Response status: {response.status_code}")
            return True
        else:
            print(f"[ERROR] Backend returned status: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("[ERROR] Cannot connect to backend at http://localhost:8000")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False

def test_frontend_health():
    """Test if frontend is responding"""
    print("\n[TEST] Testing frontend health...")
    
    try:
        # Test frontend
        response = requests.get("http://localhost:3000/", timeout=10)
        
        if response.status_code == 200:
            print("[SUCCESS] Frontend is responding")
            print(f"Response status: {response.status_code}")
            return True
        else:
            print(f"[ERROR] Frontend returned status: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("[ERROR] Cannot connect to frontend at http://localhost:3000")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False

def test_api_endpoints():
    """Test common API endpoints"""
    print("\n[TEST] Testing API endpoints...")
    
    endpoints = [
        "/auth/status",
        "/api/health",
        "/api/status",
        "/health",
        "/status"
    ]
    
    for endpoint in endpoints:
        try:
            url = f"http://localhost:8000{endpoint}"
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                print(f"[OK] {endpoint} - Status: {response.status_code}")
                try:
                    data = response.json()
                    print(f"    Response: {json.dumps(data, indent=6)[:100]}...")
                except:
                    print(f"    Response: {response.text[:100]}...")
            else:
                print(f"[INFO] {endpoint} - Status: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print(f"[ERROR] {endpoint} - Connection failed")
        except Exception as e:
            print(f"[ERROR] {endpoint} - {str(e)[:50]}...")

def test_cors_configuration():
    """Test CORS configuration"""
    print("\n[TEST] Testing CORS configuration...")
    
    try:
        # Test preflight request
        headers = {
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Content-Type"
        }
        
        response = requests.options("http://localhost:8000/", headers=headers, timeout=5)
        
        cors_headers = {
            "Access-Control-Allow-Origin": response.headers.get("Access-Control-Allow-Origin"),
            "Access-Control-Allow-Methods": response.headers.get("Access-Control-Allow-Methods"),
            "Access-Control-Allow-Headers": response.headers.get("Access-Control-Allow-Headers")
        }
        
        print("CORS Headers:")
        for key, value in cors_headers.items():
            if value:
                print(f"  {key}: {value}")
            else:
                print(f"  {key}: [Not Set]")
                
        if cors_headers["Access-Control-Allow-Origin"]:
            print("[SUCCESS] CORS is configured")
        else:
            print("[WARNING] CORS may not be properly configured")
            
    except Exception as e:
        print(f"[ERROR] Could not test CORS: {e}")

def test_environment_variables_endpoint():
    """Test if there's an endpoint to check environment variables"""
    print("\n[TEST] Testing environment variables exposure...")
    
    try:
        # Try to get environment info (if available)
        response = requests.get("http://localhost:8000/debug/env", timeout=5)
        
        if response.status_code == 200:
            print("[INFO] Environment endpoint available")
            data = response.json()
            
            # Check for API keys (should be masked)
            sensitive_keys = ["GEMINI_API_KEY", "SECRET_KEY", "JWT_SECRET"]
            for key in sensitive_keys:
                if key in data:
                    value = data[key]
                    if len(value) > 10:
                        print(f"  {key}: {value[:10]}... [MASKED]")
                    else:
                        print(f"  {key}: [EXPOSED - SECURITY RISK!]")
        else:
            print("[INFO] Environment endpoint not available (this is normal)")
            
    except Exception as e:
        print("[INFO] Environment endpoint not available (this is normal)")

if __name__ == "__main__":
    print("Frontend-Backend Connectivity Test")
    print("=" * 50)
    
    # Test backend health
    backend_ok = test_backend_health()
    
    # Test frontend health
    frontend_ok = test_frontend_health()
    
    if backend_ok:
        # Test API endpoints
        test_api_endpoints()
        
        # Test CORS
        test_cors_configuration()
        
        # Test environment variables
        test_environment_variables_endpoint()
    
    print("\n" + "=" * 50)
    if backend_ok and frontend_ok:
        print("[COMPLETE] Frontend and backend are running and accessible")
    else:
        print("[FAILED] Some services are not accessible")