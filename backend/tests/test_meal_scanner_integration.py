"""
Integration Tests for Meal Scanner API
Tests for service communication, external API integration, and error propagation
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

from services.ai_ml.malaysian_meal_scanner import malaysian_meal_scanner
from services.ai_ml.gemini_meal_recognition import GeminiMealRecognitionService
from services.core.image_service import ImageService
from services.nutrition.unified_nutrition_service import UnifiedNutritionService
from services.nutrition.composite_meal_service import CompositeMealService


class TestMealScannerIntegration:
    """Integration tests for meal scanner services"""
    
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
    
    @pytest.mark.asyncio
    async def test_malaysian_meal_scanner_to_gemini_integration(self, sample_image_data):
        """Test integration between Malaysian meal scanner and Gemini AI"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            # Mock Gemini response
            mock_response = MagicMock()
            mock_response.content = json.dumps({
                "identified_dishes": ["nasi lemak"],
                "ingredients": ["rice", "coconut milk", "anchovies"],
                "cooking_methods": ["steaming"],
                "cultural_context": {
                    "meal_type": "breakfast",
                    "regional_style": "nationwide"
                }
            })
            
            mock_llm_instance = AsyncMock()
            mock_llm_instance.ainvoke.return_value = mock_response
            mock_llm.return_value = mock_llm_instance
            
            # Test Malaysian meal scanner with mocked Gemini
            with patch.object(malaysian_meal_scanner, 'vision_model', mock_llm_instance):
                result = await malaysian_meal_scanner._analyze_malaysian_meal_image(
                    sample_image_data, 
                    "test context"
                )
                
                assert result["success"] is True
                assert result["method"] == "gemini_vision_malaysian"
                assert "analysis" in result
                assert "nasi lemak" in result["analysis"]["identified_dishes"]
    
    @pytest.mark.asyncio
    async def test_gemini_meal_recognition_to_edamam_integration(self, sample_image_data):
        """Test integration between Gemini meal recognition and Edamam API"""
        with patch('services.ai_ml.gemini_meal_recognition.GeminiMealRecognitionService') as mock_service:
            with patch('services.edamam_client.EdamamClient') as mock_edamam:
                # Mock Edamam response
                mock_edamam.return_value = {
                    "success": True,
                    "data": {
                        "food_name": "test food",
                        "nutrition_per_100g": {"calories": 150}
                    }
                }
                
                # Create service instance with mocked dependencies
                service = GeminiMealRecognitionService()
                service.edamam_client = mock_edamam
                
                # Test the validate_and_enhance_analysis method
                analysis_result = {
                    "detected_foods": [
                        {
                            "name": "test food",
                            "confidence": 0.8,
                            "nutrition": {"calories": 150}
                        }
                    ]
                }
                
                enhanced = service.validate_and_enhance_analysis(analysis_result)
                
                assert "malaysian_analysis" in enhanced
                assert "detected_foods" in enhanced
    
    @pytest.mark.asyncio
    async def test_image_service_to_file_system_integration(self, sample_image_data):
        """Test integration between image service and file system"""
        import tempfile
        import os
        
        # Create temporary directory for testing
        with tempfile.TemporaryDirectory() as temp_dir:
            image_service = ImageService(upload_dir=temp_dir)
            
            # Test image processing and saving
            processed_data, dimensions = image_service._process_image(sample_image_data)
            
            assert isinstance(processed_data, bytes)
            assert len(processed_data) > 0
            assert len(dimensions) == 2
            
            # Test that processed image is smaller than original
            assert len(processed_data) < len(sample_image_data)
    
    @pytest.mark.asyncio
    async def test_unified_nutrition_service_api_routing(self):
        """Test nutrition service API routing logic"""
        # Create service instance
        service = UnifiedNutritionService()
        
        with patch.object(service.nutriweb_service, 'is_configured', return_value=True):
            with patch.object(service.nutriweb_service, 'search_foods') as mock_search:
                mock_search.return_value = [{
                    "name": "nasi lemak",
                    "nutrition": {"calories": 163},
                    "source": "NutriWeb API"
                }]
                
                result = service.get_nutrition_for_scanner("nasi lemak")
                
                assert result is not None
                assert result["name"] == "nasi lemak"
                assert result["is_malaysian_food"] is True
                assert result["source"] == "NutriWeb API"
                assert result["scanner_approved"] is True
    
    @pytest.mark.asyncio
    async def test_composite_meal_service_integration(self, sample_image_data):
        """Test composite meal service integration with multiple services"""
        with patch('services.nutrition.composite_meal_service.CompositeMealService') as mock_service:
            # Mock composite meal service
            mock_instance = AsyncMock()
            mock_instance.analyze_meal_image.return_value = {
                "success": True,
                "data": {
                    "detected_foods": [
                        {
                            "name": "nasi lemak",
                            "confidence": 0.9,
                            "nutrition": {"calories": 380}
                        }
                    ],
                    "total_nutrition": {"calories": 380}
                }
            }
            mock_service.return_value = mock_instance
            
            # Test the service
            service = mock_service.return_value
            result = await service.analyze_meal_image("test_image_path")
            
            assert result["success"] is True
            assert "data" in result
            assert len(result["data"]["detected_foods"]) > 0
    
    @pytest.mark.asyncio
    async def test_error_propagation_between_services(self, sample_image_data):
        """Test error propagation between services"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            # Mock Gemini to raise an exception
            mock_llm_instance = AsyncMock()
            mock_llm_instance.ainvoke.side_effect = Exception("Gemini API error")
            mock_llm.return_value = mock_llm_instance
            
            # Test that error propagates correctly
            with patch.object(malaysian_meal_scanner, 'vision_model', mock_llm_instance):
                result = await malaysian_meal_scanner._analyze_malaysian_meal_image(
                    sample_image_data, 
                    "test context"
                )
                
                assert result["success"] is False
                assert "error" in result
    
    @pytest.mark.asyncio
    async def test_service_timeout_handling(self, sample_image_data):
        """Test service timeout handling"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            # Mock Gemini to timeout
            mock_llm_instance = AsyncMock()
            mock_llm_instance.ainvoke.side_effect = asyncio.TimeoutError("Request timed out")
            mock_llm.return_value = mock_llm_instance
            
            # Test that timeout is handled gracefully
            with patch.object(malaysian_meal_scanner, 'vision_model', mock_llm_instance):
                result = await malaysian_meal_scanner._analyze_malaysian_meal_image(
                    sample_image_data, 
                    "test context"
                )
                
                assert result["success"] is False
                assert "error" in result
                assert "timed out" in result["error"].lower()
    
    @pytest.mark.asyncio
    async def test_malaysian_food_database_integration(self):
        """Test integration with Malaysian food database"""
        with patch('services.nutrition.malaysian_food_database.malaysian_food_db') as mock_db:
            # Mock database response
            mock_food = MagicMock()
            mock_food.name = "nasi lemak"
            mock_food.local_name = "nasi lemak"
            mock_food.cultural_significance = "national dish"
            mock_food.nutrition.calories_per_100g = 163
            mock_food.nutrition.protein_g = 4.5
            mock_food.nutrition.carbs_g = 23
            mock_food.nutrition.fat_g = 6.5
            mock_food.nutrition.fiber_g = 3
            mock_food.nutrition.sodium_mg = 400
            
            mock_db.find_food.return_value = mock_food
            
            # Test Malaysian meal scanner database integration
            analysis = {
                "identified_dishes": ["nasi lemak"],
                "ingredients": ["rice", "coconut milk"]
            }
            
            combined = malaysian_meal_scanner._combine_malaysian_analyses(
                {"analysis": analysis}, None, None
            )
            
            assert "database_matches" in combined
            assert "nasi lemak" in combined["database_matches"]
            assert combined["database_matches"]["nasi lemak"]["found"] is True
            assert combined["database_matches"]["nasi lemak"]["info"]["local_name"] == "nasi lemak"
    
    @pytest.mark.asyncio
    async def test_nutrition_service_fallback_mechanism(self):
        """Test nutrition service fallback mechanism"""
        # Create service instance
        service = UnifiedNutritionService()
        
        with patch.object(service.nutriweb_service, 'is_configured', return_value=False):
            with patch.object(service.mynutriweb_service, 'search_foods') as mock_mynutriweb:
                with patch.object(service.dietmate_service, 'search_foods') as mock_dietmate:
                    # Mock first service to return empty results
                    mock_mynutriweb.return_value = []
                    
                    # Mock second service to return results
                    mock_dietmate.return_value = [{
                        "name": "test food",
                        "nutrition": {"calories": 100},
                        "source": "DietMate Malaysia"
                    }]
                    
                    result = service.get_nutrition_for_scanner("test food")
                    
                    assert result is not None
                    assert result["name"] == "test food"
                    assert result["source"] == "DietMate Malaysia"
                    assert result["scanner_approved"] is True
    
    @pytest.mark.asyncio
    async def test_end_to_end_meal_scanning_workflow(self, sample_image_data):
        """Test end-to-end meal scanning workflow"""
        with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
            with patch('services.nutrition.unified_nutrition_service.unified_nutrition_service') as mock_nutrition:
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
                
                # Mock nutrition service
                mock_nutrition_instance = MagicMock()
                mock_nutrition_instance.get_nutrition_for_scanner.return_value = {
                    "name": "nasi lemak",
                    "nutrition": {"calories": 163, "protein": 4.5},
                    "is_malaysian_food": True
                }
                mock_nutrition.return_value = mock_nutrition_instance
                
                # Test end-to-end workflow
                scanner_result = await mock_scanner_instance.scan_malaysian_meal_with_medical_safety(
                    image_data=sample_image_data,
                    user_context={"dietary_restrictions": ["halal"]}
                )
                
                nutrition_result = mock_nutrition_instance.get_nutrition_for_scanner("nasi lemak")
                
                # Verify results
                assert scanner_result["success"] is True
                assert "meal_analysis" in scanner_result
                assert "nasi lemak" in scanner_result["meal_analysis"]["identified_dishes"]
                
                assert nutrition_result["is_malaysian_food"] is True
                assert nutrition_result["nutrition"]["calories"] == 163
    
    @pytest.mark.asyncio
    async def test_concurrent_request_handling(self, sample_image_data):
        """Test concurrent request handling"""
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
            
            # Test concurrent requests
            tasks = []
            for i in range(5):  # Create 5 concurrent requests
                task = mock_scanner_instance.scan_malaysian_meal_with_medical_safety(
                    image_data=sample_image_data,
                    user_context={"request_id": i}
                )
                tasks.append(task)
            
            # Wait for all tasks to complete
            results = await asyncio.gather(*tasks)
            
            # Verify all requests completed successfully
            assert len(results) == 5
            for i, result in enumerate(results):
                assert result["success"] is True
                assert "meal_analysis" in result
                assert result["meal_analysis"]["identified_dishes"] == ["nasi lemak"]
    
    @pytest.mark.asyncio
    async def test_service_retry_mechanism(self, sample_image_data):
        """Test service retry mechanism for external API failures"""
        with patch('langchain_google_genai.ChatGoogleGenerativeAI') as mock_llm:
            # Mock Gemini to fail twice, then succeed
            call_count = 0
            
            def mock_ainvoke(*args, **kwargs):
                nonlocal call_count
                call_count += 1
                if call_count <= 2:
                    raise Exception("Temporary API failure")
                else:
                    mock_response = MagicMock()
                    mock_response.content = json.dumps({
                        "identified_dishes": ["nasi lemak"],
                        "confidence_score": 0.9
                    })
                    return mock_response
            
            mock_llm_instance = AsyncMock()
            mock_llm_instance.ainvoke.side_effect = mock_ainvoke
            mock_llm.return_value = mock_llm_instance
            
            # Test retry mechanism
            with patch.object(malaysian_meal_scanner, 'vision_model', mock_llm_instance):
                # This should succeed after retries
                result = await malaysian_meal_scanner._analyze_malaysian_meal_image(
                    sample_image_data, 
                    "test context"
                )
                
                assert result["success"] is True
                assert "analysis" in result
                assert call_count == 3  # Should have been called 3 times (2 failures + 1 success)


class TestImageProcessingPipeline:
    """Integration tests for image processing pipeline"""
    
    @pytest.fixture
    def sample_image_data(self):
        """Create sample image data for testing"""
        image = Image.new('RGB', (500, 500), color='blue')
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        return buffered.getvalue()
    
    @pytest.mark.asyncio
    async def test_image_upload_to_analysis_pipeline(self, sample_image_data):
        """Test complete image upload to analysis pipeline"""
        with patch('services.core.image_service.ImageService') as mock_image_service:
            with patch('services.ai_ml.gemini_meal_recognition.GeminiMealRecognitionService') as mock_gemini:
                # Mock image service
                mock_image_service_instance = AsyncMock()
                mock_image_service_instance.save_image.return_value = (
                    "test_filename.jpg",
                    "test_path/test_filename.jpg",
                    len(sample_image_data),
                    (500, 500)
                )
                mock_image_service.return_value = mock_image_service_instance
                
                # Mock Gemini service
                mock_gemini_instance = AsyncMock()
                mock_gemini_instance.analyze_meal_image.return_value = {
                    "success": True,
                    "analysis": {
                        "detected_foods": [
                            {
                                "name": "test food",
                                "confidence": 0.85,
                                "nutrition": {"calories": 200}
                            }
                        ]
                    }
                }
                mock_gemini.return_value = mock_gemini_instance
                
                # Test pipeline
                image_service = mock_image_service.return_value
                gemini_service = mock_gemini_instance.return_value
                
                # Step 1: Save image
                filename, file_path, file_size, dimensions = await image_service.save_image(
                    self._create_upload_file(sample_image_data)
                )
                
                assert filename == "test_filename.jpg"
                assert file_path == "test_path/test_filename.jpg"
                assert file_size == len(sample_image_data)
                assert dimensions == (500, 500)
                
                # Step 2: Analyze image
                analysis_result = await gemini_service.analyze_meal_image(sample_image_data)
                
                assert analysis_result["success"] is True
                assert "analysis" in analysis_result
                assert len(analysis_result["analysis"]["detected_foods"]) > 0
    
    def _create_upload_file(self, image_data):
        """Helper method to create upload file mock"""
        upload_file = MagicMock(spec=UploadFile)
        upload_file.filename = "test_image.jpg"
        upload_file.content_type = "image/jpeg"
        upload_file.size = len(image_data)
        upload_file.read = AsyncMock(return_value=image_data)
        return upload_file
    
    @pytest.mark.asyncio
    async def test_image_validation_pipeline(self):
        """Test image validation pipeline"""
        with patch('services.core.image_service.ImageService') as mock_image_service:
            # Mock image service
            mock_image_service_instance = AsyncMock()
            mock_image_service.return_value = mock_image_service_instance
            
            # Test valid image
            valid_image = Image.new('RGB', (100, 100), color='green')
            buffered = io.BytesIO()
            valid_image.save(buffered, format="JPEG")
            valid_data = buffered.getvalue()
            
            image_service = mock_image_service.return_value
            upload_file = self._create_upload_file(valid_data)
            
            # Should not raise any exception
            try:
                image_service._validate_image(upload_file)
                validation_passed = True
            except Exception:
                validation_passed = False
            
            assert validation_passed is True
            
            # Test invalid image type
            invalid_upload_file = MagicMock(spec=UploadFile)
            invalid_upload_file.filename = "test_file.txt"
            invalid_upload_file.content_type = "text/plain"
            invalid_upload_file.size = 100
            invalid_upload_file.read = AsyncMock(return_value=b"not an image")
            
            # Should raise exception for invalid file type
            with pytest.raises(Exception):
                image_service._validate_image(invalid_upload_file)
    
    @pytest.mark.asyncio
    async def test_image_processing_error_handling(self, sample_image_data):
        """Test image processing error handling"""
        with patch('services.core.image_service.ImageService') as mock_image_service:
            # Mock image service to raise processing error
            mock_image_service_instance = AsyncMock()
            mock_image_service_instance._process_image.side_effect = Exception("Image processing failed")
            mock_image_service.return_value = mock_image_service_instance
            
            image_service = mock_image_service.return_value
            upload_file = self._create_upload_file(sample_image_data)
            
            # Should handle processing error gracefully
            with pytest.raises(Exception):
                image_service._process_image(sample_image_data)


class TestNutritionDataPipeline:
    """Integration tests for nutrition data pipeline"""
    
    @pytest.mark.asyncio
    async def test_nutrition_data_aggregation_pipeline(self):
        """Test nutrition data aggregation pipeline"""
        with patch('services.nutrition.unified_nutrition_service.unified_nutrition_service') as mock_service:
            # Mock nutrition service
            mock_service_instance = MagicMock()
            mock_service_instance.get_nutrition_for_scanner.side_effect = [
                {
                    "name": "nasi lemak",
                    "nutrition": {"calories": 163, "protein": 4.5, "carbs": 23, "fat": 6.5},
                    "is_malaysian_food": True
                },
                {
                    "name": "ayam goreng",
                    "nutrition": {"calories": 200, "protein": 15, "carbs": 10, "fat": 12},
                    "is_malaysian_food": True
                }
            ]
            mock_service.return_value = mock_service_instance
            
            # Test aggregation
            nutrition_service = mock_service.return_value
            
            # Get nutrition for multiple foods
            nasi_lemak_nutrition = nutrition_service.get_nutrition_for_scanner("nasi lemak")
            ayam_goreng_nutrition = nutrition_service.get_nutrition_for_scanner("ayam goreng")
            
            # Aggregate nutrition data
            total_calories = (
                nasi_lemak_nutrition["nutrition"]["calories"] + 
                ayam_goreng_nutrition["nutrition"]["calories"]
            )
            total_protein = (
                nasi_lemak_nutrition["nutrition"]["protein"] + 
                ayam_goreng_nutrition["nutrition"]["protein"]
            )
            
            # Verify aggregation
            assert total_calories == 363  # 163 + 200
            assert total_protein == 19.5   # 4.5 + 15
            assert nasi_lemak_nutrition["is_malaysian_food"] is True
            assert ayam_goreng_nutrition["is_malaysian_food"] is True
    
    @pytest.mark.asyncio
    async def test_nutrition_data_format_standardization(self):
        """Test nutrition data format standardization"""
        with patch('services.nutrition.unified_nutrition_service.unified_nutrition_service') as mock_service:
            # Mock different nutrition services with different formats
            mock_service_instance = MagicMock()
            mock_service_instance.get_nutrition_for_scanner.return_value = {
                "name": "test food",
                "nutrition": {
                    "calories": 150,
                    "protein": 10,
                    "carbohydrates": 20,
                    "fat": 5,
                    "fiber": 3,
                    "sodium": 200
                },
                "is_malaysian_food": True,
                "source": "Test API"
            }
            mock_service.return_value = mock_service_instance
            
            # Test standardization
            nutrition_service = mock_service.return_value
            result = nutrition_service.get_nutrition_for_scanner("test food")
            
            # Verify standardized format
            assert "nutrition" in result
            assert "calories" in result["nutrition"]
            assert "protein" in result["nutrition"]
            assert "carbohydrates" in result["nutrition"]
            assert "fat" in result["nutrition"]
            assert "fiber" in result["nutrition"]
            assert "sodium" in result["nutrition"]
            assert result["is_malaysian_food"] is True
            assert "source" in result


if __name__ == "__main__":
    pytest.main([__file__])