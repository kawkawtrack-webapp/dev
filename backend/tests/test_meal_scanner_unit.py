"""
Unit Tests for Meal Scanner Services
Tests for Malaysian meal scanner, Gemini meal recognition, image service, and unified nutrition service
"""

import pytest
import asyncio
import io
import base64
from unittest.mock import AsyncMock, patch, MagicMock
from datetime import datetime
from PIL import Image
import json

from services.ai_ml.malaysian_meal_scanner import MalaysianMealScanner
from services.ai_ml.gemini_meal_recognition import GeminiMealRecognitionService
from services.core.image_service import ImageService
from services.nutrition.unified_nutrition_service import UnifiedNutritionService


class TestMalaysianMealScanner:
    """Test cases for Malaysian Meal Scanner Service"""
    
    @pytest.fixture
    def scanner(self):
        """Create Malaysian meal scanner instance for testing"""
        with patch.dict('os.environ', {'GEMINI_API_KEY': 'test_key'}):
            return MalaysianMealScanner()
    
    @pytest.fixture
    def sample_image_data(self):
        """Create sample image data for testing"""
        # Create a simple test image
        image = Image.new('RGB', (100, 100), color='red')
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        return buffered.getvalue()
    
    @pytest.fixture
    def sample_user_context(self):
        """Sample user context for testing"""
        return {
            "user_id": "test_user_123",
            "dietary_restrictions": ["halal"],
            "health_goals": ["weight_loss"],
            "spice_tolerance": "medium",
            "cultural_preferences": "malaysian"
        }
    
    @pytest.mark.asyncio
    async def test_scan_malaysian_meal_with_medical_safety_success(self, scanner, sample_image_data, sample_user_context):
        """Test successful Malaysian meal scan with medical safety"""
        with patch.object(scanner, '_analyze_malaysian_meal_image') as mock_vision:
            with patch.object(scanner, '_analyze_malaysian_meal_text') as mock_text:
                # Mock successful vision analysis
                mock_vision.return_value = {
                    "success": True,
                    "method": "gemini_vision_malaysian",
                    "analysis": {
                        "identified_dishes": ["nasi lemak"],
                        "ingredients": ["rice", "coconut milk", "anchovies"],
                        "cooking_methods": ["steaming", "frying"],
                        "cultural_context": {
                            "meal_type": "breakfast",
                            "regional_style": "nationwide"
                        }
                    }
                }
                
                # Mock successful text analysis
                mock_text.return_value = {
                    "success": True,
                    "method": "gemini_text_malaysian",
                    "analysis": {
                        "identified_dishes": ["nasi lemak"],
                        "ingredients": ["sambal", "cucumber"],
                        "cooking_methods": ["steaming"]
                    }
                }
                
                result = await scanner.scan_malaysian_meal_with_medical_safety(
                    image_data=sample_image_data,
                    user_context=sample_user_context
                )
                
                assert result["success"] is True
                assert "meal_analysis" in result
                assert "preparation_context" in result
                assert "ingredient_insights" in result
                assert "seasonal_context" in result
                assert "medical_safety" in result
                assert "practical_suggestions" in result
                assert "medical_disclaimer" in result
                assert "timestamp" in result
                
                # Check meal analysis
                meal_analysis = result["meal_analysis"]
                assert "nasi lemak" in meal_analysis["identified_dishes"]
                assert len(meal_analysis["identified_dishes"]) > 0
    
    @pytest.mark.asyncio
    async def test_scan_malaysian_meal_with_medical_safety_failure(self, scanner, sample_image_data):
        """Test Malaysian meal scan failure handling"""
        with patch.object(scanner, '_analyze_malaysian_meal_image') as mock_vision:
            # Mock failed vision analysis
            mock_vision.return_value = {
                "success": False,
                "error": "AI service unavailable"
            }
            
            result = await scanner.scan_malaysian_meal_with_medical_safety(
                image_data=sample_image_data
            )
            
            assert result["success"] is False
            assert "error" in result
            assert "medical_disclaimer" in result
    
    @pytest.mark.asyncio
    async def test_analyze_malaysian_meal_image_success(self, scanner, sample_image_data):
        """Test successful Malaysian meal image analysis"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            # Mock Gemini response
            mock_response = MagicMock()
            mock_response.content = json.dumps({
                "identified_dishes": ["char kway teow"],
                "ingredients": ["flat rice noodles", "shrimp", "bean sprouts"],
                "cooking_methods": ["wok hei"],
                "cultural_context": {
                    "meal_type": "lunch",
                    "regional_style": "penang"
                },
                "nutritional_insights": {
                    "health_benefits": ["protein from shrimp"],
                    "considerations": ["high sodium from soy sauce"]
                }
            })
            
            mock_llm_instance = AsyncMock()
            mock_llm_instance.ainvoke.return_value = mock_response
            mock_llm.return_value = mock_llm_instance
            
            result = await scanner._analyze_malaysian_meal_image(
                sample_image_data, 
                "test context"
            )
            
            assert result["success"] is True
            assert result["method"] == "gemini_vision_malaysian"
            assert "analysis" in result
            assert "char kway teow" in result["analysis"]["identified_dishes"]
    
    @pytest.mark.asyncio
    async def test_analyze_malaysian_meal_text_success(self, scanner):
        """Test successful Malaysian meal text analysis"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            # Mock Gemini response
            mock_response = MagicMock()
            mock_response.content = json.dumps({
                "identified_dishes": ["laksa"],
                "ingredients": ["rice noodles", "coconut milk", "fish"],
                "cooking_methods": ["santan_based"],
                "cultural_context": {
                    "meal_type": "lunch",
                    "regional_style": "penang"
                }
            })
            
            mock_llm_instance = AsyncMock()
            mock_llm_instance.ainvoke.return_value = mock_response
            mock_llm.return_value = mock_llm_instance
            
            result = await scanner._analyze_malaysian_meal_text(
                "spicy coconut noodle soup", 
                "test context"
            )
            
            assert result["success"] is True
            assert result["method"] == "gemini_text_malaysian"
            assert "analysis" in result
            assert "laksa" in result["analysis"]["identified_dishes"]
    
    def test_build_medical_safety_context(self, scanner, sample_user_context):
        """Test medical safety context building"""
        context = scanner._build_medical_safety_context(sample_user_context)
        
        assert "MALAYSIAN MEAL SCAN - MEDICAL SAFETY PROTOCOL" in context
        assert "MEDICAL RESPONSIBILITY" in context
        assert "NUTRITION ANALYSIS SCOPE" in context
        assert "MALAYSIAN CULINARY EXPERTISE" in context
        assert "USER CONTEXT" in context
        assert "test_user_123" in context
    
    def test_get_medical_disclaimer(self, scanner):
        """Test medical disclaimer generation"""
        disclaimer = scanner._get_medical_disclaimer()
        
        assert "⚕️" in disclaimer
        assert "not qualified to provide medical advice" in disclaimer
        assert "consult a healthcare professional" in disclaimer
    
    def test_add_medical_safety_checks(self, scanner, sample_user_context):
        """Test medical safety checks for Malaysian dishes"""
        analysis = {
            "identified_dishes": ["nasi lemak", "satay"],
            "ingredients": ["peanuts", "shrimp", "coconut milk"]
        }
        
        safety_checks = scanner._add_medical_safety_checks(analysis, sample_user_context)
        
        assert "allergen_warnings" in safety_checks
        assert "high_sodium_foods" in safety_checks
        assert "high_sugar_foods" in safety_checks
        assert "high_fat_foods" in safety_checks
        assert "spice_level_warnings" in safety_checks
        assert "dietary_restriction_conflicts" in safety_checks
        assert "medical_considerations" in safety_checks
        
        # Check for allergen warnings
        allergen_warnings = safety_checks["allergen_warnings"]
        assert len(allergen_warnings) > 0
        assert any("peanuts" in warning["allergen"] for warning in allergen_warnings)
        assert any("shellfish" in warning["allergen"] for warning in allergen_warnings)
    
    def test_generate_practical_malaysian_suggestions(self, scanner, sample_user_context):
        """Test practical Malaysian suggestions generation"""
        analysis = {
            "identified_dishes": ["nasi lemak", "char kway teow"]
        }
        
        suggestions = scanner._generate_practical_malaysian_suggestions(analysis, sample_user_context)
        
        assert isinstance(suggestions, list)
        assert len(suggestions) > 0
        
        # Check for specific suggestions
        suggestion_text = " ".join(suggestions)
        assert "portion control" in suggestion_text.lower()
        assert any(dish in suggestion_text.lower() for dish in ["nasi lemak", "char kway teow"])


class TestGeminiMealRecognitionService:
    """Test cases for Gemini Meal Recognition Service"""
    
    @pytest.fixture
    def service(self):
        """Create Gemini meal recognition service instance for testing"""
        with patch.dict('os.environ', {
            'GEMINI_API_KEY': 'test_key',
            'EDAMAM_APP_ID': 'test_app_id',
            'EDAMAM_APP_KEY': 'test_app_key'
        }):
            return GeminiMealRecognitionService()
    
    @pytest.fixture
    def sample_image_data(self):
        """Create sample image data for testing"""
        image = Image.new('RGB', (200, 200), color='blue')
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        return buffered.getvalue()
    
    @pytest.mark.asyncio
    async def test_analyze_meal_image_success(self, service, sample_image_data):
        """Test successful meal image analysis"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            # Mock Gemini response
            mock_response = MagicMock()
            mock_response.content = json.dumps({
                "title": "Health Analysis of Nasi Lemak",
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
                        "health_benefits": ["energy from complex carbs"],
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
            })
            
            mock_llm_instance = AsyncMock()
            mock_llm_instance.ainvoke.return_value = mock_response
            mock_llm.return_value = mock_llm_instance
            
            result = await service.analyze_meal_image(sample_image_data)
            
            assert result["success"] is True
            assert "analysis" in result
            assert "raw_response" in result
            
            analysis = result["analysis"]
            assert "detected_foods" in analysis
            assert len(analysis["detected_foods"]) > 0
            
            food = analysis["detected_foods"][0]
            assert food["name"] == "nasi lemak"
            assert food["confidence"] == 0.95
            assert "nutrition" in food
            assert "malaysian_context" in analysis
    
    @pytest.mark.asyncio
    async def test_analyze_meal_image_timeout(self, service, sample_image_data):
        """Test meal image analysis timeout handling"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            mock_llm_instance = AsyncMock()
            mock_llm_instance.ainvoke.side_effect = asyncio.TimeoutError("Request timed out")
            mock_llm.return_value = mock_llm_instance
            
            result = await service.analyze_meal_image(sample_image_data)
            
            assert result["success"] is True  # Should return fallback response
            assert result.get("fallback") is True
            assert "error_details" in result
    
    @pytest.mark.asyncio
    async def test_analyze_meal_image_invalid_response(self, service, sample_image_data):
        """Test meal image analysis with invalid JSON response"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            # Mock invalid JSON response
            mock_response = MagicMock()
            mock_response.content = "Invalid JSON response"
            
            mock_llm_instance = AsyncMock()
            mock_llm_instance.ainvoke.return_value = mock_response
            mock_llm.return_value = mock_llm_instance
            
            result = await service.analyze_meal_image(sample_image_data)
            
            assert result["success"] is True  # Should return fallback response
            assert "analysis" in result
            
            # Check fallback structure
            analysis = result["analysis"]
            assert "detected_foods" in analysis
            assert len(analysis["detected_foods"]) > 0
            assert analysis["detected_foods"][0]["name"] == "Unknown Food Item"
    
    def test_validate_and_enhance_analysis(self, service):
        """Test analysis validation and enhancement"""
        analysis_result = {
            "detected_foods": [
                {
                    "name": "nasi lemak",
                    "confidence": 0.8,
                    "nutrition": {"calories": 300}
                }
            ]
        }
        
        with patch('services.nutrition.malaysian_food_database.malaysian_food_db') as mock_db:
            # Mock database validation
            mock_validation = {
                "validated": True,
                "confidence_boost": 0.95,
                "local_name": "nasi lemak",
                "cultural_context": "national dish",
                "spice_level": "medium",
                "health_benefits": ["energy", "protein"]
            }
            mock_db.validate_food_analysis.return_value = mock_validation
            
            enhanced = service.validate_and_enhance_analysis(analysis_result)
            
            assert "malaysian_analysis" in enhanced
            assert enhanced["malaysian_analysis"]["malaysian_foods_detected"] == 1
            assert enhanced["malaysian_analysis"]["database_enhanced"] is True
            
            # Check enhanced food
            food = enhanced["detected_foods"][0]
            assert food["confidence"] == 0.95
            assert food["local_name"] == "nasi lemak"
            assert food["database_validated"] is True
    
    def test_get_food_suggestions(self, service):
        """Test food suggestions based on text query"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            # Mock Gemini response
            mock_response = MagicMock()
            mock_response.content = json.dumps([
                {
                    "name": "chicken rice",
                    "description": "steamed chicken with rice",
                    "nutrition_per_100g": {"calories": 165, "protein": 20},
                    "common_serving_size": "1 plate (300g)"
                }
            ])
            
            mock_llm_instance = AsyncMock()
            mock_llm_instance.invoke.return_value = mock_response
            mock_llm.return_value = mock_llm_instance
            
            suggestions = service.get_food_suggestions("chicken rice")
            
            assert isinstance(suggestions, list)
            assert len(suggestions) > 0
            assert suggestions[0]["name"] == "chicken rice"
            assert "nutrition_per_100g" in suggestions[0]


class TestImageService:
    """Test cases for Image Service"""
    
    @pytest.fixture
    def image_service(self):
        """Create image service instance for testing"""
        return ImageService(upload_dir="test_uploads")
    
    @pytest.fixture
    def sample_upload_file(self):
        """Create sample upload file for testing"""
        from fastapi import UploadFile
        import tempfile
        
        # Create a temporary image file
        image = Image.new('RGB', (100, 100), color='green')
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        buffered.seek(0)
        
        # Create UploadFile mock
        upload_file = MagicMock(spec=UploadFile)
        upload_file.filename = "test_image.jpg"
        upload_file.content_type = "image/jpeg"
        upload_file.size = len(buffered.getvalue())
        upload_file.read = AsyncMock(return_value=buffered.getvalue())
        
        return upload_file
    
    @pytest.mark.asyncio
    async def test_validate_image_success(self, image_service, sample_upload_file):
        """Test successful image validation"""
        # Should not raise any exception
        image_service._validate_image(sample_upload_file)
    
    @pytest.mark.asyncio
    async def test_validate_image_invalid_file_type(self, image_service):
        """Test image validation with invalid file type"""
        from fastapi import UploadFile
        from fastapi import HTTPException
        
        upload_file = MagicMock(spec=UploadFile)
        upload_file.filename = "test_file.txt"
        upload_file.content_type = "text/plain"
        
        with pytest.raises(HTTPException) as exc_info:
            image_service._validate_image(upload_file)
        
        assert exc_info.value.status_code == 400
        assert "Invalid file type" in str(exc_info.value.detail)
    
    @pytest.mark.asyncio
    async def test_validate_image_file_too_large(self, image_service):
        """Test image validation with file too large"""
        from fastapi import UploadFile
        from fastapi import HTTPException
        
        upload_file = MagicMock(spec=UploadFile)
        upload_file.filename = "large_image.jpg"
        upload_file.content_type = "image/jpeg"
        upload_file.size = 15 * 1024 * 1024  # 15MB
        
        with pytest.raises(HTTPException) as exc_info:
            image_service._validate_image(upload_file)
        
        assert exc_info.value.status_code == 413
        assert "File too large" in str(exc_info.value.detail)
    
    def test_process_image_success(self, image_service):
        """Test successful image processing"""
        # Create test image
        image = Image.new('RGB', (3000, 3000), color='red')
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        image_data = buffered.getvalue()
        
        processed_data, dimensions = image_service._process_image(image_data)
        
        assert isinstance(processed_data, bytes)
        assert len(processed_data) > 0
        assert len(dimensions) == 2
        assert dimensions[0] <= 2048  # Should be resized
        assert dimensions[1] <= 2048  # Should be resized
    
    def test_process_image_invalid_data(self, image_service):
        """Test image processing with invalid data"""
        from fastapi import HTTPException
        
        invalid_data = b"not an image"
        
        with pytest.raises(HTTPException) as exc_info:
            image_service._process_image(invalid_data)
        
        assert exc_info.value.status_code == 400
        assert "Invalid image file" in str(exc_info.value.detail)
    
    @pytest.mark.asyncio
    async def test_save_image_success(self, image_service, sample_upload_file):
        """Test successful image saving"""
        filename, file_path, file_size, dimensions = await image_service.save_image(sample_upload_file)
        
        assert isinstance(filename, str)
        assert filename.endswith('.jpg')
        assert isinstance(file_path, str)
        assert file_path.endswith(filename)
        assert isinstance(file_size, int)
        assert file_size > 0
        assert len(dimensions) == 2
        
        # Clean up
        import os
        if os.path.exists(file_path):
            os.remove(file_path)
    
    def test_delete_image_success(self, image_service):
        """Test successful image deletion"""
        import tempfile
        import os
        
        # Create a temporary file
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(b"test data")
            temp_path = temp_file.name
        
        # Delete the file
        result = image_service.delete_image(temp_path)
        
        assert result is True
        assert not os.path.exists(temp_path)
    
    def test_delete_image_nonexistent(self, image_service):
        """Test deletion of non-existent image"""
        result = image_service.delete_image("nonexistent_file.jpg")
        assert result is False
    
    def test_get_image_url(self, image_service):
        """Test image URL generation"""
        filename = "test_image.jpg"
        url = image_service.get_image_url(filename)
        
        assert isinstance(url, str)
        assert "/api/images/" in url
        assert filename in url


class TestUnifiedNutritionService:
    """Test cases for Unified Nutrition Service"""
    
    @pytest.fixture
    def nutrition_service(self):
        """Create unified nutrition service instance for testing"""
        return UnifiedNutritionService()
    
    @pytest.mark.asyncio
    async def test_get_nutrition_for_scanner_malaysian_food(self, nutrition_service):
        """Test nutrition data retrieval for scanner with Malaysian food"""
        with patch.object(nutrition_service.nutriweb_service, 'is_configured', return_value=True):
            with patch.object(nutrition_service.nutriweb_service, 'search_foods') as mock_search:
                mock_search.return_value = [{
                    "name": "nasi lemak",
                    "nutrition": {"calories": 163, "protein": 4.5},
                    "source": "NutriWeb API"
                }]
                
                result = nutrition_service.get_nutrition_for_scanner("nasi lemak")
                
                assert result is not None
                assert result["name"] == "nasi lemak"
                assert result["is_malaysian_food"] is True
                assert result["source"] == "NutriWeb API"
                assert result["scanner_approved"] is True
    
    @pytest.mark.asyncio
    async def test_get_nutrition_for_scanner_no_malaysian_data(self, nutrition_service):
        """Test nutrition data retrieval for scanner with no Malaysian data"""
        with patch.object(nutrition_service.nutriweb_service, 'is_configured', return_value=False):
            with patch.object(nutrition_service.mynutriweb_service, 'search_foods') as mock_search:
                with patch.object(nutrition_service.dietmate_service, 'search_foods') as mock_dietmate:
                    mock_search.return_value = []
                    mock_dietmate.return_value = []
                    
                    result = nutrition_service.get_nutrition_for_scanner("unknown food")
                    
                    assert result is None
    
    @pytest.mark.asyncio
    async def test_get_nutrition_data_malaysian_priority(self, nutrition_service):
        """Test nutrition data retrieval with Malaysian priority"""
        with patch.object(nutrition_service.nutriweb_service, 'is_configured', return_value=True):
            with patch.object(nutrition_service.nutriweb_service, 'search_foods') as mock_search:
                mock_search.return_value = [{
                    "name": "char kway teow",
                    "nutrition": {"calories": 200, "protein": 8},
                    "source": "NutriWeb API"
                }]
                
                result = nutrition_service.get_nutrition_data("char kway teow")
                
                assert result is not None
                assert result["name"] == "char kway teow"
                assert result["is_malaysian_food"] is True
                assert result["detected_as"] == "Malaysian food: char kway teow"
    
    @pytest.mark.asyncio
    async def test_get_nutrition_data_international_fallback(self, nutrition_service):
        """Test nutrition data retrieval with international fallback"""
        with patch.object(nutrition_service.nutriweb_service, 'is_configured', return_value=False):
            with patch.object(nutrition_service.mynutriweb_service, 'search_foods') as mock_mynutri:
                with patch.object(nutrition_service.dietmate_service, 'search_foods') as mock_dietmate:
                    with patch.object(nutrition_service.off_service, 'search_products') as mock_off:
                        mock_mynutri.return_value = []
                        mock_dietmate.return_value = []
                        mock_off.return_value = [{
                            "name": "apple",
                            "nutrition": {"calories": 52, "protein": 0.3},
                            "source": "Open Food Facts"
                        }]
                        
                        result = nutrition_service.get_nutrition_data("apple")
                        
                        assert result is not None
                        assert result["name"] == "apple"
                        assert result["detected_as"] == "International food: apple"
    
    def test_is_malaysian_food(self, nutrition_service):
        """Test Malaysian food detection"""
        # Test positive cases
        assert nutrition_service._is_malaysian_food("nasi lemak") is True
        assert nutrition_service._is_malaysian_food("char kway teow") is True
        assert nutrition_service._is_malaysian_food("laksa") is True
        assert nutrition_service._is_malaysian_food("mee goreng") is True
        
        # Test negative cases
        assert nutrition_service._is_malaysian_food("pizza") is False
        assert nutrition_service._is_malaysian_food("burger") is False
        assert nutrition_service._is_malaysian_food("salad") is False
    
    @pytest.mark.asyncio
    async def test_get_detailed_nutrition(self, nutrition_service):
        """Test detailed nutrition data with portion adjustment"""
        with patch.object(nutrition_service, 'get_nutrition_data') as mock_get:
            mock_get.return_value = {
                "name": "test food",
                "nutrition": {
                    "calories": 100,
                    "protein": 10,
                    "carbohydrates": 20,
                    "fat": 5
                }
            }
            
            result = nutrition_service.get_detailed_nutrition("test food", 150.0)
            
            assert result is not None
            assert result["portion_grams"] == 150.0
            assert result["nutrition"]["calories"] == 150  # 100 * 1.5
            assert result["nutrition"]["protein"] == 15   # 10 * 1.5
            assert "Nutrition values adjusted for 150.0g portion" in result["note"]
    
    @pytest.mark.asyncio
    async def test_compare_foods(self, nutrition_service):
        """Test food comparison functionality"""
        with patch.object(nutrition_service, 'get_nutrition_data') as mock_get:
            mock_get.side_effect = [
                {"name": "food1", "nutrition": {"calories": 100}},
                {"name": "food2", "nutrition": {"calories": 200}}
            ]
            
            results = nutrition_service.compare_foods(["food1", "food2"])
            
            assert len(results) == 2
            assert results[0]["name"] == "food1"
            assert results[1]["name"] == "food2"
            assert results[0]["nutrition"]["calories"] == 100
            assert results[1]["nutrition"]["calories"] == 200


if __name__ == "__main__":
    pytest.main([__file__])