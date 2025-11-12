"""
API Contract Tests for Meal Scanner Endpoints
Tests for API contracts, request/response validation, and error handling
"""

import pytest
import asyncio
import io
import base64
import json
from unittest.mock import AsyncMock, patch, MagicMock
from datetime import datetime
from PIL import Image
from fastapi.testclient import TestClient
from fastapi import UploadFile

from main import app
from services.ai_ml.malaysian_meal_scanner import malaysian_meal_scanner
from services.core.image_service import ImageService


class TestMealScannerAPI:
    """API contract tests for meal scanner endpoints"""
    
    @pytest.fixture
    def client(self):
        """Create test client for FastAPI app"""
        return TestClient(app)
    
    @pytest.fixture
    def sample_image_data(self):
        """Create sample image data for testing"""
        image = Image.new('RGB', (300, 300), color='red')
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        return buffered.getvalue()
    
    @pytest.fixture
    def sample_upload_file(self, sample_image_data):
        """Create sample upload file for testing"""
        upload_file = MagicMock(spec=UploadFile)
        upload_file.filename = "test_meal.jpg"
        upload_file.content_type = "image/jpeg"
        upload_file.size = len(sample_image_data)
        upload_file.read = AsyncMock(return_value=sample_image_data)
        return upload_file
    
    @pytest.fixture
    def auth_headers(self):
        """Create authentication headers for testing"""
        # Mock JWT token
        return {"Authorization": "Bearer mock_token"}
    
    def test_scan_meal_endpoint_exists(self, client):
        """Test that scan-meal endpoint exists"""
        response = client.get("/api/food/scan-meal")
        # Should return 405 Method Not Allowed for GET request
        assert response.status_code == 405
    
    def test_scan_meal_endpoint_accepts_post(self, client):
        """Test that scan-meal endpoint accepts POST requests"""
        response = client.post("/api/food/scan-meal")
        # Should return 422 Unprocessable Entity for missing file
        assert response.status_code == 422
    
    def test_scan_meal_endpoint_requires_file(self, client):
        """Test that scan-meal endpoint requires file upload"""
        response = client.post("/api/food/scan-meal", data={})
        # Should return 422 Unprocessable Entity for missing file
        assert response.status_code == 422
    
    def test_scan_meal_endpoint_requires_authentication(self, client):
        """Test that scan-meal endpoint requires authentication"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to fail
            mock_auth.side_effect = Exception("Authentication failed")
            
            response = client.post("/api/food/scan-meal")
            # Should return 401 Unauthorized for missing authentication
            assert response.status_code == 401
    
    @pytest.mark.asyncio
    async def test_scan_meal_with_valid_image(self, client, sample_upload_file, auth_headers):
        """Test scan-meal endpoint with valid image"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_user.dietary_restrictions = ["halal"]
            mock_user.health_goals = ["weight_loss"]
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                    "success": True,
                    "meal_analysis": {
                        "identified_dishes": ["nasi lemak"],
                        "ingredients": ["rice", "coconut milk", "anchovies"],
                        "confidence_score": 0.9
                    },
                    "preparation_context": {
                        "identified_methods": ["steaming"],
                        "nutritional_impact": ["Preserves nutrients"]
                    },
                    "ingredient_insights": {
                        "local_ingredients": ["santan"],
                        "nutritional_highlights": ["Rich in medium-chain triglycerides"]
                    },
                    "seasonal_context": {
                        "current_season": "dry_season",
                        "abundant_ingredients": ["tropical fruits"]
                    },
                    "medical_safety": {
                        "allergen_warnings": [],
                        "high_sodium_foods": [],
                        "recommendations": ["Balance with vegetables"]
                    },
                    "practical_suggestions": [
                        "Portion control: Limit to 1 scoop rice",
                        "Balance with fresh ulam (local herbs)"
                    ]
                }
                mock_scanner.return_value = mock_scanner_instance
                
                # Create multipart form data
                files = {"file": ("test_meal.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {
                    "user_id": "test_user_123",
                    "notes": "Test meal scan",
                    "timestamp": datetime.now().isoformat()
                }
                
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                
                # Should return 200 OK for successful scan
                assert response.status_code == 200
                
                # Verify response structure
                response_data = response.json()
                assert "success" in response_data
                assert response_data["success"] is True
                assert "data" in response_data
                assert "message" in response_data
                
                # Verify meal analysis data
                meal_data = response_data["data"]
                assert "detected_foods" in meal_data
                assert "total_nutrition" in meal_data
                assert "health_analysis" in meal_data
                assert "health_insights" in meal_data
                assert "meal_context" in meal_data
                assert "enhancement_stats" in meal_data
                assert "practical_suggestions" in meal_data
                assert "medical_safety" in meal_data
                assert "cultural_insights" in meal_data
                assert "seasonal_insights" in meal_data
    
    @pytest.mark.asyncio
    async def test_scan_meal_with_invalid_image_format(self, client, auth_headers):
        """Test scan-meal endpoint with invalid image format"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            # Create invalid image file (text file)
            files = {"file": ("test_file.txt", b"not an image", "text/plain")}
            data = {"user_id": "test_user_123"}
            
            response = client.post(
                "/api/food/scan-meal",
                files=files,
                data=data,
                headers=auth_headers
            )
            
            # Should return 400 Bad Request for invalid image format
            assert response.status_code == 400
            assert "Invalid file type" in response.json()["detail"]
    
    @pytest.mark.asyncio
    async def test_scan_meal_with_oversized_image(self, client, auth_headers):
        """Test scan-meal endpoint with oversized image"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            # Create oversized image file (15MB)
            oversized_data = b"x" * (15 * 1024 * 1024)  # 15MB
            files = {"file": ("oversized_image.jpg", oversized_data, "image/jpeg")}
            data = {"user_id": "test_user_123"}
            
            response = client.post(
                "/api/food/scan-meal",
                files=files,
                data=data,
                headers=auth_headers
            )
            
            # Should return 413 Payload Too Large for oversized image
            assert response.status_code == 413
            assert "File too large" in response.json()["detail"]
    
    @pytest.mark.asyncio
    async def test_scan_meal_with_ai_service_error(self, client, sample_upload_file, auth_headers):
        """Test scan-meal endpoint with AI service error"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner to fail
                mock_scanner_instance = AsyncMock()
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                    "success": False,
                    "error": "AI service temporarily unavailable"
                }
                mock_scanner.return_value = mock_scanner_instance
                
                files = {"file": ("test_meal.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {"user_id": "test_user_123"}
                
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                
                # Should return 500 Internal Server Error for AI service failure
                assert response.status_code == 500
                assert "error" in response.json()
    
    @pytest.mark.asyncio
    async def test_scan_meal_with_ai_service_timeout(self, client, sample_upload_file, auth_headers):
        """Test scan-meal endpoint with AI service timeout"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner to timeout
                mock_scanner_instance = AsyncMock()
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.side_effect = asyncio.TimeoutError("AI analysis timed out")
                mock_scanner.return_value = mock_scanner_instance
                
                files = {"file": ("test_meal.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {"user_id": "test_user_123"}
                
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                
                # Should return 408 Request Timeout for AI service timeout
                assert response.status_code == 408
                assert "timed out" in response.json()["detail"].lower()
    
    @pytest.mark.asyncio
    async def test_scan_meal_with_optional_parameters(self, client, sample_upload_file, auth_headers):
        """Test scan-meal endpoint with optional parameters"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_user.dietary_restrictions = ["halal", "vegetarian"]
            mock_user.health_goals = ["weight_loss", "muscle_gain"]
            mock_user.spice_tolerance = "medium"
            mock_user.cultural_preferences = "malaysian"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                    "success": True,
                    "meal_analysis": {
                        "identified_dishes": ["vegetable curry"],
                        "ingredients": ["vegetables", "coconut milk", "spices"],
                        "confidence_score": 0.85
                    }
                }
                mock_scanner.return_value = mock_scanner_instance
                
                # Create multipart form data with optional parameters
                files = {"file": ("test_meal.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {
                    "user_id": "test_user_123",
                    "notes": "Test meal with dietary restrictions",
                    "timestamp": datetime.now().isoformat()
                }
                
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                
                # Should return 200 OK for successful scan
                assert response.status_code == 200
                
                # Verify response structure
                response_data = response.json()
                assert "success" in response_data
                assert response_data["success"] is True
                assert "data" in response_data
                
                # Verify that user context was passed correctly
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.assert_called_once()
                call_args = mock_scanner_instance.scan_malaysian_meal_with_medical_safety.call_args[1]
                
                # Check user context
                user_context = call_args["user_context"]
                assert user_context["user_id"] == "test_user_123"
                assert user_context["notes"] == "Test meal with dietary restrictions"
                assert "timestamp" in user_context
    
    @pytest.mark.asyncio
    async def test_scan_meal_response_format(self, client, sample_upload_file, auth_headers):
        """Test scan-meal endpoint response format"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                    "success": True,
                    "meal_analysis": {
                        "identified_dishes": ["nasi lemak"],
                        "ingredients": ["rice", "coconut milk", "anchovies"],
                        "confidence_score": 0.9
                    },
                    "preparation_context": {
                        "identified_methods": ["steaming"],
                        "nutritional_impact": ["Preserves nutrients"]
                    },
                    "ingredient_insights": {
                        "local_ingredients": ["santan"],
                        "nutritional_highlights": ["Rich in medium-chain triglycerides"]
                    },
                    "seasonal_context": {
                        "current_season": "dry_season",
                        "abundant_ingredients": ["tropical fruits"]
                    },
                    "medical_safety": {
                        "allergen_warnings": [],
                        "high_sodium_foods": [],
                        "recommendations": ["Balance with vegetables"]
                    },
                    "practical_suggestions": [
                        "Portion control: Limit to 1 scoop rice",
                        "Balance with fresh ulam (local herbs)"
                    ]
                }
                mock_scanner.return_value = mock_scanner_instance
                
                files = {"file": ("test_meal.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {"user_id": "test_user_123"}
                
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                
                # Should return 200 OK for successful scan
                assert response.status_code == 200
                
                # Verify response format
                response_data = response.json()
                assert "success" in response_data
                assert response_data["success"] is True
                assert "data" in response_data
                assert "message" in response_data
                
                # Verify response data structure
                meal_data = response_data["data"]
                
                # Check detected foods
                assert "detected_foods" in meal_data
                assert isinstance(meal_data["detected_foods"], list)
                assert len(meal_data["detected_foods"]) > 0
                
                # Check first detected food
                first_food = meal_data["detected_foods"][0]
                assert "name" in first_food
                assert "name_malay" in first_food
                assert "is_malaysian_food" in first_food
                assert "confidence" in first_food
                assert "enhanced" in first_food
                assert "source" in first_food
                assert "category" in first_food
                assert "spice_level" in first_food
                assert "halal" in first_food
                assert "nutrition" in first_food
                assert "allergens" in first_food
                assert "dietary_tags" in first_food
                assert "estimated_portion_grams" in first_food
                
                # Check total nutrition
                assert "total_nutrition" in meal_data
                total_nutrition = meal_data["total_nutrition"]
                assert "calories" in total_nutrition
                assert "protein" in total_nutrition
                assert "carbohydrates" in total_nutrition
                assert "fat" in total_nutrition
                assert "fiber" in total_nutrition
                assert "sugar" in total_nutrition
                assert "sodium" in total_nutrition
                
                # Check health analysis
                assert "health_analysis" in meal_data
                health_analysis = meal_data["health_analysis"]
                assert "health_score" in health_analysis
                assert "calorie_rating" in health_analysis
                assert "protein_rating" in health_analysis
                assert "fiber_rating" in health_analysis
                assert "balanced_meal" in health_analysis
                
                # Check health insights
                assert "health_insights" in meal_data
                health_insights = meal_data["health_insights"]
                assert "strengths" in health_insights
                assert "concerns" in health_insights
                assert "recommendations" in health_insights
                
                # Check meal context
                assert "meal_context" in meal_data
                meal_context = meal_data["meal_context"]
                assert "meal_type" in meal_context
                assert "auto_detected" in meal_context
                assert "timestamp" in meal_context
                assert "cultural_context" in meal_context
                assert "seasonal_context" in meal_context
                assert "malaysian_context" in meal_context
                
                # Check enhancement stats
                assert "enhancement_stats" in meal_data
                enhancement_stats = meal_data["enhancement_stats"]
                assert "total_foods" in enhancement_stats
                assert "enhanced_foods" in enhancement_stats
                assert "malaysian_foods" in enhancement_stats
                assert "data_sources" in enhancement_stats
                
                # Check practical suggestions
                assert "practical_suggestions" in meal_data
                practical_suggestions = meal_data["practical_suggestions"]
                assert isinstance(practical_suggestions, list)
                assert len(practical_suggestions) > 0
                
                # Check medical safety
                assert "medical_safety" in meal_data
                medical_safety = meal_data["medical_safety"]
                assert "allergen_warnings" in medical_safety
                assert "high_sodium_foods" in medical_safety
                assert "high_sugar_foods" in medical_safety
                assert "high_fat_foods" in medical_safety
                assert "spice_level_warnings" in medical_safety
                assert "dietary_restriction_conflicts" in medical_safety
                assert "medical_considerations" in medical_safety
                
                # Check cultural insights
                assert "cultural_insights" in meal_data
                cultural_insights = meal_data["cultural_insights"]
                assert "identified_methods" in cultural_insights
                assert "nutritional_impact" in cultural_insights
                
                # Check seasonal insights
                assert "seasonal_insights" in meal_data
                seasonal_insights = meal_data["seasonal_insights"]
                assert "current_season" in seasonal_insights
                assert "abundant_ingredients" in seasonal_insights
                assert "nutritional_considerations" in seasonal_insights
    
    @pytest.mark.asyncio
    async def test_scan_meal_error_response_format(self, client, auth_headers):
        """Test scan-meal endpoint error response format"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner to fail
                mock_scanner_instance = AsyncMock()
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                    "success": False,
                    "error": "AI service temporarily unavailable"
                }
                mock_scanner.return_value = mock_scanner_instance
                
                files = {"file": ("test_meal.jpg", b"fake image data", "image/jpeg")}
                data = {"user_id": "test_user_123"}
                
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                
                # Should return 500 Internal Server Error for AI service failure
                assert response.status_code == 500
                
                # Verify error response format
                response_data = response.json()
                assert "success" in response_data
                assert response_data["success"] is False
                assert "error" in response_data
                assert "message" in response_data
    
    @pytest.mark.asyncio
    async def test_scan_meal_concurrent_requests(self, client, sample_upload_file, auth_headers):
        """Test scan-meal endpoint with concurrent requests"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                    "success": True,
                    "meal_analysis": {
                        "identified_dishes": ["nasi lemak"],
                        "confidence_score": 0.9
                    }
                }
                mock_scanner.return_value = mock_scanner_instance
                
                # Create concurrent requests
                tasks = []
                for i in range(3):  # Create 3 concurrent requests
                    files = {"file": (f"test_meal_{i}.jpg", sample_upload_file.read(), "image/jpeg")}
                    data = {"user_id": f"test_user_{i}"}
                    
                    task = asyncio.create_task(
                        client.post_async(
                            "/api/food/scan-meal",
                            files=files,
                            data=data,
                            headers=auth_headers
                        )
                    )
                    tasks.append(task)
                
                # Wait for all tasks to complete
                responses = await asyncio.gather(*tasks)
                
                # Verify all requests completed successfully
                for response in responses:
                    assert response.status_code == 200
                    response_data = response.json()
                    assert response_data["success"] is True
                    assert "data" in response_data
    
    @pytest.mark.asyncio
    async def test_scan_meal_response_time(self, client, sample_upload_file, auth_headers):
        """Test scan-meal endpoint response time"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner with delay
                mock_scanner_instance = AsyncMock()
                
                async def delayed_scan(*args, **kwargs):
                    # Simulate 2 second processing time
                    await asyncio.sleep(2)
                    return {
                        "success": True,
                        "meal_analysis": {
                            "identified_dishes": ["nasi lemak"],
                            "confidence_score": 0.9
                        }
                    }
                
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.side_effect = delayed_scan
                mock_scanner.return_value = mock_scanner_instance
                
                files = {"file": ("test_meal.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {"user_id": "test_user_123"}
                
                # Measure response time
                start_time = datetime.now()
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                end_time = datetime.now()
                
                # Should return 200 OK for successful scan
                assert response.status_code == 200
                
                # Verify response time is reasonable (should be at least 2 seconds due to mock delay)
                response_time = (end_time - start_time).total_seconds()
                assert response_time >= 2.0
    
    @pytest.mark.asyncio
    async def test_scan_meal_with_malaysian_dishes(self, client, sample_upload_file, auth_headers):
        """Test scan-meal endpoint with Malaysian dishes"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_user.dietary_restrictions = ["halal"]
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                    "success": True,
                    "meal_analysis": {
                        "identified_dishes": ["nasi lemak", "char kway teow", "laksa"],
                        "ingredients": ["rice", "noodles", "coconut milk", "shrimp"],
                        "confidence_score": 0.95
                    },
                    "preparation_context": {
                        "identified_methods": ["steaming", "wok hei", "santan_based"],
                        "nutritional_impact": ["Preserves nutrients", "Adds smoky flavor", "Rich in healthy fats"]
                    },
                    "ingredient_insights": {
                        "local_ingredients": ["santan", "belacan", "lemongrass"],
                        "nutritional_highlights": [
                            "Rich in medium-chain triglycerides",
                            "High in vitamin C",
                            "Anti-inflammatory properties"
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
                                "associated_foods": ["laksa"],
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
                        "spice_level_warnings": [
                            {
                                "dish": "laksa",
                                "warning": "Very spicy - may cause digestive discomfort"
                            }
                        ],
                        "dietary_restriction_conflicts": [],
                        "medical_considerations": [
                            "This analysis is for nutritional information only",
                            "Consult healthcare professional for medical concerns"
                        ]
                    },
                    "practical_suggestions": [
                        "Nasi Lemak portion control: Limit to 1 scoop rice with moderate sambal",
                        "Char Kway Teow portion control: Request less oil and more vegetables",
                        "Laksa portion control: Choose clear soup over creamy for lower calories",
                        "Balance rich Malaysian dishes with vegetables and fruits"
                    ]
                }
                mock_scanner.return_value = mock_scanner_instance
                
                files = {"file": ("malaysian_meal.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {"user_id": "test_user_123"}
                
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                
                # Should return 200 OK for successful scan
                assert response.status_code == 200
                
                # Verify response structure
                response_data = response.json()
                assert "success" in response_data
                assert response_data["success"] is True
                assert "data" in response_data
                
                # Verify Malaysian dishes were detected
                meal_data = response_data["data"]
                detected_foods = meal_data["detected_foods"]
                
                # Check for Malaysian dishes
                malaysian_dishes = ["nasi lemak", "char kway teow", "laksa"]
                detected_dish_names = [food["name"] for food in detected_foods]
                
                for dish in malaysian_dishes:
                    assert dish in detected_dish_names
                
                # Verify Malaysian food indicators
                for food in detected_foods:
                    assert food["is_malaysian_food"] is True
                    assert food["halal"] is True
                
                # Verify Malaysian context
                assert meal_data["meal_context"]["malaysian_context"] is True
                
                # Verify cultural insights
                cultural_insights = meal_data["cultural_insights"]
                assert "wok hei" in cultural_insights["identified_methods"]
                assert "santan_based" in cultural_insights["identified_methods"]
                
                # Verify ingredient insights
                ingredient_insights = meal_data["ingredient_insights"]
                assert "santan" in ingredient_insights["local_ingredients"]
                assert "belacan" in ingredient_insights["local_ingredients"]
                
                # Verify medical safety
                medical_safety = meal_data["medical_safety"]
                shellfish_warnings = [w for w in medical_safety["allergen_warnings"] if w["allergen"] == "shellfish"]
                assert len(shellfish_warnings) > 0
                
                # Verify practical suggestions
                practical_suggestions = meal_data["practical_suggestions"]
                suggestions_text = " ".join(practical_suggestions)
                assert "portion control" in suggestions_text.lower()
                assert "nasi lemak" in suggestions_text.lower()
                assert "char kway teow" in suggestions_text.lower()
                assert "laksa" in suggestions_text.lower()


if __name__ == "__main__":
    pytest.main([__file__])