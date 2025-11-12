import pytest
from fastapi.testclient import TestClient
from backend.main import app
import base64
import os
import io
from PIL import Image
import json
from unittest.mock import patch


class TestEmotionDetectionAPI:
    """Test emotion detection endpoints"""

    @pytest.fixture
    def sample_image_data(self):
        """Create a sample image for testing"""
        # Create a simple test image
        image = Image.new('RGB', (100, 100), color='red')
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        return buffered.getvalue()

    @pytest.fixture
    def sample_image_base64(self, sample_image_data):
        """Convert sample image to base64"""
        return base64.b64encode(sample_image_data).decode('utf-8')

    def test_emotion_analysis_success(self, client, sample_image_base64):
        """Test successful emotion analysis"""
        response = client.post(
            "/emotion/analyze",
            json={"image_b64": sample_image_base64}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "emotion" in data
        assert "confidence" in data
        assert "all_emotions" in data
        assert isinstance(data["all_emotions"], dict)
        assert data["emotion"] is not None
        assert isinstance(data["confidence"], (int, float))
        assert 0 <= data["confidence"] <= 1

    def test_emotion_analysis_no_image(self, client):
        """Test emotion analysis without image"""
        response = client.post(
            "/emotion/analyze",
            json={}
        )
        
        assert response.status_code == 422  # Validation error

    def test_emotion_analysis_invalid_base64(self, client):
        """Test emotion analysis with invalid base64"""
        response = client.post(
            "/emotion/analyze",
            json={"image_b64": "invalid_base64_string"}
        )
        
        assert response.status_code == 400
        assert "error" in response.json().lower()

    def test_emotion_analysis_empty_image(self, client):
        """Test emotion analysis with empty image"""
        response = client.post(
            "/emotion/analyze",
            json={"image_b64": ""}
        )
        
        assert response.status_code == 422  # Validation error

    @patch('routers.emotion.emotion_detector')
    def test_emotion_analysis_service_error(self, mock_detector, client, sample_image_base64):
        """Test emotion analysis when service raises an error"""
        # Mock the detector to raise an exception
        mock_detector.analyze_emotion.side_effect = Exception("Service unavailable")
        
        response = client.post(
            "/emotion/analyze",
            json={"image_b64": sample_image_base64}
        )
        
        assert response.status_code == 500
        assert "error" in response.json().lower()

    @patch('routers.emotion.emotion_detector')
    def test_emotion_analysis_timeout(self, mock_detector, client, sample_image_base64):
        """Test emotion analysis when service times out"""
        # Mock the detector to raise a timeout exception
        import asyncio
        mock_detector.analyze_emotion.side_effect = asyncio.TimeoutError("Service timeout")
        
        response = client.post(
            "/emotion/analyze",
            json={"image_b64": sample_image_base64}
        )
        
        assert response.status_code == 408
        assert "timeout" in response.json()["detail"].lower()

    def test_emotion_analysis_large_image(self, client):
        """Test emotion analysis with a large image"""
        # Create a large image (5MB)
        large_image = Image.new('RGB', (2000, 2000), color='blue')
        buffered = io.BytesIO()
        large_image.save(buffered, format="JPEG", quality=95)
        large_image_data = buffered.getvalue()
        large_image_b64 = base64.b64encode(large_image_data).decode('utf-8')
        
        response = client.post(
            "/emotion/analyze",
            json={"image_b64": large_image_b64}
        )
        
        # Should either succeed or fail with a specific error about size
        assert response.status_code in [200, 400, 413]
        
        if response.status_code == 200:
            data = response.json()
            assert "emotion" in data

    def test_emotion_analysis_different_formats(self, client):
        """Test emotion analysis with different image formats"""
        formats = ["JPEG", "PNG", "BMP"]
        
        for fmt in formats:
            # Create a test image in the specified format
            image = Image.new('RGB', (100, 100), color='green')
            buffered = io.BytesIO()
            image.save(buffered, format=fmt)
            image_data = buffered.getvalue()
            image_b64 = base64.b64encode(image_data).decode('utf-8')
            
            response = client.post(
                "/emotion/analyze",
                json={"image_b64": image_b64}
            )
            
            # Should either succeed or fail with a specific error about format
            assert response.status_code in [200, 400]
            
            if response.status_code == 200:
                data = response.json()
                assert "emotion" in data

    def test_emotion_analysis_with_metadata(self, client, sample_image_base64):
        """Test emotion analysis with additional metadata"""
        response = client.post(
            "/emotion/analyze",
            json={
                "image_b64": sample_image_base64,
                "user_id": "test_user",
                "timestamp": "2023-01-01T00:00:00Z"
            }
        )
        
        # Should either succeed or ignore extra fields
        assert response.status_code in [200, 422]
        
        if response.status_code == 200:
            data = response.json()
            assert "emotion" in data

