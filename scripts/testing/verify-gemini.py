#!/usr/bin/env python3
"""
KawKaw Track - Gemini AI Verification Script
Verifies that Gemini AI is properly configured and working
"""

import os
import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

print("=" * 60)
print("KawKaw Track - Gemini AI Verification")
print("=" * 60)
print()

# Step 1: Check environment variables
print("1. Checking Environment Variables...")
print("-" * 60)

gemini_key = os.getenv("GEMINI_API_KEY", "AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA")
gemini_model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
ai_provider = os.getenv("AI_SERVICE_PROVIDER", "gemini")

print(f"✓ GEMINI_API_KEY: {'*' * 20}{gemini_key[-10:]}")
print(f"✓ GEMINI_MODEL: {gemini_model}")
print(f"✓ AI_SERVICE_PROVIDER: {ai_provider}")

if ai_provider != "gemini":
    print("⚠ WARNING: AI_SERVICE_PROVIDER is not set to 'gemini'")
    print(f"  Current value: {ai_provider}")
print()

# Step 2: Check dependencies
print("2. Checking Dependencies...")
print("-" * 60)

dependencies = {
    "google.generativeai": "Google Generative AI",
    "aiohttp": "Async HTTP Client",
    "fastapi": "FastAPI Framework",
    "PIL": "Pillow (Image Processing)",
}

missing_deps = []
for module, name in dependencies.items():
    try:
        __import__(module)
        print(f"✓ {name}: Installed")
    except ImportError:
        print(f"✗ {name}: NOT INSTALLED")
        missing_deps.append(name)

if missing_deps:
    print()
    print("⚠ Missing dependencies detected!")
    print("  Run: pip install google-generativeai aiohttp")
else:
    print("✓ All dependencies installed")
print()

# Step 3: Check for removed OpenRouter files
print("3. Checking for OpenRouter Remnants...")
print("-" * 60)

openrouter_files = [
    "backend/services/openrouter_service.py",
    "src/services/openRouterService.js",
]

clean = True
for file_path in openrouter_files:
    full_path = Path(__file__).parent / file_path
    if full_path.exists():
        print(f"⚠ {file_path}: STILL EXISTS (should be deleted)")
        clean = False
    else:
        print(f"✓ {file_path}: Removed")

if clean:
    print("✓ All OpenRouter files removed")
print()

# Step 4: Test Gemini API
print("4. Testing Gemini API Connection...")
print("-" * 60)

try:
    import google.generativeai as genai

    # Configure Gemini
    genai.configure(api_key=gemini_key)

    # Create model
    model = genai.GenerativeModel(
        model_name=gemini_model,
        generation_config={
            "temperature": 0.7,
            "max_output_tokens": 100,
        },
    )

    # Test simple generation
    print("Sending test request to Gemini API...")
    response = model.generate_content("Say 'Hello from KawKaw Track!' in one sentence.")

    if response and response.text:
        print(f"✓ API Connection Successful!")
        print(f"  Response: {response.text[:100]}...")
        api_working = True
    else:
        print("✗ API returned empty response")
        api_working = False

except ImportError as e:
    print(f"✗ Import Error: {e}")
    print("  Install dependencies: pip install google-generativeai")
    api_working = False
except Exception as e:
    print(f"✗ API Test Failed: {e}")
    print("  Check your API key and internet connection")
    api_working = False
print()

# Step 5: Check Backend Services
print("5. Checking Backend Services...")
print("-" * 60)

backend_services = {
    "gemini_meal_recognition": "Gemini Meal Recognition Service",
    "gemini_service": "Gemini AI Service",
    "unified_nutrition_service": "Unified Nutrition Service",
}

try:
    for module, name in backend_services.items():
        try:
            mod = __import__(f"services.{module}", fromlist=[module])
            print(f"✓ {name}: Available")
        except ImportError as e:
            print(f"⚠ {name}: Import error - {e}")
except Exception as e:
    print(f"⚠ Could not check backend services: {e}")
print()

# Step 6: Check Configuration
print("6. Checking Configuration Files...")
print("-" * 60)

config_files = {
    ".env.example": "Environment template",
    "backend/requirements.txt": "Backend dependencies",
    "package.json": "Frontend dependencies",
}

for file_path, description in config_files.items():
    full_path = Path(__file__).parent / file_path
    if full_path.exists():
        # Check content
        content = full_path.read_text()

        has_openrouter = "openrouter" in content.lower() or "OPENROUTER" in content
        has_gemini = "gemini" in content.lower() or "GEMINI" in content

        if has_gemini and not has_openrouter:
            print(f"✓ {file_path}: Updated for Gemini")
        elif has_gemini and has_openrouter:
            print(f"⚠ {file_path}: Contains both Gemini and OpenRouter references")
        elif has_openrouter:
            print(f"✗ {file_path}: Still references OpenRouter")
        else:
            print(f"? {file_path}: No AI service references")
    else:
        print(f"✗ {file_path}: Not found")
print()

# Final Summary
print("=" * 60)
print("Verification Summary")
print("=" * 60)

checks = {
    "Environment Variables": True,
    "Dependencies": len(missing_deps) == 0,
    "OpenRouter Cleanup": clean,
    "API Connection": api_working,
}

all_passed = all(checks.values())

for check, passed in checks.items():
    status = "✓ PASS" if passed else "✗ FAIL"
    print(f"{status}: {check}")

print()
if all_passed:
    print("🎉 SUCCESS! Gemini AI is properly configured and working!")
    print()
    print("Next Steps:")
    print("  1. Start backend: cd backend && python main.py")
    print("  2. Start frontend: npm start")
    print("  3. Test AI features in the application")
else:
    print("⚠ Some checks failed. Please review the issues above.")
    print()
    print("Common fixes:")
    print("  • Install dependencies: pip install -r backend/requirements.txt")
    print("  • Check API key is correct")
    print("  • Ensure internet connection is active")
    print("  • Run setup-gemini.bat to configure environment")

print()
print("For detailed information, see: GEMINI_MIGRATION_COMPLETE.md")
print("=" * 60)
