# Meal Scanner Test Suite

This directory contains a comprehensive test suite for the meal scanner API, designed to ensure the reliability, performance, and correctness of the Malaysian meal scanning functionality.

## Test Structure

The test suite is organized into several categories:

### 1. Unit Tests (`test_meal_scanner_unit.py`)
Tests for individual components and services in isolation:
- Malaysian Meal Scanner Service
- Gemini Meal Recognition Service
- Image Service
- Unified Nutrition Service

### 2. Integration Tests (`test_meal_scanner_integration.py`)
Tests for service communication and data flow:
- Malaysian meal scanner to Gemini AI integration
- Gemini meal recognition to Edamam API integration
- Image service to file system integration
- Nutrition service API routing logic
- End-to-end meal scanning workflow
- Concurrent request handling
- Service retry mechanism

### 3. API Contract Tests (`test_meal_scanner_api.py`)
Tests for API endpoints and request/response validation:
- Endpoint existence and HTTP method validation
- Authentication requirements
- Request validation (file type, size)
- Response format validation
- Error handling and propagation
- Malaysian dish detection
- Optional parameter handling
- Concurrent request handling
- Response time measurement

### 4. Performance and Load Tests (`test_meal_scanner_performance.py`)
Tests for system performance under various conditions:
- Image processing performance
- AI analysis performance
- Nutrition service performance
- Concurrent request performance
- Memory usage during analysis
- API response time under load
- System resource cleanup
- Error handling performance
- Scalability limits
- Sustained load testing
- Burst load testing
- Load recovery testing

### 5. Malaysian Nutrition Tests (`test_malaysian_nutrition.py`)
Tests specific to Malaysian nutrition context:
- Malaysian food detection
- Cultural context analysis
- Seasonal ingredient insights
- Medical safety checks
- Practical Malaysian suggestions

## Test Fixtures and Mock Data (`fixtures.py`)

Reusable test data and mock objects:
- Sample image data of various sizes
- Mock Malaysian meal analysis data
- Mock Gemini analysis data
- Mock nutrition data
- Mock user context data
- Mock authentication headers
- Lists of Malaysian dishes and ingredients
- Mock service factories

## Test Configuration (`pytest.ini`)

Configuration for pytest test runner:
- Test discovery patterns
- Output options
- Test markers for categorization
- Coverage configuration
- Parallel execution settings

## Test Runner (`run_tests.py`)

Convenient script to run different test suites:
- Run specific test types (unit, integration, api, performance)
- Generate coverage reports
- Verbose output option
- Test result summary

## Running Tests

### Prerequisites

1. Install test dependencies:
```bash
pip install pytest pytest-asyncio pytest-cov pytest-mock
```

2. Set up environment variables:
```bash
export GEMINI_API_KEY=your_gemini_api_key
export EDAMAM_APP_ID=your_edamam_app_id
export EDAMAM_APP_KEY=your_edamam_app_key
```

### Running All Tests

```bash
cd backend
python tests/run_tests.py --type all --coverage
```

### Running Specific Test Types

```bash
# Unit tests only
python tests/run_tests.py --type unit

# Integration tests only
python tests/run_tests.py --type integration

# API contract tests only
python tests/run_tests.py --type api

# Performance tests only
python tests/run_tests.py --type performance

# Malaysian nutrition tests only
python tests/run_tests.py --type malaysian
```

### Running Tests with Coverage

```bash
python tests/run_tests.py --type all --coverage
```

### Running Tests with Verbose Output

```bash
python tests/run_tests.py --type all --verbose
```

## Test Markers

The test suite uses pytest markers to categorize tests:

- `@pytest.mark.unit`: Unit tests for individual components
- `@pytest.mark.integration`: Integration tests for service communication
- `@pytest.mark.api`: API contract tests for endpoints
- `@pytest.mark.performance`: Performance and load tests
- `@pytest.mark.slow`: Tests that take more than 1 second to run
- `@pytest.mark.malaysian`: Tests specific to Malaysian food context
- `@pytest.mark.image_processing`: Tests for image processing functionality
- `@pytest.mark.nutrition`: Tests for nutrition analysis functionality
- `@pytest.mark.ai`: Tests for AI/ML services

### Running Tests by Marker

```bash
# Run only unit tests
pytest -m unit

# Run only performance tests
pytest -m performance

# Run only Malaysian-specific tests
pytest -m malaysian

# Skip slow tests
pytest -m "not slow"
```

## Test Coverage

The test suite aims for comprehensive coverage of:
- Malaysian meal scanner functionality
- Image processing and validation
- AI/ML service integration
- Nutrition data aggregation
- API endpoint contracts
- Error handling and edge cases
- Performance under load

Coverage reports are generated in HTML format in the `htmlcov` directory.

## Continuous Integration

For CI/CD pipelines, use the following command:

```bash
cd backend
python tests/run_tests.py --type all --coverage
```

The test runner will exit with code 0 if all tests pass, or 1 if any tests fail.

## Test Data

The test suite includes a variety of test data:
- Sample images of different sizes and formats
- Malaysian food names and ingredients
- Mock API responses
- User context scenarios
- Error scenarios

## Mock Services

The test suite uses mock services to:
- Isolate components under test
- Avoid external API dependencies
- Simulate various response scenarios
- Control test conditions precisely

## Malaysian Context

Special attention is given to Malaysian context in tests:
- Malaysian dish detection
- Cultural food insights
- Seasonal ingredient availability
- Halal dietary requirements
- Local ingredient names
- Malaysian cooking methods

## Performance Benchmarks

The performance tests include benchmarks for:
- Image processing time (under 5 seconds)
- AI analysis time (under 10 seconds)
- API response time (under 5 seconds)
- Concurrent request handling (maintain 90%+ success rate)
- Memory usage (under 100MB increase)
- Scalability limits (handle at least 50 concurrent requests)

## Error Scenarios

The test suite covers various error scenarios:
- Invalid image formats
- Oversized images
- API service failures
- Network timeouts
- Authentication errors
- Malformed responses

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed
2. **Authentication Failures**: Check environment variables
3. **Timeout Errors**: Increase timeout values in pytest.ini
4. **Coverage Issues**: Ensure tests are discovering all modules

### Debugging Tests

Run tests with verbose output for detailed information:

```bash
pytest -v -s tests/test_meal_scanner_unit.py::TestMalaysianMealScanner::test_scan_malaysian_meal_with_medical_safety_success
```

## Contributing

When adding new tests:
1. Follow the existing naming conventions
2. Use appropriate test markers
3. Include both positive and negative test cases
4. Add fixtures to `fixtures.py` if reusable
5. Update this README with new test information

## Test Results

Test results should include:
- Number of tests run
- Number of tests passed
- Number of tests failed
- Test execution time
- Coverage percentage
- Any errors or warnings