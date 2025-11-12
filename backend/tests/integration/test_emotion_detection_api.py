import pytest
import asyncio
import io
import base64
from unittest.mock import patch, AsyncMock
from PIL import Image
from fastapi.testclient import TestClient
from fastapi import status

from main import app
from services.ai_ml.emotion_detection.service import EmotionDetectionService


@pytest.fixture
def client():
    """Create a test client for the FastAPI app"""
    return TestClient(app)


@pytest.fixture
def sample_image_bytes():
    """Create a sample image for testing"""
    # Create a simple RGB image
    img = Image.new('RGB', (100, 100), color='red')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)
    return img_bytes.getvalue()


@pytest.fixture
def sample_base64_image(sample_image_bytes):
    """Create a base64 encoded sample image"""
    return base64.b64encode(sample_image_bytes).decode('utf-8')


@pytest.fixture
def mock_emotion_result():
    """Mock result from emotion detection service"""
    return {
        "emotion": "happy",
        "confidence": 0.85,
        "method": "DeepFaceAnalyzer",
        "recommendations": [
            "Continue engaging in activities that bring you joy",
            "Share your positive mood with others"
        ],
        "all_emotions": {
            "happy": 0.85,
            "neutral": 0.10,
            "sad": 0.05
        }
    }


class TestEmotionDetectionAPI:
    """Test cases for emotion detection API endpoints"""

    def test_analyze_emotion_endpoint_success(self, client, sample_image_bytes, mock_emotion_result):
        """Test successful emotion analysis via API"""
        with patch.object(EmotionDetectionService, 'analyze_emotion', return_value=mock_emotion_result):
            response = client.post(
                "/api/emotion/analyze",
                files={"image": ("test.jpg", sample_image_bytes, "image/jpeg")}
            )
            
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["success"] is True
            assert "data" in data
            assert data["data"]["emotion"] == "happy"
            assert data["data"]["confidence"] == 0.85

    def test_analyze_emotion_endpoint_with_metadata(self, client, sample_image_bytes, mock_emotion_result):
        """Test emotion analysis with metadata via API"""
        metadata = {"user_id": "123", "timestamp": "2023-01-01T00:00:00Z"}
        
        with patch.object(EmotionDetectionService, 'analyze_emotion', return_value=mock_emotion_result):
            response = client.post(
                "/api/emotion/analyze",
                files={"image": ("test.jpg", sample_image_bytes, "image/jpeg")},
                data={"metadata": str(metadata)}
            )
            
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["success"] is True
            assert "data" in data

    def test_analyze_emotion_endpoint_no_image(self, client):
        """Test emotion analysis endpoint with no image"""
        response = client.post("/api/emotion/analyze")
        
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_analyze_emotion_endpoint_invalid_image(self, client):
        """Test emotion analysis endpoint with invalid image"""
        response = client.post(
            "/api/emotion/analyze",
            files={"image": ("test.txt", b"not an image", "text/plain")}
        )
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        data = response.json()
        assert data["success"] is False
        assert "error" in data

    def test_analyze_emotion_endpoint_service_error(self, client, sample_image_bytes):
        """Test emotion analysis endpoint when service raises an error"""
        with patch.object(EmotionDetectionService, 'analyze_emotion', side_effect=Exception("Service error")):
            response = client.post(
                "/api/emotion/analyze",
                files={"image": ("test.jpg", sample_image_bytes, "image/jpeg")}
            )
            
            assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
            data = response.json()
            assert data["success"] is False
            assert "error" in data

    def test_get_emotion_recommendations_endpoint(self, client):
        """Test getting emotion recommendations via API"""
        response = client.get("/api/emotion/recommendations/happy")
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["success"] is True
        assert "data" in data
        assert "recommendations" in data["data"]
        assert isinstance(data["data"]["recommendations"], list)
        assert len(data["data"]["recommendations"]) > 0

    def test_get_emotion_recommendations_endpoint_unknown_emotion(self, client):
        """Test getting recommendations for unknown emotion"""
        response = client.get("/api/emotion/recommendations/unknown_emotion")
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["success"] is True
        assert "data" in data
        assert "recommendations" in data["data"]
        # Should return general recommendations for unknown emotions

    def test_get_emotion_service_status_endpoint(self, client):
        """Test getting emotion service status via API"""
        with patch.object(EmotionDetectionService, 'get_service_status', return_value={
            "service": "EmotionDetectionService",
            "status": "healthy",
            "available_analyzers": ["DeepFaceAnalyzer", "CustomModelAnalyzer", "FallbackAnalyzer"]
        }):
            response = client.get("/api/emotion/status")
            
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["success"] is True
            assert "data" in data
            assert data["data"]["service"] == "EmotionDetectionService"
            assert data["data"]["status"] == "healthy"
            assert "available_analyzers" in data["data"]

    def test_test_emotion_analyzers_endpoint(self, client, sample_image_bytes):
        """Test testing emotion analyzers via API"""
        mock_test_results = {
            "summary": {
                "total_analyzers": 3,
                "successful": 2,
                "failed": 1
            },
            "results": {
                "DeepFaceAnalyzer": {
                    "status": "success",
                    "emotion": "happy",
                    "confidence": 0.85,
                    "processing_time_ms": 150
                },
                "CustomModelAnalyzer": {
                    "status": "success",
                    "emotion": "happy",
                    "confidence": 0.80,
                    "processing_time_ms": 120
                },
                "FallbackAnalyzer": {
                    "status": "failed",
                    "error": "Test error"
                }
            }
        }
        
        with patch.object(EmotionDetectionService, 'test_analyzers', return_value=mock_test_results):
            response = client.post(
                "/api/emotion/test",
                files={"image": ("test.jpg", sample_image_bytes, "image/jpeg")}
            )
            
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["success"] is True
            assert "data" in data
            assert "summary" in data["data"]
            assert "results" in data["data"]
            assert data["data"]["summary"]["total_analyzers"] == 3
            assert data["data"]["summary"]["successful"] == 2
            assert data["data"]["summary"]["failed"] == 1

    def test_test_emotion_analyzers_endpoint_no_image(self, client):
        """Test testing emotion analyzers endpoint with no image"""
        response = client.post("/api/emotion/test")
        
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_test_emotion_analyzers_endpoint_service_error(self, client, sample_image_bytes):
        """Test testing emotion analyzers endpoint when service raises an error"""
        with patch.object(EmotionDetectionService, 'test_analyzers', side_effect=Exception("Service error")):
            response = client.post(
                "/api/emotion/test",
                files={"image": ("test.jpg", sample_image_bytes, "image/jpeg")}
            )
            
            assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
            data = response.json()
            assert data["success"] is False
            assert "error" in data

    def test_analyze_emotion_from_base64_endpoint(self, client, sample_base64_image, mock_emotion_result):
        """Test emotion analysis from base64 image via API"""
        with patch.object(EmotionDetectionService, 'analyze_emotion', return_value=mock_emotion_result):
            response = client.post(
                "/api/emotion/analyze/base64",
                json={"image_data": sample_base64_image}
            )
            
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["success"] is True
            assert "data" in data
            assert data["data"]["emotion"] == "happy"
            assert data["data"]["confidence"] == 0.85

    def test_analyze_emotion_from_base64_endpoint_no_data(self, client):
        """Test emotion analysis from base64 with no image data"""
        response = client.post("/api/emotion/analyze/base64", json={})
        
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_analyze_emotion_from_base64_endpoint_invalid_data(self, client):
        """Test emotion analysis from base64 with invalid image data"""
        response = client.post(
            "/api/emotion/analyze/base64",
            json={"image_data": "invalid_base64_data"}
        )
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        data = response.json()
        assert data["success"] is False
        assert "error" in data

    def test_analyze_emotion_from_base64_endpoint_with_metadata(self, client, sample_base64_image, mock_emotion_result):
        """Test emotion analysis from base64 with metadata via API"""
        metadata = {"user_id": "123", "timestamp": "2023-01-01T00:00:00Z"}
        
        with patch.object(EmotionDetectionService, 'analyze_emotion', return_value=mock_emotion_result):
            response = client.post(
                "/api/emotion/analyze/base64",
                json={
                    "image_data": sample_base64_image,
                    "metadata": metadata
                }
            )
            
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert data["success"] is True
            assert "data" in data
            assert data["data"]["emotion"] == "happy"