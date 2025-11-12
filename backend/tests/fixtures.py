"""
Test Fixtures and Mock Data for Meal Scanner Tests
Provides reusable test data and mock objects for comprehensive testing
"""

import pytest
import asyncio
import io
import base64
import json
from datetime import datetime
from PIL import Image
from unittest.mock import AsyncMock, MagicMock
from fastapi import UploadFile


class MockDataGenerator:
    """Generator for mock data used in tests"""
    
    @staticmethod
    def create_sample_image(width=300, height=300, color='red'):
        """Create a sample PIL image for testing"""
        image = Image.new('RGB', (width, height), color=color)
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        return buffered.getvalue()
    
    @staticmethod
    def create_upload_file(filename="test_meal.jpg", content_type="image/jpeg"):
        """Create a mock UploadFile for testing"""
        image_data = MockDataGenerator.create_sample_image()
        upload_file = MagicMock(spec=UploadFile)
        upload_file.filename = filename
        upload_file.content_type = content_type
        upload_file.size = len(image_data)
        upload_file.read = AsyncMock(return_value=image_data)
        return upload_file
    
    @staticmethod
    def create_malaysian_meal_analysis():
        """Create mock Malaysian meal analysis data"""
        return {
            "success": True,
            "meal_analysis": {
                "identified_dishes": ["nasi lemak", "telur"],
                "ingredients": ["rice", "coconut milk", "anchovies", "egg"],
                "confidence_score": 0.9
            },
            "preparation_context": {
                "identified_methods": ["steaming", "frying"],
                "nutritional_impact": ["Preserves nutrients", "Adds healthy fats"]
            },
            "ingredient_insights": {
                "local_ingredients": ["santan", "ikan bilis"],
                "nutritional_highlights": [
                    "Rich in medium-chain triglycerides",
                    "High in protein and calcium"
                ]
            },
            "seasonal_context": {
                "current_season": "dry_season",
                "abundant_ingredients": ["tropical fruits", "local vegetables"],
                "nutritional_considerations": [
                    "High vitamin C content supports immunity",
                    "Local vegetables provide fiber"
                ]
            },
            "medical_safety": {
                "allergen_warnings": [
                    {
                        "allergen": "shellfish",
                        "associated_foods": ["ikan bilis"],
                        "warning": "Contains shellfish - potential allergen"
                    }
                ],
                "high_sodium_foods": [],
                "high_sugar_foods": [],
                "high_fat_foods": [
                    {
                        "dish": "nasi lemak",
                        "warning": "High in fat - consume in moderation"
                    }
                ],
                "spice_level_warnings": [],
                "dietary_restriction_conflicts": [],
                "medical_considerations": [
                    "This analysis is for nutritional information only",
                    "Consult healthcare professional for medical concerns"
                ]
            },
            "practical_suggestions": [
                "Portion control: Limit to 1 scoop rice with moderate sambal",
                "Balance with fresh ulam (local herbs)"
            ],
            "medical_disclaimer": "⚕️ This analysis is for nutritional information only and not medical advice."
        }
    
    @staticmethod
    def create_gemini_analysis():
        """Create mock Gemini meal analysis data"""
        return {
            "success": True,
            "analysis": {
                "detected_foods": [
                    {
                        "name": "nasi lemak",
                        "category": "main_course",
                        "confidence": 0.95,
                        "estimated_portion_grams": 300,
                        "cooking_method": "steaming",
                        "ingredients": ["rice", "coconut milk", "anchovies"],
                        "nutrition": {
                            "calories": 380,
                            "protein": 12,
                            "carbohydrates": 45,
                            "fat": 18,
                            "fiber": 3
                        },
                        "health_benefits": ["Energy from complex carbs"],
                        "allergens": ["peanuts"],
                        "dietary_tags": ["halal"]
                    }
                ],
                "total_nutrition": {
                    "calories": 380,
                    "protein": 12,
                    "carbohydrates": 45,
                    "fat": 18,
                    "fiber": 3
                },
                "health_analysis": {
                    "health_score": 75,
                    "nutritional_balance": "moderate",
                    "calorie_density": "moderate"
                },
                "malaysian_context": {
                    "is_malaysian_dish": True,
                    "local_name": "nasi lemak",
                    "spice_level": "medium"
                },
                "confidence": 0.95
            },
            "raw_response": "Mock Gemini response"
        }
    
    @staticmethod
    def create_nutrition_data(food_name="nasi lemak"):
        """Create mock nutrition data"""
        return {
            "name": food_name,
            "nutrition": {
                "calories": 163,
                "protein": 4.5,
                "carbohydrates": 23,
                "fat": 6.5,
                "fiber": 3,
                "sodium": 400,
                "sugar": 1
            },
            "is_malaysian_food": True,
            "source": "NutriWeb API",
            "scanner_approved": True
        }
    
    @staticmethod
    def create_user_context():
        """Create mock user context data"""
        return {
            "user_id": "test_user_123",
            "dietary_restrictions": ["halal"],
            "health_goals": ["weight_loss"],
            "spice_tolerance": "medium",
            "cultural_preferences": "malaysian",
            "timestamp": datetime.now().isoformat(),
            "notes": "Test meal scan"
        }
    
    @staticmethod
    def create_auth_headers():
        """Create mock authentication headers"""
        return {"Authorization": "Bearer mock_token"}
    
    @staticmethod
    def create_malaysian_dishes():
        """Create list of Malaysian dishes for testing"""
        return [
            "nasi lemak",
            "char kway teow",
            "laksa",
            "rendang",
            "satay",
            "roti canai",
            "mee goreng",
            "nasi goreng",
            "curry mee",
            "hokkien mee",
            "assam laksa",
            "cendol",
            "kuih",
            "rojak"
        ]
    
    @staticmethod
    def create_malaysian_ingredients():
        """Create list of Malaysian ingredients for testing"""
        return [
            "sambal",
            "belacan",
            "tempeh",
            "kangkung",
            "petai",
            "santan",
            "lemongrass",
            "galangal",
            "tamarind",
            "serai",
            "cili",
            "bawang",
            "halia",
            "kunyit"
        ]


class MockServiceFactory:
    """Factory for creating mock services"""
    
    @staticmethod
    def create_mock_malaysian_meal_scanner():
        """Create a mock Malaysian meal scanner service"""
        mock_scanner = AsyncMock()
        mock_scanner.scan_malaysian_meal_with_medical_safety.return_value = (
            MockDataGenerator.create_malaysian_meal_analysis()
        )
        return mock_scanner
    
    @staticmethod
    def create_mock_gemini_service():
        """Create a mock Gemini meal recognition service"""
        mock_service = AsyncMock()
        mock_service.analyze_meal_image.return_value = (
            MockDataGenerator.create_gemini_analysis()
        )
        return mock_service
    
    @staticmethod
    def create_mock_image_service():
        """Create a mock image service"""
        mock_service = AsyncMock()
        
        # Mock save_image method
        async def mock_save_image(upload_file):
            return (
                "test_filename.jpg",
                "test_path/test_filename.jpg",
                len(upload_file.read()),
                (300, 300)
            )
        
        mock_service.save_image = mock_save_image
        
        # Mock _process_image method
        def mock_process_image(image_data):
            return (
                MockDataGenerator.create_sample_image(),
                (300, 300)
            )
        
        mock_service._process_image = mock_process_image
        
        return mock_service
    
    @staticmethod
    def create_mock_nutrition_service():
        """Create a mock nutrition service"""
        mock_service = MagicMock()
        mock_service.get_nutrition_for_scanner.return_value = (
            MockDataGenerator.create_nutrition_data()
        )
        return mock_service
    
    @staticmethod
    def create_mock_auth_service():
        """Create a mock authentication service"""
        mock_service = MagicMock()
        
        # Mock user
        mock_user = MagicMock()
        mock_user.id = "test_user_id"
        mock_user.dietary_restrictions = ["halal"]
        mock_user.health_goals = ["weight_loss"]
        mock_user.spice_tolerance = "medium"
        mock_user.cultural_preferences = "malaysian"
        
        mock_service.get_current_user.return_value = mock_user
        return mock_service


# Test fixtures
@pytest.fixture
def sample_image_data():
    """Create sample image data for testing"""
    return MockDataGenerator.create_sample_image()


@pytest.fixture
def sample_upload_file():
    """Create sample upload file for testing"""
    return MockDataGenerator.create_upload_file()


@pytest.fixture
def malaysian_meal_analysis():
    """Create Malaysian meal analysis data for testing"""
    return MockDataGenerator.create_malaysian_meal_analysis()


@pytest.fixture
def gemini_analysis():
    """Create Gemini analysis data for testing"""
    return MockDataGenerator.create_gemini_analysis()


@pytest.fixture
def nutrition_data():
    """Create nutrition data for testing"""
    return MockDataGenerator.create_nutrition_data()


@pytest.fixture
def user_context():
    """Create user context data for testing"""
    return MockDataGenerator.create_user_context()


@pytest.fixture
def auth_headers():
    """Create authentication headers for testing"""
    return MockDataGenerator.create_auth_headers()


@pytest.fixture
def malaysian_dishes():
    """Create Malaysian dishes list for testing"""
    return MockDataGenerator.create_malaysian_dishes()


@pytest.fixture
def malaysian_ingredients():
    """Create Malaysian ingredients list for testing"""
    return MockDataGenerator.create_malaysian_ingredients()


@pytest.fixture
def mock_malaysian_meal_scanner():
    """Create mock Malaysian meal scanner service"""
    return MockServiceFactory.create_mock_malaysian_meal_scanner()


@pytest.fixture
def mock_gemini_service():
    """Create mock Gemini meal recognition service"""
    return MockServiceFactory.create_mock_gemini_service()


@pytest.fixture
def mock_image_service():
    """Create mock image service"""
    return MockServiceFactory.create_mock_image_service()


@pytest.fixture
def mock_nutrition_service():
    """Create mock nutrition service"""
    return MockServiceFactory.create_mock_nutrition_service()


@pytest.fixture
def mock_auth_service():
    """Create mock authentication service"""
    return MockServiceFactory.create_mock_auth_service()


# Complex test fixtures
@pytest.fixture
def complex_malaysian_meal():
    """Create complex Malaysian meal data for testing"""
    return {
        "identified_dishes": [
            {
                "name": "nasi lemak",
                "name_malay": "Nasi Lemak",
                "is_malaysian_food": True,
                "confidence": 0.95,
                "enhanced": True,
                "source": "malaysian_ai_scanner",
                "category": "main_course",
                "spice_level": "medium",
                "halal": True,
                "nutrition": {
                    "calories": 380,
                    "protein": 12,
                    "carbohydrates": 45,
                    "fat": 18,
                    "fiber": 3,
                    "sugar": 2,
                    "sodium": 400
                },
                "allergens": ["peanuts"],
                "dietary_tags": ["halal"],
                "estimated_portion_grams": 300
            },
            {
                "name": "telur",
                "name_malay": "Telur",
                "is_malaysian_food": True,
                "confidence": 0.85,
                "enhanced": True,
                "source": "malaysian_ai_scanner",
                "category": "side_dish",
                "spice_level": "mild",
                "halal": True,
                "nutrition": {
                    "calories": 155,
                    "protein": 13,
                    "carbohydrates": 1.1,
                    "fat": 11,
                    "fiber": 0,
                    "sugar": 1.1,
                    "sodium": 124
                },
                "allergens": [],
                "dietary_tags": ["halal"],
                "estimated_portion_grams": 50
            }
        ],
        "total_nutrition": {
            "calories": 535,
            "protein": 25,
            "carbohydrates": 46.1,
            "fat": 29,
            "fiber": 3,
            "sugar": 3.1,
            "sodium": 524
        },
        "health_analysis": {
            "health_score": 75,
            "calorie_rating": "medium",
            "protein_rating": "good",
            "fiber_rating": "good",
            "balanced_meal": True
        },
        "health_insights": {
            "strengths": [
                "Well-balanced meal with good nutritional profile",
                "Contains 2 traditional Malaysian dishes with cultural benefits"
            ],
            "concerns": [
                "High calorie content - consider portion control"
            ],
            "recommendations": [
                "Portion control: Limit to 1 scoop rice",
                "Balance with fresh ulam (local herbs)"
            ]
        },
        "meal_context": {
            "meal_type": "breakfast",
            "auto_detected": True,
            "timestamp": datetime.now().isoformat(),
            "cultural_context": {
                "meal_timing": "breakfast",
                "regional_origin": "nationwide"
            },
            "seasonal_context": {
                "season": "dry_season",
                "available_ingredients": ["tropical fruits"]
            },
            "malaysian_context": True
        },
        "enhancement_stats": {
            "total_foods": 2,
            "enhanced_foods": 2,
            "malaysian_foods": 2,
            "data_sources": ["malaysian_ai_scanner", "gemini_vision", "local_database"]
        },
        "practical_suggestions": [
            "Portion control: Limit to 1 scoop rice with moderate sambal",
            "Balance with fresh ulam (local herbs)"
        ],
        "medical_safety": {
            "allergen_warnings": [
                {
                    "allergen": "peanuts",
                    "associated_foods": ["nasi lemak"],
                    "warning": "Contains peanuts - potential allergen"
                }
            ],
            "high_sodium_foods": [],
            "high_sugar_foods": [],
            "high_fat_foods": [
                {
                    "dish": "nasi lemak",
                    "warning": "High in fat - consume in moderation"
                }
            ],
            "spice_level_warnings": [],
            "dietary_restriction_conflicts": [],
            "medical_considerations": [
                "This analysis is for nutritional information only",
                "Consult healthcare professional for medical concerns"
            ]
        },
        "cultural_insights": {
            "identified_methods": ["steaming", "frying"],
            "nutritional_impact": ["Preserves nutrients", "Adds healthy fats"]
        },
        "seasonal_insights": {
            "current_season": "dry_season",
            "abundant_ingredients": ["tropical fruits", "local vegetables"],
            "nutritional_considerations": [
                "High vitamin C content supports immunity",
                "Local vegetables provide fiber"
            ]
        }
    }


@pytest.fixture
def large_image_data():
    """Create large image data for testing"""
    return MockDataGenerator.create_sample_image(width=2000, height=2000)


@pytest.fixture
def invalid_image_data():
    """Create invalid image data for testing"""
    return b"not an image"


@pytest.fixture
def oversized_image_data():
    """Create oversized image data for testing"""
    # Create 15MB of data
    return b"x" * (15 * 1024 * 1024)


# Mock response fixtures
@pytest.fixture
def success_response():
    """Create a success response for testing"""
    return {
        "success": True,
        "message": "Operation completed successfully"
    }


@pytest.fixture
def error_response():
    """Create an error response for testing"""
    return {
        "success": False,
        "error": "An error occurred",
        "message": "Operation failed"
    }


@pytest.fixture
def timeout_response():
    """Create a timeout response for testing"""
    return {
        "success": False,
        "error": "Request timed out",
        "message": "Operation timed out"
    }


# Mock API fixtures
@pytest.fixture
def mock_edamam_response():
    """Create a mock Edamam API response"""
    return {
        "success": True,
        "source": "edamam",
        "data": {
            "food_name": "test food",
            "nutrition_per_100g": {
                "calories": 100,
                "protein": 10,
                "carbohydrates": 20,
                "fat": 5
            }
        }
    }


@pytest.fixture
def mock_open_food_facts_response():
    """Create a mock Open Food Facts API response"""
    return {
        "success": True,
        "source": "open_food_facts",
        "data": {
            "product_name": "test product",
            "nutrition_per_100g": {
                "calories": 150,
                "protein": 8,
                "carbohydrates": 15,
                "fat": 7
            }
        }
    }


@pytest.fixture
def mock_malaysian_food_db_response():
    """Create a mock Malaysian food database response"""
    return {
        "success": True,
        "source": "malaysian_food_db",
        "data": {
            "food_name": "nasi lemak",
            "local_name": "nasi lemak",
            "cultural_significance": "national dish",
            "nutrition_per_100g": {
                "calories": 163,
                "protein": 4.5,
                "carbohydrates": 23,
                "fat": 6.5,
                "fiber": 3
            }
        }
    }


# Test data generators
class TestDataGenerator:
    """Generator for various test data scenarios"""
    
    @staticmethod
    def generate_malaysian_meal_scenarios():
        """Generate various Malaysian meal scenarios for testing"""
        scenarios = []
        
        # Breakfast scenario
        scenarios.append({
            "name": "Malaysian Breakfast",
            "dishes": ["nasi lemak", "roti canai"],
            "expected_calories": 500,
            "expected_protein": 15,
            "meal_type": "breakfast"
        })
        
        # Lunch scenario
        scenarios.append({
            "name": "Malaysian Lunch",
            "dishes": ["char kway teow", "mee goreng"],
            "expected_calories": 600,
            "expected_protein": 20,
            "meal_type": "lunch"
        })
        
        # Dinner scenario
        scenarios.append({
            "name": "Malaysian Dinner",
            "dishes": ["rendang", "sayur"],
            "expected_calories": 550,
            "expected_protein": 25,
            "meal_type": "dinner"
        })
        
        # Snack scenario
        scenarios.append({
            "name": "Malaysian Snack",
            "dishes": ["kuih", "cendol"],
            "expected_calories": 300,
            "expected_protein": 5,
            "meal_type": "snack"
        })
        
        return scenarios
    
    @staticmethod
    def generate_error_scenarios():
        """Generate various error scenarios for testing"""
        scenarios = []
        
        # API error scenario
        scenarios.append({
            "name": "API Error",
            "error_type": "api_error",
            "expected_status_code": 500,
            "expected_error": "API service temporarily unavailable"
        })
        
        # Timeout scenario
        scenarios.append({
            "name": "Timeout Error",
            "error_type": "timeout",
            "expected_status_code": 408,
            "expected_error": "Request timed out"
        })
        
        # Invalid image scenario
        scenarios.append({
            "name": "Invalid Image",
            "error_type": "invalid_image",
            "expected_status_code": 400,
            "expected_error": "Invalid image file"
        })
        
        # Oversized image scenario
        scenarios.append({
            "name": "Oversized Image",
            "error_type": "oversized_image",
            "expected_status_code": 413,
            "expected_error": "File too large"
        })
        
        # Authentication error scenario
        scenarios.append({
            "name": "Authentication Error",
            "error_type": "auth_error",
            "expected_status_code": 401,
            "expected_error": "Authentication failed"
        })
        
        return scenarios