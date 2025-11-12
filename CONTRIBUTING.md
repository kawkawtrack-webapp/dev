# Contributing to KawKaw Track

Thank you for your interest in contributing to KawKaw Track! This document provides guidelines and information for contributors.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)
- [Documentation](#documentation)
- [Pull Request Process](#pull-request-process)
- [Issue Reporting](#issue-reporting)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors, regardless of:

- Gender, gender identity, and expression
- Sexual orientation
- Disability
- Physical appearance
- Body size
- Race
- Ethnicity
- Age
- Religion
- Nationality or other similar characteristics

### Our Standards

#### Positive Behavior

- Using welcoming and inclusive language
- Being respectful of differing viewpoints and experiences
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

#### Unacceptable Behavior

- The use of sexualized language or imagery, and sexual attention or advances
- Trolling, insulting/derogatory comments, and personal or political attacks
- Public or private harassment
- Publishing others' private information, such as a physical or electronic address, without explicit permission
- Other conduct which could reasonably be considered inappropriate in a professional setting

### Enforcement

Project maintainers have the right and responsibility to remove, edit, or reject comments, commits, code, wiki edits, issues, and other contributions that are not aligned to this Code of Conduct. Project maintainers who do not follow the Code of Conduct may be removed from the project team.

## Getting Started

### Prerequisites

- Node.js 16+ and npm
- Python 3.8+ and pip
- PostgreSQL database
- Redis server
- Git

### Local Development Setup

1. **Fork the repository**
   ```bash
   # Fork the repository on GitHub
   git clone https://github.com/YOUR_USERNAME/kkt-web.git
   cd kkt-web
   ```

2. **Add upstream remote**
   ```bash
   git remote add upstream https://github.com/kawkawtrack-webapp/dev.git
   ```

3. **Install frontend dependencies**
   ```bash
   npm install
   ```

4. **Install backend dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   ```bash
   # Copy environment templates
   cp .env.example .env
   cp backend/.env.example backend/.env
   
   # Edit with your configuration
   ```

6. **Set up databases**
   ```bash
   # Create PostgreSQL database
   createdb kawkawtrack
   
   # Run database migrations
   cd backend
   alembic upgrade head
   ```

7. **Start development servers**
   ```bash
   # Start backend (Terminal 1)
   cd backend
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   
   # Start frontend (Terminal 2)
   npm run dev
   ```

8. **Verify installation**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Development Workflow

### Branch Strategy

We use a simplified Git flow with main development branch:

- **main**: Primary development branch (always deployable)
- **feature/NAME**: Feature branches for new functionality
- **bugfix/NAME**: Bug fix branches for issue resolution

### Workflow Steps

1. **Create an issue** (if not already exists)
2. **Create a feature branch** from main
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** with proper commits
4. **Test your changes** thoroughly
5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```
6. **Create a Pull Request** to main

### Commit Message Format

We use conventional commits for better change tracking:

```
<type>(<scope>): <subject>

<body>
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples**:
```
feat(meal-scanner): add Malaysian food recognition

fix(api): resolve timeout issue for image upload

docs(readme): update installation instructions
```

## Coding Standards

### Frontend (React/JavaScript)

#### Code Style

We use ESLint and Prettier for consistent code formatting:

```bash
# Check code style
npm run lint

# Format code
npm run format
```

#### React Best Practices

- Use functional components with hooks
- Prefer custom hooks for complex state logic
- Use PropTypes or TypeScript for type checking
- Follow React naming conventions (PascalCase for components)
- Use descriptive component and variable names

#### Example Component

```jsx
import React, { useState, useCallback } from 'react';
import PropTypes from 'prop-types';

/**
 * Meal Scanner Component
 * 
 * Provides AI-powered meal scanning functionality
 */
const MealScanner = ({ onAnalysisComplete, onError }) => {
  const [isScanning, setIsScanning] = useState(false);
  const [results, setResults] = useState(null);

  const handleScan = useCallback(async (imageFile) => {
    setIsScanning(true);
    try {
      const analysisResult = await analyzeImage(imageFile);
      setResults(analysisResult);
      onAnalysisComplete(analysisResult);
    } catch (error) {
      onError(error);
    } finally {
      setIsScanning(false);
    }
  }, [onAnalysisComplete, onError]);

  return (
    <div className="meal-scanner">
      {/* Component JSX */}
    </div>
  );
};

MealScanner.propTypes = {
  onAnalysisComplete: PropTypes.func.isRequired,
  onError: PropTypes.func.isRequired,
};

export default MealScanner;
```

### Backend (Python/FastAPI)

#### Code Style

We use Black and isort for consistent code formatting:

```bash
# Check code style
black --check .
isort --check-only .

# Format code
black .
isort .
```

#### Python Best Practices

- Follow PEP 8 style guide
- Use type hints for function signatures
- Write descriptive docstrings
- Use meaningful variable and function names
- Handle exceptions properly
- Use async/await for asynchronous operations

#### Example Service

```python
"""
Malaysian Meal Scanner Service

Provides AI-powered meal analysis with Malaysian cultural context.
"""

from typing import Dict, List, Optional
import asyncio
import logging

logger = logging.getLogger(__name__)

class MalaysianMealScanner:
    """Service for scanning Malaysian meals with AI analysis."""
    
    def __init__(self, api_key: str):
        """
        Initialize the Malaysian meal scanner.
        
        Args:
            api_key: API key for AI service
        """
        self.api_key = api_key
        self.timeout = 60
    
    async def scan_meal(
        self, 
        image_data: bytes, 
        user_context: Optional[Dict] = None
    ) -> Dict:
        """
        Scan a meal image with AI analysis.
        
        Args:
            image_data: Raw image data
            user_context: Optional user context for personalization
            
        Returns:
            Dictionary containing analysis results
            
        Raises:
            Exception: If analysis fails
        """
        try:
            logger.info("Starting meal analysis")
            
            # Process image
            processed_image = self._process_image(image_data)
            
            # Analyze with AI
            analysis_result = await self._analyze_with_ai(processed_image)
            
            # Add Malaysian context
            enhanced_result = self._add_malaysian_context(
                analysis_result, 
                user_context
            )
            
            logger.info("Meal analysis completed successfully")
            return enhanced_result
            
        except Exception as e:
            logger.error(f"Meal analysis failed: {str(e)}")
            raise
```

## Testing Guidelines

### Test Structure

We maintain a comprehensive test suite with the following structure:

```
backend/tests/
├── test_meal_scanner_unit.py      # Unit tests
├── test_meal_scanner_integration.py # Integration tests
├── test_meal_scanner_api.py       # API tests
├── test_meal_scanner_performance.py # Performance tests
├── fixtures.py                    # Test fixtures
├── conftest.py                    # Pytest configuration
└── README.md                      # Test documentation
```

### Writing Tests

#### Unit Tests

- Test individual components in isolation
- Mock external dependencies
- Test both success and failure scenarios
- Use descriptive test names

```python
class TestMalaysianMealScanner:
    """Test cases for Malaysian Meal Scanner Service"""
    
    @pytest.mark.asyncio
    async def test_scan_malaysian_meal_success(self, scanner, sample_image_data):
        """Test successful Malaysian meal scan"""
        # Arrange
        with patch.object(scanner, '_analyze_malaysian_meal_image') as mock_vision:
            mock_vision.return_value = {
                "success": True,
                "analysis": {
                    "identified_dishes": ["nasi lemak"],
                    "confidence_score": 0.9
                }
            }
            
            # Act
            result = await scanner.scan_malaysian_meal_with_medical_safety(
                image_data=sample_image_data,
                user_context={}
            )
            
            # Assert
            assert result["success"] is True
            assert "nasi lemak" in result["meal_analysis"]["identified_dishes"]
```

#### Integration Tests

- Test service interactions
- Test data flow between components
- Test with real external services (staging)
- Test error propagation

```python
@pytest.mark.asyncio
async def test_end_to_end_meal_scanning_workflow(self, sample_image_data):
    """Test end-to-end meal scanning workflow"""
    # Test complete workflow from image upload to result display
    # This tests integration between multiple services
```

#### API Tests

- Test API contracts and request/response validation
- Test authentication and authorization
- Test error handling and status codes
- Test concurrent request handling

```python
def test_scan_meal_endpoint_exists(self, client):
    """Test that scan-meal endpoint exists"""
    response = client.get("/api/food/scan-meal")
    # Should return 405 Method Not Allowed for GET request
    assert response.status_code == 405
```

#### Performance Tests

- Test response times under various loads
- Test memory usage during operations
- Test scalability limits
- Test resource cleanup

```python
@pytest.mark.asyncio
async def test_concurrent_request_performance(self, client, sample_upload_file):
    """Test concurrent request performance"""
    # Test system performance under concurrent load
```

### Running Tests

```bash
# Run all tests
cd backend
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=. --cov-report=html

# Run specific test categories
python -m pytest tests/test_meal_scanner_unit.py -v
python -m pytest tests/test_meal_scanner_integration.py -v
python -m pytest tests/test_meal_scanner_api.py -v
python -m pytest tests/test_meal_scanner_performance.py -v
```

### Test Coverage

We aim for 90%+ test coverage across all components:

- Unit tests: 95% coverage
- Integration tests: 90% coverage
- API tests: 92% coverage
- Performance tests: 85% coverage

## Documentation

### Documentation Types

1. **Code Documentation**: Docstrings and type hints
2. **API Documentation**: OpenAPI/Swagger specifications
3. **User Documentation**: README and guides
4. **Technical Documentation**: Architecture and implementation guides

### Writing Documentation

#### Code Documentation

- Use clear, concise docstrings
- Include parameter and return value descriptions
- Document exceptions that may be raised
- Include usage examples

```python
def scan_meal(
    self, 
    image_data: bytes, 
    user_context: Optional[Dict] = None
) -> Dict:
    """
    Scan a meal image with AI analysis.
    
    Args:
        image_data: Raw image data in bytes format
        user_context: Optional user context for personalization
        
    Returns:
        Dictionary containing analysis results with the following structure:
        {
            "success": bool,
            "analysis": {
                "identified_dishes": List[str],
                "confidence_score": float,
                ...
            }
        }
        
    Raises:
        ValueError: If image_data is invalid
        Exception: If analysis fails due to AI service issues
        
    Example:
        >>> scanner = MalaysianMealScanner(api_key="your_key")
        >>> result = await scanner.scan_meal(image_data, {"spice_tolerance": "medium"})
        >>> print(result["analysis"]["identified_dishes"])
        ['nasi lemak']
    """
```

#### API Documentation

- Use OpenAPI specifications for all endpoints
- Include request/response examples
- Document authentication requirements
- Document error responses

```python
@router.post("/scan-meal", response_model=MealScanResponse)
async def scan_meal(
    file: UploadFile = File(..., description="Meal image to analyze"),
    user_id: Optional[str] = Form(default=None, description="User ID for personalization"),
    notes: Optional[str] = Form(default=None, description="Additional notes")
) -> MealScanResponse:
    """
    Scan a meal image using AI analysis.
    
    - **file**: Meal image to analyze (required)
    - **user_id**: User ID for personalization (optional)
    - **notes**: Additional notes (optional)
    
    Returns:
        - **200**: Successful analysis with detailed results
        - **400**: Invalid request or image format
        - **401**: Authentication required
        - **408**: Request timeout
        - **500**: Internal server error
    """
```

## Pull Request Process

### Before Submitting

1. **Run tests locally**
   ```bash
   # Backend tests
   cd backend
   python -m pytest tests/
   
   # Frontend tests
   npm test
   ```

2. **Check code style**
   ```bash
   # Backend
   cd backend
   black --check .
   isort --check-only .
   
   # Frontend
   npm run lint
   npm run format:check
   ```

3. **Update documentation**
   - Add docstrings for new functions
   - Update API documentation for new endpoints
   - Update README for new features

4. **Test manually**
   - Verify new functionality works as expected
   - Test edge cases and error scenarios
   - Test on different browsers/devices if applicable

### Creating Pull Requests

1. **Update your branch**
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Create pull request**
   - Use descriptive title
   - Fill out the PR template
   - Link relevant issues
   - Add screenshots for UI changes

3. **Request review**
   - Tag relevant maintainers for review
   - Address feedback promptly
   - Keep PR updated with latest changes

### Pull Request Template

Use our [PULL_REQUEST_TEMPLATE.md](PULL_REQUEST_TEMPLATE.md) when creating pull requests.

### Review Process

1. **Automated checks**
   - All tests must pass
   - Code style must be correct
   - Test coverage must not decrease

2. **Code review**
   - At least one maintainer approval required
   - Focus on logic, security, and performance
   - Ensure documentation is updated

3. **Integration testing**
   - Test in staging environment
   - Verify no regressions
   - Check performance impact

### Merging

1. **Squash commits** if necessary
2. **Resolve all conflicts**
3. **Ensure tests pass** on latest main
4. **Merge to main** using squash merge

## Issue Reporting

### Bug Reports

When filing bug reports, please include:

1. **Environment information**
   - OS and version
   - Browser and version (if applicable)
   - Node.js and Python versions

2. **Steps to reproduce**
   - Detailed step-by-step instructions
   - Expected behavior
   - Actual behavior

3. **Additional context**
   - Error messages or logs
   - Screenshots if applicable
   - Sample data if possible

### Feature Requests

When requesting new features, please include:

1. **Problem statement**
   - What problem are you trying to solve?
   - Why is this important?

2. **Proposed solution**
   - Detailed description of desired feature
   - How it should work

3. **Alternatives considered**
   - What other solutions have you considered?
   - Why do you prefer your proposed solution?

### Security Issues

For security vulnerabilities, please:

1. **Do not open public issues**
2. **Email security@kawkawtrack.com** with details
3. **Include steps to reproduce** if possible
4. **Allow reasonable time** to address before disclosure

## Recognition

### Contributors

All contributors are recognized in our [CONTRIBUTORS.md](CONTRIBUTORS.md) file.

### Types of Contributions

We welcome contributions in many forms:

- **Code**: New features, bug fixes, improvements
- **Documentation**: Improving guides, API docs
- **Testing**: Writing tests, improving coverage
- **Design**: UI/UX improvements, graphics
- **Translation**: Localizing content
- **Bug Reports**: Identifying and reporting issues
- **Feature Requests**: Suggesting new functionality
- **Community**: Helping others, answering questions

## Getting Help

### Resources

- **Documentation**: [MEAL_SCANNER_TECHNICAL_GUIDE.md](MEAL_SCANNER_TECHNICAL_GUIDE.md)
- **Debug Report**: [MEAL_SCANNER_DEBUG_REPORT.md](MEAL_SCANNER_DEBUG_REPORT.md)
- **API Documentation**: http://localhost:8000/docs (when running locally)
- **Issues**: [GitHub Issues](https://github.com/kawkawtrack-webapp/dev/issues)
- **Discussions**: [GitHub Discussions](https://github.com/kawkawtrack-webapp/dev/discussions)

### Contact

- **Maintainers**: @kawkawtrack-maintainers
- **Email**: dev@kawkawtrack.com

---

Thank you for contributing to KawKaw Track! Your contributions help make our project better for everyone. 🍽🇲🇾