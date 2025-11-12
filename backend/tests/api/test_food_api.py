"""
Food API tests using FastAPI TestClient
Tests for food scanning and analysis endpoints
"""

import pytest
import io
import base64
import json
import asyncio
from unittest.mock import AsyncMock, patch, MagicMock
from PIL import Image
from fastapi.testclient import TestClient
from fastapi import UploadFile


class TestFoodAPI:
    """Test food scanning and analysis endpoints"""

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
        # This would typically use a real token from a test user
        return {"Authorization": "Bearer test_token"}

    @patch('routers.food.malaysian_meal_scanner')
    def test_scan_meal_success(self, mock_scanner, client, sample_image_data):
        """Test successful meal scanning"""
        # Mock the scanner response
        mock_response = {
            "detected_foods": [
                {
                    "name": "Nasi Lemak",
                    "malay_name": "Nasi Lemak",
                    "is_malaysian": True,
                    "confidence": 0.95,
                    "category": "Main Dish",
                    "spice_level": "Medium",
                    "is_halal": True,
                    "estimated_nutrition": {
                        "calories": 300,
                        "protein": 10,
                        "carbs": 40,
                        "fat": 12
                    },
                    "allergens": ["Dairy"],
                    "dietary_tags": ["Halal"],
                    "portion_size": "1 serving"
                }
            ],
            "total_nutrition": {
                "calories": 300,
                "protein": 10,
                "carbs": 40,
                "fat": 12
            },
            "health_analysis": {
                "health_score": 75,
                "calorie_rating": "Moderate",
                "protein_rating": "Good",
                "fiber_rating": "Low",
                "is_balanced": False
            },
            "meal_context": {
                "meal_type": "Breakfast",
                "cultural_context": "Traditional Malaysian breakfast"
            },
            "health_insights": {
                "strengths": ["Good protein source"],
                "concerns": ["High in saturated fat"],
                "recommendations": ["Add more vegetables"],
                "malaysian_food_suggestions": ["Add ulam for fiber"]
            }
        }
        
        mock_scanner.scan_malaysian_meal_with_medical_safety.return_value = mock_response
        
        # Create a test image file
        image_file = io.BytesIO(sample_image_data)
        
        # Make the request
        response = client.post(
            "/food/scan-meal",
            files={"image": ("test.jpg", image_file, "image/jpeg")},
            headers=self.auth_headers
        )
        
        # Assert the response
        assert response.status_code == 200
        data = response.json()
        assert "detected_foods" in data
        assert "total_nutrition" in data
        assert "health_analysis" in data
        assert len(data["detected_foods"]) > 0
        assert data["detected_foods"][0]["name"] == "Nasi Lemak"

    def test_scan_meal_no_image(self, client, auth_headers):
        """Test meal scanning without providing an image"""
        response = client.post(
            "/food/scan-meal",
            headers=auth_headers
        )
        
        assert response.status_code == 422  # Validation error

    def test_scan_meal_invalid_image_format(self, client, auth_headers):
        """Test meal scanning with invalid image format"""
        # Create a text file instead of an image
        text_file = io.BytesIO(b"This is not an image")
        
        response = client.post(
            "/food/scan-meal",
            files={"image": ("test.txt", text_file, "text/plain")},
            headers=auth_headers
        )
        
        assert response.status_code == 400
        assert "Invalid image format" in response.json()["detail"]

    @patch('routers.food.malaysian_meal_scanner')
    def test_scan_meal_scanner_error(self, mock_scanner, client, sample_image_data):
        """Test meal scanning when scanner raises an error"""
        # Mock the scanner to raise an exception
        mock_scanner.scan_malaysian_meal_with_medical_safety.side_effect = Exception(
            "AI service unavailable"
        )
        
        # Create a test image file
        image_file = io.BytesIO(sample_image_data)
        
        # Make the request
        response = client.post(
            "/food/scan-meal",
            files={"image": ("test.jpg", image_file, "image/jpeg")},
            headers=self.auth_headers
        )
        
        # Assert the response
        assert response.status_code == 500
        assert "Error analyzing meal" in response.json()["detail"]

    @patch('routers.food.malaysian_meal_scanner')
    def test_scan_meal_timeout(self, mock_scanner, client, sample_image_data):
        """Test meal scanning when scanner times out"""
        # Mock the scanner to raise a timeout exception
        mock_scanner.scan_malaysian_meal_with_medical_safety.side_effect = asyncio.TimeoutError(
            "AI service timeout"
        )
        
        # Create a test image file
        image_file = io.BytesIO(sample_image_data)
        
        # Make the request
        response = client.post(
            "/food/scan-meal",
            files={"image": ("test.jpg", image_file, "image/jpeg")},
            headers=self.auth_headers
        )
        
        # Assert the response
        assert response.status_code == 408
        assert "timeout" in response.json()["detail"].lower()

    def test_scan_meal_unauthorized(self, client, sample_image_data):
        """Test meal scanning without authentication"""
        # Create a test image file
        image_file = io.BytesIO(sample_image_data)
        
        # Make the request without auth headers
        response = client.post(
            "/food/scan-meal",
            files={"image": ("test.jpg", image_file, "image/jpeg")}
        )
        
        # Assert the response
        assert response.status_code == 401  # Unauthorized

    @patch('routers.food.malaysian_meal_scanner')
    def test_scan_meal_large_image(self, mock_scanner, client):
        """Test meal scanning with a large image file"""
        # Mock the scanner response
        mock_response = {
            "detected_foods": [],
            "total_nutrition": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0},
            "health_analysis": {"health_score": 0},
            "meal_context": {},
            "health_insights": {}
        }
        mock_scanner.scan_malaysian_meal_with_medical_safety.return_value = mock_response
        
        # Create a large image file (5MB)
        large_image = Image.new('RGB', (2000, 2000), color='blue')
        buffered = io.BytesIO()
        large_image.save(buffered, format="JPEG", quality=95)
        large_image_data = buffered.getvalue()
        
        # Create a test image file
        image_file = io.BytesIO(large_image_data)
        
        # Make the request
        response = client.post(
            "/food/scan-meal",
            files={"image": ("large.jpg", image_file, "image/jpeg")},
            headers=self.auth_headers
        )
        
        # Assert the response
        assert response.status_code == 200
        data = response.json()
        assert "detected_foods" in data
