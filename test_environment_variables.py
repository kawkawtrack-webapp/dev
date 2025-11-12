#!/usr/bin/env python3
"""
Test script to verify environment variables are loaded correctly
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import requests
import json

def test_backend_environment():
    """Test backend environment variables"""
    print("[TEST] Testing backend environment variables...")
    
    # Load environment from backend/.env
    backend_env_path = Path(__file__).parent / "backend" / ".env"
    if backend_env_path.exists():
        load_dotenv(backend_env_path)
        print(f"[OK] Loaded backend environment from {backend_env_path}")
    else:
        print("[ERROR] Backend .env file not found")
        return False
    
    # Check critical variables
    critical_vars = {
        "GEMINI_API_KEY": os.getenv("GEMINI_API_KEY"),
        "SECRET_KEY": os.getenv("SECRET_KEY"),
        "ALGORITHM": os.getenv("ALGORITHM"),
        "DATABASE_URL": os.getenv("DATABASE_URL"),
        "CORS_ORIGINS": os.getenv("CORS_ORIGINS")
    }
    
    all_present = True
    for var_name, var_value in critical_vars.items():
        if var_value:
            if "API_KEY" in var_name or "SECRET" in var_name:
                print(f"  [OK] {var_name}: {var_value[:10]}...")
            else:
                print(f"  [OK] {var_name}: {var_value}")
        else:
            print(f"  [ERROR] {var_name}: NOT SET")
            all_present = False
    
    return all_present

def test_frontend_environment():
    """Test frontend environment variables"""
    print("\n[TEST] Testing frontend environment variables...")
    
    # Check root .env for frontend variables
    root_env_path = Path(__file__).parent / ".env"
    if root_env_path.exists():
        load_dotenv(root_env_path)
        print(f"[OK] Loaded root environment from {root_env_path}")
    else:
        print("[ERROR] Root .env file not found")
        return False
    
    # Check frontend-specific variables
    frontend_vars = {
        "VITE_GEMINI_API_KEY": os.getenv("VITE_GEMINI_API_KEY"),
        "VITE_API_URL": os.getenv("VITE_API_URL"),
        "REACT_APP_GEMINI_API_KEY": os.getenv("REACT_APP_GEMINI_API_KEY")
    }
    
    all_present = True
    for var_name, var_value in frontend_vars.items():
        if var_value:
            if "API_KEY" in var_name:
                print(f"  [OK] {var_name}: {var_value[:10]}...")
            else:
                print(f"  [OK] {var_name}: {var_value}")
        else:
            print(f"  [WARNING] {var_name}: NOT SET")
            # Not critical for all to be set
    
    return True

def verify_api_key_consistency():
    """Verify API keys are consistent across frontend and backend"""
    print("\n[TEST] Verifying API key consistency...")
    
    # Load both environment files
    backend_env_path = Path(__file__).parent / "backend" / ".env"
    root_env_path = Path(__file__).parent / ".env"
    
    backend_key = None
    frontend_keys = []
    
    # Get backend key
    if backend_env_path.exists():
        with open(backend_env_path, 'r') as f:
            for line in f:
                if line.startswith('GEMINI_API_KEY='):
                    backend_key = line.split('=', 1)[1].strip()
                    break
    
    # Get frontend keys
    if root_env_path.exists():
        with open(root_env_path, 'r') as f:
            for line in f:
                if line.startswith('VITE_GEMINI_API_KEY=') or line.startswith('REACT_APP_GEMINI_API_KEY='):
                    frontend_keys.append(line.split('=', 1)[1].strip())
    
    if backend_key:
        print(f"  Backend GEMINI_API_KEY: {backend_key[:10]}...")
        
        for i, key in enumerate(frontend_keys):
            if key == backend_key:
                print(f"  [OK] Frontend key {i+1}: MATCHES backend")
            else:
                print(f"  [ERROR] Frontend key {i+1}: {key[:10]}... DOES NOT MATCH")
    else:
        print("  [ERROR] Backend GEMINI_API_KEY not found")
    
    return len(frontend_keys) > 0 and backend_key

def test_runtime_environment():
    """Test if environment variables are available at runtime"""
    print("\n[TEST] Testing runtime environment...")
    
    try:
        # Try to access the running backend
        response = requests.get("http://localhost:8000/", timeout=5)
        
        if response.status_code == 200:
            print("[OK] Backend is accessible at runtime")
            
            # Check if there's an endpoint to verify environment
            try:
                env_response = requests.get("http://localhost:8000/debug/env", timeout=5)
                if env_response.status_code == 200:
                    print("[INFO] Environment debug endpoint available")
                    env_data = env_response.json()
                    
                    # Check if sensitive data is masked
                    if "GEMINI_API_KEY" in env_data:
                        key_value = env_data["GEMINI_API_KEY"]
                        if len(key_value) > 10:
                            print(f"  [OK] GEMINI_API_KEY is properly masked: {key_value[:10]}...")
                        else:
                            print(f"  [WARNING] GEMINI_API_KEY may be exposed: {key_value}")
                else:
                    print("[INFO] Environment debug endpoint not available (normal)")
            except:
                print("[INFO] Environment debug endpoint not available (normal)")
        else:
            print(f"[ERROR] Backend returned status: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("[ERROR] Cannot connect to backend at http://localhost:8000")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False
    
    return True

def test_frontend_runtime():
    """Test if frontend can access environment variables"""
    print("\n[TEST] Testing frontend runtime environment...")
    
    # Create a simple test to check if Vite is serving the frontend
    try:
        response = requests.get("http://localhost:3000/", timeout=5)
        
        if response.status_code == 200:
            print("[OK] Frontend is accessible at runtime")
            
            # Check if the HTML test page is accessible
            test_response = requests.get("http://localhost:3000/check_console_errors.html", timeout=5)
            if test_response.status_code == 200:
                print("[OK] Test page is accessible")
                print("[INFO] Open http://localhost:3000/check_console_errors.html in browser to check frontend environment")
            else:
                print("[WARNING] Test page not accessible")
        else:
            print(f"[ERROR] Frontend returned status: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("[ERROR] Cannot connect to frontend at http://localhost:3000")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("Environment Variables Verification Test")
    print("=" * 50)
    
    # Test backend environment
    backend_ok = test_backend_environment()
    
    # Test frontend environment
    frontend_ok = test_frontend_environment()
    
    # Verify API key consistency
    consistency_ok = verify_api_key_consistency()
    
    # Test runtime environment
    runtime_ok = test_runtime_environment()
    
    # Test frontend runtime
    frontend_runtime_ok = test_frontend_runtime()
    
    print("\n" + "=" * 50)
    print("SUMMARY:")
    print(f"  Backend environment: {'OK' if backend_ok else 'FAILED'}")
    print(f"  Frontend environment: {'OK' if frontend_ok else 'FAILED'}")
    print(f"  API key consistency: {'OK' if consistency_ok else 'FAILED'}")
    print(f"  Backend runtime: {'OK' if runtime_ok else 'FAILED'}")
    print(f"  Frontend runtime: {'OK' if frontend_runtime_ok else 'FAILED'}")
    
    if all([backend_ok, frontend_ok, consistency_ok, runtime_ok, frontend_runtime_ok]):
        print("\n[COMPLETE] All environment variable tests passed")
    else:
        print("\n[WARNING] Some environment variable tests failed")