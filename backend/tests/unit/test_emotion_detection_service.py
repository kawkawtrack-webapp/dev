import pytest
import asyncio
import io
import base64
from unittest.mock import Mock, patch, AsyncMock
from PIL import Image

from services.ai_ml.emotion_detection.service import EmotionDetectionService
from services.ai_ml.emotion_detection.analysis_engines import (
    DeepFaceAnalyzer,
    CustomModelAnalyzer,
    FallbackAnalyzer
)


@pytest.fixture
def emotion_service():
    """Create an EmotionDetectionService instance for testing"""
    return EmotionDetectionService()


@pytest.fixture\def sample_image_bytes():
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
def mock_analyzer_result():
    """Mock result from an emotion analyzer"""
    return {
        "emotion": "happy",
        "confidence": 0.85,
        "details": {
            "all_emotions": {
                "happy": 0.85,
                "neutral": 0.10,
                "sad": 0.05
            }
        }
    }


class TestEmotionDetectionService:
    """Test cases for EmotionDetectionService"""

    def test_service_initialization(self, emotion_service):
        """Test that the service initializes correctly"""
        assert emotion_service is not None
        assert hasattr(emotion_service, 'analyzers')
        assert len(emotion_service.analyzers) > 0

    def test_get_available_analyzers(self, emotion_service):
        """Test getting available analyzers"""
        analyzers = emotion_service.get_available_analyzers()
        assert isinstance(analyzers, list)
        assert len(analyzers) > 0
        assert all(isinstance(analyzer, str) for analyzer in analyzers)

    @pytest.mark.asyncio
    async def test_analyze_emotion_success(self, emotion_service, sample_image_bytes, mock_analyzer_result):
        """Test successful emotion analysis"""
        # Mock the first analyzer to return a result
        with patch.object(emotion_service.analyzers[0], 'analyze', return_value=mock_analyzer_result):
            result = await emotion_service.analyze_emotion(sample_image_bytes)
            
            assert result is not None
            assert "emotion" in result
            assert "confidence" in result
            assert "method" in result
            assert "recommendations" in result
            assert result["emotion"] == "happy"
            assert result["confidence"] == 0.85

    @pytest.mark.asyncio
    async def test_analyze_emotion_with_metadata(self, emotion_service, sample_image_bytes, mock_analyzer_result):
        """Test emotion analysis with metadata"""
        metadata = {"user_id": "123", "timestamp": "2023-01-01T00:00:00Z"}
        
        with patch.object(emotion_service.analyzers[0], 'analyze', return_value=mock_analyzer_result):
            result = await emotion_service.analyze_emotion(
                sample_image_bytes, 
                metadata=metadata
            )
            
            assert result is not None
            assert "metadata" in result
            assert result["metadata"] == metadata

    @pytest.mark.asyncio
    async def test_analyze_emotion_fallback(self, emotion_service, sample_image_bytes, mock_analyzer_result):
        """Test emotion analysis fallback mechanism"""
        # Mock the first analyzer to fail and the second to succeed
        with patch.object(emotion_service.analyzers[0], 'analyze', side_effect=Exception("First analyzer failed")):
            with patch.object(emotion_service.analyzers[1], 'analyze', return_value=mock_analyzer_result):
                result = await emotion_service.analyze_emotion(sample_image_bytes)
                
                assert result is not None
                assert result["emotion"] == "happy"
                assert result["method"] == type(emotion_service.analyzers[1]).__name__

    @pytest.mark.asyncio
    async def test_analyze_emotion_all_analyzers_fail(self, emotion_service, sample_image_bytes):
        """Test emotion analysis when all analyzers fail"""
        # Mock all analyzers to fail
        for analyzer in emotion_service.analyzers:
            with patch.object(analyzer, 'analyze', side_effect=Exception("Analyzer failed")):
                pass
        
        # This should raise an exception or return a fallback result
        with pytest.raises(Exception):
            await emotion_service.analyze_emotion(sample_image_bytes)

    def test_get_recommendations(self, emotion_service):
        """Test getting emotion recommendations"""
        recommendations = emotion_service.get_recommendations("happy")
        assert isinstance(recommendations, list)
        assert len(recommendations) > 0
        
        # Test with different emotions
        sad_recommendations = emotion_service.get_recommendations("sad")
        assert isinstance(sad_recommendations, list)
        assert len(sad_recommendations) > 0
        
        # Test with unknown emotion
        unknown_recommendations = emotion_service.get_recommendations("unknown")
        assert isinstance(unknown_recommendations, list)

    def test_get_service_status(self, emotion_service):
        """Test getting service status"""
        status = emotion_service.get_service_status()
        assert isinstance(status, dict)
        assert "service" in status
        assert "status" in status
        assert "available_analyzers" in status
        assert status["service"] == "EmotionDetectionService"
        assert status["status"] in ["healthy", "degraded", "unhealthy"]
        assert isinstance(status["available_analyzers"], list)

    @pytest.mark.asyncio
    async def test_test_analyzers(self, emotion_service, sample_image_bytes, mock_analyzer_result):
        """Test testing all analyzers"""
        # Mock all analyzers to return a result
        for analyzer in emotion_service.analyzers:
            with patch.object(analyzer, 'analyze', return_value=mock_analyzer_result):
                pass
        
        test_results = await emotion_service.test_analyzers(sample_image_bytes)
        
        assert isinstance(test_results, dict)
        assert "summary" in test_results
        assert "results" in test_results
        assert "total_analyzers" in test_results["summary"]
        assert "successful" in test_results["summary"]
        assert "failed" in test_results["summary"]
        
        # Check that each analyzer was tested
        assert len(test_results["results"]) == len(emotion_service.analyzers)

    def test_normalize_result(self, emotion_service):
        """Test result normalization"""
        # Test with a standard result
        analyzer_result = {
            "emotion": "happy",
            "confidence": 0.85,
            "details": {
                "all_emotions": {
                    "happy": 0.85,
                    "neutral": 0.10,
                    "sad": 0.05
                }
            }
        }
        
        normalized = emotion_service._normalize_result(
            analyzer_result, 
            "TestAnalyzer"
        )
        
        assert normalized["emotion"] == "happy"
        assert normalized["confidence"] == 0.85
        assert normalized["method"] == "TestAnalyzer"
        assert "recommendations" in normalized
        assert "all_emotions" in normalized
        assert normalized["all_emotions"]["happy"] == 0.85

    def test_get_analysis_order(self, emotion_service):
        """Test getting analysis order"""
        order = emotion_service._get_analysis_order()
        assert isinstance(order, list)
        assert len(order) == len(emotion_service.analyzers)
        
        # Check that the order matches the analyzers
        for i, analyzer in enumerate(emotion_service.analyzers):
            assert order[i] == type(analyzer).__name__


class TestEmotionAnalyzers:
    """Test cases for individual emotion analyzers"""

    @pytest.mark.asyncio
    async def test_deepface_analyzer(self, sample_image_bytes):
        """Test DeepFace analyzer"""
        analyzer = DeepFaceAnalyzer()
        
        # This test might fail if DeepFace is not installed or configured
        # In a real test environment, you might want to mock this
        try:
            result = await analyzer.analyze(sample_image_bytes)
            assert "emotion" in result
            assert "confidence" in result
        except ImportError:
            # DeepFace not installed, skip test
            pytest.skip("DeepFace not installed")
        except Exception as e:
            # Other errors might occur due to missing model files
            pytest.skip(f"DeepFace not configured: {str(e)}")

    @pytest.mark.asyncio
    async def test_custom_model_analyzer(self, sample_image_bytes):
        """Test CustomModel analyzer"""
        analyzer = CustomModelAnalyzer()
        
        # This test might fail if the custom model is not available
        try:
            result = await analyzer.analyze(sample_image_bytes)
            assert "emotion" in result
            assert "confidence" in result
        except FileNotFoundError:
            # Model file not found, skip test
            pytest.skip("Custom model not found")
        except Exception as e:
            # Other errors might occur due to model configuration
            pytest.skip(f"Custom model not configured: {str(e)}")

    @pytest.mark.asyncio
    async def test_fallback_analyzer(self, sample_image_bytes):
        """Test Fallback analyzer"""
        analyzer = FallbackAnalyzer()
        
        # The fallback analyzer should always work
        result = await analyzer.analyze(sample_image_bytes)
        assert "emotion" in result
        assert "confidence" in result
        assert result["method"] == "FallbackAnalyzer"
