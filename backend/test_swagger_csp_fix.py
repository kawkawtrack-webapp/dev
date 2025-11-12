"""
Test script to verify Swagger UI CSP fixes
"""

import asyncio
import aiohttp
import json
from typing import Dict, List

async def test_csp_headers(base_url: str = "http://localhost:8000") -> Dict[str, any]:
    """Test CSP headers for different endpoints"""
    
    results = {
        "base_url": base_url,
        "tests": [],
        "summary": {
            "passed": 0,
            "failed": 0,
            "total": 0
        }
    }
    
    # Test endpoints
    endpoints = [
        {"path": "/", "expected_csp_type": "standard"},
        {"path": "/docs", "expected_csp_type": "swagger"},
        {"path": "/openapi.json", "expected_csp_type": "swagger"},
        {"path": "/redoc", "expected_csp_type": "swagger"},
    ]
    
    async with aiohttp.ClientSession() as session:
        for endpoint in endpoints:
            url = f"{base_url}{endpoint['path']}"
            test_result = {
                "endpoint": endpoint['path'],
                "url": url,
                "status_code": None,
                "csp_header": None,
                "cors_headers": {},
                "expected_csp_type": endpoint['expected_csp_type'],
                "passed": False,
                "issues": []
            }
            
            try:
                async with session.get(url, timeout=10) as response:
                    test_result["status_code"] = response.status
                    
                    # Check CSP header
                    csp_header = response.headers.get("Content-Security-Policy", "")
                    test_result["csp_header"] = csp_header
                    
                    # Check CORS headers
                    cors_headers = {
                        "Access-Control-Allow-Origin": response.headers.get("Access-Control-Allow-Origin", ""),
                        "Access-Control-Allow-Methods": response.headers.get("Access-Control-Allow-Methods", ""),
                        "Access-Control-Allow-Headers": response.headers.get("Access-Control-Allow-Headers", ""),
                    }
                    test_result["cors_headers"] = cors_headers
                    
                    # Validate CSP for Swagger routes
                    if endpoint['expected_csp_type'] == "swagger":
                        if "https://cdn.jsdelivr.net" in csp_header:
                            test_result["passed"] = True
                            test_result["issues"].append("✅ CSP allows CDN resources")
                        else:
                            test_result["issues"].append("❌ CSP does not allow CDN resources")
                        
                        # Check for required CSP directives
                        required_directives = ["script-src", "style-src", "font-src"]
                        for directive in required_directives:
                            if directive in csp_header:
                                test_result["issues"].append(f"✅ {directive} directive present")
                            else:
                                test_result["issues"].append(f"❌ {directive} directive missing")
                    else:
                        # Standard routes should have restrictive CSP
                        if "https://cdn.jsdelivr.net" not in csp_header:
                            test_result["passed"] = True
                            test_result["issues"].append("✅ Standard CSP is restrictive")
                        else:
                            test_result["issues"].append("⚠️ Standard CSP allows CDN (may be too permissive)")
                    
                    # Validate CORS headers
                    if cors_headers["Access-Control-Allow-Origin"] == "*":
                        test_result["issues"].append("✅ CORS allows all origins (good for Swagger)")
                    elif cors_headers["Access-Control-Allow-Origin"]:
                        test_result["issues"].append("✅ CORS has specific origins configured")
                    else:
                        test_result["issues"].append("❌ No CORS header found")
                    
            except Exception as e:
                test_result["issues"].append(f"❌ Request failed: {str(e)}")
            
            results["tests"].append(test_result)
            
            if test_result["passed"]:
                results["summary"]["passed"] += 1
            else:
                results["summary"]["failed"] += 1
            results["summary"]["total"] += 1
    
    return results

async def test_swagger_ui_functionality(base_url: str = "http://localhost:8000") -> Dict[str, any]:
    """Test Swagger UI functionality"""
    
    results = {
        "base_url": base_url,
        "tests": [],
        "summary": {
            "passed": 0,
            "failed": 0,
            "total": 0
        }
    }
    
    # Test Swagger UI components
    tests = [
        {
            "name": "OpenAPI Schema Access",
            "url": f"{base_url}/openapi.json",
            "expected_status": 200,
            "validate": lambda response: "openapi" in response.get("info", {}).get("title", "").lower()
        },
        {
            "name": "Swagger UI HTML",
            "url": f"{base_url}/docs",
            "expected_status": 200,
            "validate": lambda response: "swagger" in response.lower() and "html" in response.lower()
        }
    ]
    
    async with aiohttp.ClientSession() as session:
        for test in tests:
            test_result = {
                "name": test["name"],
                "url": test["url"],
                "status_code": None,
                "response_type": None,
                "passed": False,
                "issues": []
            }
            
            try:
                async with session.get(test["url"], timeout=10) as response:
                    test_result["status_code"] = response.status
                    test_result["response_type"] = response.headers.get("content-type", "")
                    
                    if response.status == test["expected_status"]:
                        content = await response.text()
                        if test["validate"](content):
                            test_result["passed"] = True
                            test_result["issues"].append("✅ Content validation passed")
                        else:
                            test_result["issues"].append("❌ Content validation failed")
                    else:
                        test_result["issues"].append(f"❌ Expected status {test['expected_status']}, got {response.status}")
                        
            except Exception as e:
                test_result["issues"].append(f"❌ Request failed: {str(e)}")
            
            results["tests"].append(test_result)
            
            if test_result["passed"]:
                results["summary"]["passed"] += 1
            else:
                results["summary"]["failed"] += 1
            results["summary"]["total"] += 1
    
    return results

def print_results(results: Dict[str, any], title: str):
    """Print test results in a readable format"""
    
    print(f"\n{'='*60}")
    print(f"🧪 {title}")
    print(f"{'='*60}")
    print(f"Base URL: {results['base_url']}")
    print(f"Summary: {results['summary']['passed']}/{results['summary']['total']} tests passed")
    
    for test in results["tests"]:
        print(f"\n📋 {test.get('name', test.get('endpoint', 'Unknown'))}")
        print(f"   URL: {test.get('url', 'N/A')}")
        print(f"   Status: {test.get('status_code', 'N/A')}")
        
        if test.get("csp_header"):
            print(f"   CSP: {test['csp_header'][:100]}...")
        
        for issue in test.get("issues", []):
            print(f"   {issue}")
        
        status = "✅ PASSED" if test.get("passed", False) else "❌ FAILED"
        print(f"   Result: {status}")

async def main():
    """Main test function"""
    print("🚀 Testing Swagger UI CSP Fixes")
    print("Make sure the FastAPI server is running on http://localhost:8000")
    
    # Test CSP headers
    csp_results = await test_csp_headers()
    print_results(csp_results, "CSP Header Tests")
    
    # Test Swagger UI functionality
    ui_results = await test_swagger_ui_functionality()
    print_results(ui_results, "Swagger UI Functionality Tests")
    
    # Overall summary
    total_passed = csp_results["summary"]["passed"] + ui_results["summary"]["passed"]
    total_tests = csp_results["summary"]["total"] + ui_results["summary"]["total"]
    
    print(f"\n{'='*60}")
    print(f"📊 OVERALL SUMMARY")
    print(f"{'='*60}")
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {total_passed}")
    print(f"Failed: {total_tests - total_passed}")
    print(f"Success Rate: {(total_passed/total_tests)*100:.1f}%")
    
    if total_passed == total_tests:
        print("\n🎉 All tests passed! Swagger UI CSP fixes are working correctly.")
    else:
        print("\n⚠️ Some tests failed. Please check the issues above.")
    
    # Save detailed results
    with open("swagger_csp_test_results.json", "w") as f:
        json.dump({
            "csp_tests": csp_results,
            "ui_tests": ui_results,
            "timestamp": str(asyncio.get_event_loop().time())
        }, f, indent=2)
    
    print(f"\n📄 Detailed results saved to: swagger_csp_test_results.json")

if __name__ == "__main__":
    asyncio.run(main())