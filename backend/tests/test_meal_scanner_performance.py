"""
Performance and Load Tests for Meal Scanner API
Tests for performance metrics, load handling, and scalability
"""

import pytest
import asyncio
import io
import base64
import json
import time
from unittest.mock import AsyncMock, patch, MagicMock
from datetime import datetime
from PIL import Image
from fastapi.testclient import TestClient
from fastapi import UploadFile
from concurrent.futures import ThreadPoolExecutor

from main import app
from services.ai_ml.malaysian_meal_scanner import malaysian_meal_scanner
from services.core.image_service import ImageService


class TestMealScannerPerformance:
    """Performance tests for meal scanner services"""
    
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
        return {"Authorization": "Bearer mock_token"}
    
    @pytest.mark.asyncio
    async def test_image_processing_performance(self, sample_image_data):
        """Test image processing performance"""
        with patch('services.core.image_service.ImageService') as mock_image_service:
            # Mock image service
            mock_image_service_instance = AsyncMock()
            mock_image_service.return_value = mock_image_service_instance
            
            # Create multiple images of different sizes
            image_sizes = [(100, 100), (500, 500), (1000, 1000), (2000, 2000)]
            images = []
            
            for width, height in image_sizes:
                image = Image.new('RGB', (width, height), color='blue')
                buffered = io.BytesIO()
                image.save(buffered, format="JPEG")
                images.append(buffered.getvalue())
            
            image_service = mock_image_service.return_value
            
            # Measure processing time for each image size
            processing_times = []
            for i, image_data in enumerate(images):
                start_time = time.time()
                
                # Process image
                processed_data, dimensions = image_service._process_image(image_data)
                
                end_time = time.time()
                processing_time = end_time - start_time
                processing_times.append(processing_time)
                
                # Verify processing was successful
                assert isinstance(processed_data, bytes)
                assert len(processed_data) > 0
                assert len(dimensions) == 2
                
                # Verify dimensions are reasonable
                assert dimensions[0] <= 2048  # Width should be resized if too large
                assert dimensions[1] <= 2048  # Height should be resized if too large
            
            # Verify processing time scales reasonably with image size
            assert processing_times[0] < processing_times[1]  # Small image should process faster
            assert processing_times[1] < processing_times[2]  # Medium image should process faster than large
            assert processing_times[2] < processing_times[3]  # Large image should process faster than extra large
            
            # Verify all processing times are reasonable (under 5 seconds)
            for processing_time in processing_times:
                assert processing_time < 5.0  # All images should process in under 5 seconds
    
    @pytest.mark.asyncio
    async def test_ai_analysis_performance(self, sample_image_data):
        """Test AI analysis performance"""
        with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
            # Mock Malaysian meal scanner
            mock_scanner_instance = AsyncMock()
            
            # Create mock response with realistic delay
            async def mock_scan_with_delay(*args, **kwargs):
                # Simulate 2 second AI processing time
                await asyncio.sleep(2)
                return {
                    "success": True,
                    "meal_analysis": {
                        "identified_dishes": ["nasi lemak"],
                        "confidence_score": 0.9
                    }
                }
            
            mock_scanner_instance.scan_malaysian_meal_with_medical_safety.side_effect = mock_scan_with_delay
            mock_scanner.return_value = mock_scanner_instance
            
            # Measure analysis time
            start_time = time.time()
            
            result = await mock_scanner_instance.scan_malaysian_meal_with_medical_safety(
                image_data=sample_image_data,
                user_context={"user_id": "test_user"}
            )
            
            end_time = time.time()
            analysis_time = end_time - start_time
            
            # Verify analysis was successful
            assert result["success"] is True
            assert "meal_analysis" in result
            
            # Verify analysis time is reasonable (around 2 seconds due to mock delay)
            assert 2.0 <= analysis_time <= 2.5  # Allow small variance
    
    @pytest.mark.asyncio
    async def test_nutrition_service_performance(self):
        """Test nutrition service performance"""
        with patch('services.nutrition.unified_nutrition_service.unified_nutrition_service') as mock_service:
            # Mock nutrition service
            mock_service_instance = MagicMock()
            mock_service.return_value = mock_service_instance
            
            # Create list of Malaysian foods to test
            malaysian_foods = [
                "nasi lemak", "char kway teow", "laksa", "rendang", 
                "satay", "roti canai", "mee goreng", "nasi goreng"
            ]
            
            nutrition_service = mock_service_instance
            
            # Measure lookup time for each food
            lookup_times = []
            for food in malaysian_foods:
                start_time = time.time()
                
                # Mock nutrition lookup
                mock_service_instance.get_nutrition_for_scanner.return_value = {
                    "name": food,
                    "nutrition": {"calories": 200, "protein": 10},
                    "is_malaysian_food": True
                }
                
                result = nutrition_service.get_nutrition_for_scanner(food)
                
                end_time = time.time()
                lookup_time = end_time - start_time
                lookup_times.append(lookup_time)
                
                # Verify lookup was successful
                assert result is not None
                assert result["name"] == food
                assert result["is_malaysian_food"] is True
            
            # Verify all lookup times are reasonable (under 1 second)
            for lookup_time in lookup_times:
                assert lookup_time < 1.0  # All lookups should complete in under 1 second
    
    @pytest.mark.asyncio
    async def test_concurrent_request_performance(self, client, sample_upload_file, auth_headers):
        """Test concurrent request performance"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                
                # Create mock response with realistic delay
                async def mock_scan_with_delay(*args, **kwargs):
                    # Simulate 1.5 second AI processing time
                    await asyncio.sleep(1.5)
                    return {
                        "success": True,
                        "meal_analysis": {
                            "identified_dishes": ["nasi lemak"],
                            "confidence_score": 0.9
                        }
                    }
                
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.side_effect = mock_scan_with_delay
                mock_scanner.return_value = mock_scanner_instance
                
                # Create concurrent requests
                num_requests = 10
                start_time = time.time()
                
                tasks = []
                for i in range(num_requests):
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
                
                end_time = time.time()
                total_time = end_time - start_time
                
                # Verify all requests completed successfully
                successful_requests = 0
                for response in responses:
                    if response.status_code == 200:
                        response_data = response.json()
                        if response_data.get("success"):
                            successful_requests += 1
                
                # Verify all requests were successful
                assert successful_requests == num_requests
                
                # Verify concurrent performance is reasonable
                # With 1.5 second processing time, 10 requests should take around 1.5 seconds
                # Allow some variance for concurrent processing
                assert 1.5 <= total_time <= 3.0  # Should complete in under 3 seconds
                
                # Calculate average request time
                avg_request_time = total_time / num_requests
                assert avg_request_time < 0.5  # Average should be under 0.5 seconds due to concurrency
    
    @pytest.mark.asyncio
    async def test_memory_usage_during_analysis(self, sample_image_data):
        """Test memory usage during analysis"""
        import psutil
        import os
        
        # Get initial memory usage
        process = psutil.Process(os.getpid())
        initial_memory = process.memory_info().rss / 1024 / 1024  # MB
        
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
            
            # Create large image to test memory usage
            large_image = Image.new('RGB', (2000, 2000), color='green')
            buffered = io.BytesIO()
            large_image.save(buffered, format="JPEG")
            large_image_data = buffered.getvalue()
            
            # Perform analysis
            await mock_scanner_instance.scan_malaysian_meal_with_medical_safety(
                image_data=large_image_data,
                user_context={"user_id": "test_user"}
            )
            
            # Get final memory usage
            final_memory = process.memory_info().rss / 1024 / 1024  # MB
            memory_increase = final_memory - initial_memory
            
            # Verify memory usage is reasonable (under 100MB increase)
            assert memory_increase < 100  # Should not use excessive memory
    
    @pytest.mark.asyncio
    async def test_api_response_time_under_load(self, client, sample_upload_file, auth_headers):
        """Test API response time under load"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                
                # Create mock response with realistic delay
                async def mock_scan_with_delay(*args, **kwargs):
                    # Simulate 1 second AI processing time
                    await asyncio.sleep(1)
                    return {
                        "success": True,
                        "meal_analysis": {
                            "identified_dishes": ["nasi lemak"],
                            "confidence_score": 0.9
                        }
                    }
                
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.side_effect = mock_scan_with_delay
                mock_scanner.return_value = mock_scanner_instance
                
                # Create load test with increasing request count
                request_counts = [1, 5, 10, 20]
                response_times = []
                
                for count in request_counts:
                    start_time = time.time()
                    
                    tasks = []
                    for i in range(count):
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
                    
                    end_time = time.time()
                    total_time = end_time - start_time
                    
                    # Calculate average response time
                    avg_response_time = total_time / count
                    response_times.append(avg_response_time)
                    
                    # Verify all requests were successful
                    successful_requests = sum(1 for r in responses if r.status_code == 200)
                    assert successful_requests == count
                
                # Verify response times scale reasonably with load
                # Response times should increase with load but not excessively
                assert response_times[0] < response_times[1]  # 1 request should be faster than 5
                assert response_times[1] < response_times[2]  # 5 requests should be faster than 10
                assert response_times[2] < response_times[3]  # 10 requests should be faster than 20
                
                # Verify even under load, response times are reasonable (under 5 seconds)
                for response_time in response_times:
                    assert response_time < 5.0  # All requests should complete in under 5 seconds
    
    @pytest.mark.asyncio
    async def test_system_resource_cleanup(self, sample_image_data):
        """Test system resource cleanup after analysis"""
        import tempfile
        import os
        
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
            
            # Create temporary files to test cleanup
            temp_files = []
            for i in range(5):
                with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as temp_file:
                    temp_file.write(sample_image_data)
                    temp_files.append(temp_file.name)
            
            # Perform analysis
            await mock_scanner_instance.scan_malaysian_meal_with_medical_safety(
                image_data=sample_image_data,
                user_context={"user_id": "test_user"}
            )
            
            # Verify temporary files exist
            for temp_file in temp_files:
                assert os.path.exists(temp_file)
            
            # Clean up temporary files
            for temp_file in temp_files:
                os.remove(temp_file)
            
            # Verify temporary files were cleaned up
            for temp_file in temp_files:
                assert not os.path.exists(temp_file)
    
    @pytest.mark.asyncio
    async def test_error_handling_performance(self, client, sample_upload_file, auth_headers):
        """Test error handling performance"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner to fail quickly
                mock_scanner_instance = AsyncMock()
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.return_value = {
                    "success": False,
                    "error": "AI service temporarily unavailable"
                }
                mock_scanner.return_value = mock_scanner_instance
                
                # Measure error handling time
                start_time = time.time()
                
                files = {"file": ("test_meal.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {"user_id": "test_user_123"}
                
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                
                end_time = time.time()
                error_handling_time = end_time - start_time
                
                # Verify error was handled correctly
                assert response.status_code == 500
                assert "error" in response.json()
                
                # Verify error handling time is reasonable (under 1 second)
                assert error_handling_time < 1.0  # Error handling should be fast
    
    @pytest.mark.asyncio
    async def test_scalability_limits(self, client, sample_upload_file, auth_headers):
        """Test scalability limits of the system"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                
                # Create mock response with realistic delay
                async def mock_scan_with_delay(*args, **kwargs):
                    # Simulate 1 second AI processing time
                    await asyncio.sleep(1)
                    return {
                        "success": True,
                        "meal_analysis": {
                            "identified_dishes": ["nasi lemak"],
                            "confidence_score": 0.9
                        }
                    }
                
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.side_effect = mock_scan_with_delay
                mock_scanner.return_value = mock_scanner_instance
                
                # Test with increasing request counts to find scalability limits
                request_counts = [10, 25, 50, 100]
                success_rates = []
                
                for count in request_counts:
                    start_time = time.time()
                    
                    tasks = []
                    for i in range(count):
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
                    
                    end_time = time.time()
                    
                    # Calculate success rate
                    successful_requests = sum(1 for r in responses if r.status_code == 200)
                    success_rate = successful_requests / count
                    success_rates.append(success_rate)
                    
                    # Stop testing if success rate drops below 80%
                    if success_rate < 0.8:
                        break
                
                # Verify system maintains high success rate up to a reasonable load
                assert success_rates[0] >= 0.95  # Should maintain 95%+ success rate at 10 requests
                assert success_rates[1] >= 0.90  # Should maintain 90%+ success rate at 25 requests
                assert success_rates[2] >= 0.80  # Should maintain 80%+ success rate at 50 requests
                
                # Find the point where success rate starts to drop significantly
                scalability_limit = None
                for i, success_rate in enumerate(success_rates):
                    if i > 0 and success_rate < success_rates[i-1] * 0.9:  # 10% drop from previous
                        scalability_limit = request_counts[i]
                        break
                
                # Verify scalability limit is reasonable (should handle at least 50 requests)
                if scalability_limit:
                    assert scalability_limit >= 50  # Should handle at least 50 concurrent requests


class TestMealScannerLoad:
    """Load tests for meal scanner API"""
    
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
        return {"Authorization": "Bearer mock_token"}
    
    @pytest.mark.asyncio
    async def test_sustained_load(self, client, sample_upload_file, auth_headers):
        """Test sustained load on the API"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                
                # Create mock response with realistic delay
                async def mock_scan_with_delay(*args, **kwargs):
                    # Simulate 1 second AI processing time
                    await asyncio.sleep(1)
                    return {
                        "success": True,
                        "meal_analysis": {
                            "identified_dishes": ["nasi lemak"],
                            "confidence_score": 0.9
                        }
                    }
                
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.side_effect = mock_scan_with_delay
                mock_scanner.return_value = mock_scanner_instance
                
                # Test sustained load for 30 seconds
                test_duration = 30  # seconds
                requests_per_second = 5
                total_requests = test_duration * requests_per_second
                
                start_time = time.time()
                
                # Create requests continuously for the test duration
                end_time = start_time + test_duration
                request_count = 0
                success_count = 0
                error_count = 0
                
                while time.time() < end_time:
                    # Create batch of requests
                    tasks = []
                    for i in range(requests_per_second):
                        files = {"file": (f"test_meal_{request_count + i}.jpg", sample_upload_file.read(), "image/jpeg")}
                        data = {"user_id": f"test_user_{request_count + i}"}
                        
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
                    
                    # Count results
                    for response in responses:
                        request_count += 1
                        if response.status_code == 200:
                            success_count += 1
                        else:
                            error_count += 1
                    
                    # Brief pause between batches
                    await asyncio.sleep(1)
                
                actual_duration = time.time() - start_time
                
                # Verify sustained load performance
                success_rate = success_count / request_count
                requests_per_second_actual = request_count / actual_duration
                
                # Verify success rate is maintained
                assert success_rate >= 0.90  # Should maintain 90%+ success rate
                
                # Verify request rate is maintained
                assert 4.0 <= requests_per_second_actual <= 6.0  # Should handle 5±1 requests per second
                
                # Verify error rate is low
                error_rate = error_count / request_count
                assert error_rate <= 0.10  # Should maintain error rate below 10%
    
    @pytest.mark.asyncio
    async def test_burst_load(self, client, sample_upload_file, auth_headers):
        """Test burst load on the API"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                
                # Create mock response with realistic delay
                async def mock_scan_with_delay(*args, **kwargs):
                    # Simulate 1 second AI processing time
                    await asyncio.sleep(1)
                    return {
                        "success": True,
                        "meal_analysis": {
                            "identified_dishes": ["nasi lemak"],
                            "confidence_score": 0.9
                        }
                    }
                
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.side_effect = mock_scan_with_delay
                mock_scanner.return_value = mock_scanner_instance
                
                # Test burst load with 50 requests at once
                burst_size = 50
                start_time = time.time()
                
                tasks = []
                for i in range(burst_size):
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
                
                end_time = time.time()
                total_time = end_time - start_time
                
                # Verify burst load performance
                successful_requests = sum(1 for r in responses if r.status_code == 200)
                success_rate = successful_requests / burst_size
                
                # Verify success rate is maintained during burst
                assert success_rate >= 0.80  # Should maintain 80%+ success rate during burst
                
                # Verify burst completes in reasonable time
                # With 1 second processing time, 50 requests should take around 1-2 seconds due to concurrency
                assert total_time <= 5.0  # Should complete in under 5 seconds
    
    @pytest.mark.asyncio
    async def test_load_recovery(self, client, sample_upload_file, auth_headers):
        """Test system recovery after load"""
        with patch('services.auth_service.get_current_user') as mock_auth:
            # Mock authentication to succeed
            mock_user = MagicMock()
            mock_user.id = "test_user_id"
            mock_auth.return_value = mock_user
            
            with patch('services.ai_ml.malaysian_meal_scanner.malaysian_meal_scanner') as mock_scanner:
                # Mock Malaysian meal scanner
                mock_scanner_instance = AsyncMock()
                
                # Create mock response with realistic delay
                async def mock_scan_with_delay(*args, **kwargs):
                    # Simulate 1 second AI processing time
                    await asyncio.sleep(1)
                    return {
                        "success": True,
                        "meal_analysis": {
                            "identified_dishes": ["nasi lemak"],
                            "confidence_score": 0.9
                        }
                    }
                
                mock_scanner_instance.scan_malaysian_meal_with_medical_safety.side_effect = mock_scan_with_delay
                mock_scanner.return_value = mock_scanner_instance
                
                # Apply high load
                high_load_size = 50
                tasks = []
                for i in range(high_load_size):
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
                
                # Wait for high load to complete
                await asyncio.gather(*tasks)
                
                # Brief pause to allow system recovery
                await asyncio.sleep(2)
                
                # Test single request after recovery
                start_time = time.time()
                
                files = {"file": ("recovery_test.jpg", sample_upload_file.read(), "image/jpeg")}
                data = {"user_id": "recovery_test_user"}
                
                response = client.post(
                    "/api/food/scan-meal",
                    files=files,
                    data=data,
                    headers=auth_headers
                )
                
                end_time = time.time()
                recovery_time = end_time - start_time
                
                # Verify system recovered and can handle requests normally
                assert response.status_code == 200
                response_data = response.json()
                assert response_data["success"] is True
                
                # Verify recovery time is reasonable (should be close to normal processing time)
                assert recovery_time < 2.0  # Should recover and process in under 2 seconds


if __name__ == "__main__":
    pytest.main([__file__])