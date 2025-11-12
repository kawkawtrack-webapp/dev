# KawKaw Track

A comprehensive health and nutrition tracking application with AI-powered meal scanning, Malaysian food recognition, and personalized health insights.

## Features

### 🍽 AI-Powered Meal Scanner
- **Image Recognition**: Advanced AI analysis of food images using Google Gemini
- **Malaysian Food Database**: Specialized recognition of Malaysian dishes with cultural context
- **Nutritional Analysis**: Comprehensive breakdown of calories, macronutrients, and micronutrients
- **Health Scoring**: Intelligent health assessment with personalized recommendations
- **Allergen Detection**: Automatic identification of potential allergens
- **Portion Estimation**: AI-powered portion size estimation

### 🇲🇾 Malaysian Food Specialization
- **Local Food Recognition**: Extensive database of Malaysian dishes (Nasi Lemak, Char Kway Teow, Laksa, etc.)
- **Cultural Context**: Traditional preparation methods and cultural significance
- **Halal Compliance**: Automatic halal status detection for Malaysian foods
- **Spice Level Detection**: Identification of spice levels for dietary preferences
- **Regional Variations**: Recognition of regional Malaysian food styles

### 📊 Comprehensive Nutrition Tracking
- **Multi-Source Nutrition Data**: Integration with international and Malaysian nutrition databases
- **Meal Timing**: Automatic detection of meal types (breakfast, lunch, dinner, snack)
- **Dietary Preferences**: Support for various dietary restrictions and preferences
- **Health Goals**: Personalized recommendations based on user health objectives
- **Progress Tracking**: Long-term nutrition and health trend monitoring

### 🏥‍♂️ Health & Fitness Integration
- **Exercise Tracking**: Log physical activities and calorie expenditure
- **Weight Management**: Track weight changes and body composition
- **Health Insights**: AI-powered health coaching and recommendations
- **Goal Setting**: Personalized health and fitness goal creation
- **Progress Visualization**: Charts and graphs for health trends

### 📱 Cross-Platform Support
- **Web Application**: Responsive web interface for desktop and mobile
- **Mobile Optimized**: Enhanced experience for iOS and Android devices
- **Camera Integration**: Direct camera access for meal scanning
- **Offline Support**: Basic functionality available without internet connection

## Technology Stack

### Frontend
- **React**: Modern JavaScript library for user interface
- **Tailwind CSS**: Utility-first CSS framework for styling
- **Lucide Icons**: Comprehensive icon library
- **State Management**: React hooks and context for state management
- **Progressive Web App**: PWA capabilities for mobile experience

### Backend
- **FastAPI**: Modern Python web framework for APIs
- **SQLAlchemy**: ORM for database operations
- **PostgreSQL**: Primary database for data storage
- **Redis**: Caching and session management
- **Pydantic**: Data validation and serialization

### AI & Machine Learning
- **Google Gemini AI**: Primary AI service for image recognition
- **LangChain**: Framework for AI application development
- **Computer Vision**: Advanced image processing and analysis
- **Natural Language Processing**: Text analysis for food descriptions

### External Integrations
- **Edamam Nutrition**: International nutrition database
- **Malaysian Food Database**: Local Malaysian food nutrition data
- **API Ninjas**: Supplemental nutrition data provider
- **Open Food Facts**: Crowdsourced nutrition database

## Getting Started

### Prerequisites
- Node.js 16+ and npm
- Python 3.8+ and pip
- PostgreSQL database
- Redis server
- Google Gemini API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/kawkawtrack-webapp/dev.git
   cd kkt-web
   ```

2. **Install frontend dependencies**
   ```bash
   npm install
   ```

3. **Install backend dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Frontend (.env)
   VITE_API_URL=http://localhost:8000
   VITE_GEMINI_API_KEY=your_gemini_api_key
   
   # Backend (.env)
   DATABASE_URL=postgresql://user:password@localhost/kawkawtrack
   REDIS_URL=redis://localhost:6379
   GEMINI_API_KEY=your_gemini_api_key
   EDAMAM_APP_ID=your_edamam_app_id
   EDAMAM_APP_KEY=your_edamam_app_key
   ```

5. **Set up databases**
   ```bash
   # Create PostgreSQL database
   createdb kawkawtrack
   
   # Run database migrations
   cd backend
   alembic upgrade head
   ```

6. **Start the development servers**
   ```bash
   # Start backend (Terminal 1)
   cd backend
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   
   # Start frontend (Terminal 2)
   npm run dev
   ```

7. **Access the application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Project Structure

```
kkt-web/
├── src/                          # Frontend React application
│   ├── components/               # Reusable React components
│   │   ├── MealScanner.jsx    # Meal scanner component
│   │   ├── common/            # Common UI components
│   │   └── layout/            # Layout components
│   ├── pages/                   # Page components
│   │   ├── MealScannerPage.jsx # Main meal scanner page
│   │   └── ...               # Other pages
│   ├── services/                # Frontend services
│   │   ├── geminiService.js  # Gemini AI service
│   │   ├── nutritionApiService.js # Nutrition API service
│   │   └── ...             # Other services
│   ├── utils/                   # Utility functions
│   └── styles/                  # CSS and styling
├── backend/                       # Backend FastAPI application
│   ├── routers/                  # API route definitions
│   │   ├── food.py           # Food and nutrition endpoints
│   │   └── ...               # Other routers
│   ├── services/                 # Business logic services
│   │   ├── ai_ml/           # AI and ML services
│   │   │   ├── gemini_meal_recognition.py # Gemini AI service
│   │   │   ├── malaysian_meal_scanner.py # Malaysian meal scanner
│   │   │   └── ...         # Other AI services
│   │   ├── nutrition/        # Nutrition services
│   │   │   ├── unified_nutrition_service.py # Unified nutrition service
│   │   │   ├── malaysian_food_database.py # Malaysian food DB
│   │   │   └── ...       # Other nutrition services
│   │   └── ...             # Other services
│   ├── models/                   # Database models
│   ├── middleware/               # Custom middleware
│   ├── utils/                   # Utility functions
│   └── tests/                    # Test suite
│       ├── test_meal_scanner_unit.py # Unit tests
│       ├── test_meal_scanner_integration.py # Integration tests
│       ├── test_meal_scanner_api.py # API tests
│       ├── test_meal_scanner_performance.py # Performance tests
│       └── ...               # Other test files
├── docs/                          # Documentation
│   ├── MEAL_SCANNER_DEBUG_REPORT.md # Debug report
│   ├── MEAL_SCANNER_TECHNICAL_GUIDE.md # Technical guide
│   └── ...                  # Other documentation
└── README.md                      # This file
```

## API Documentation

### Meal Scanner API

#### Scan Meal
```http
POST /api/food/scan-meal
Content-Type: multipart/form-data
Authorization: Bearer <token>

Parameters:
- file: Image file (required)
- user_id: User ID (optional)
- notes: Additional notes (optional)
- timestamp: ISO timestamp (optional)

Response:
{
  "success": true,
  "data": {
    "detected_foods": [...],
    "total_nutrition": {...},
    "health_analysis": {...},
    "health_insights": {...},
    "meal_context": {...},
    "enhancement_stats": {...},
    "practical_suggestions": [...],
    "medical_safety": {...},
    "cultural_insights": {...},
    "seasonal_insights": {...}
  },
  "message": "Enhanced meal analysis completed with Malaysian cultural context"
}
```

#### Search Nutrition
```http
GET /api/food/search-nutrition?query=<food_name>&food_type=<type>

Response:
{
  "success": true,
  "data": {
    "name": "Food name",
    "nutrition": {...},
    "is_malaysian_food": true,
    "source": "Database name"
  }
}
```

### Authentication API

#### User Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password"
}

Response:
{
  "success": true,
  "data": {
    "access_token": "jwt_token",
    "user": {...}
  }
}
```

## Testing

### Running Tests

1. **Backend Tests**
   ```bash
   cd backend
   python -m pytest tests/ -v
   ```

2. **Frontend Tests**
   ```bash
   npm test
   ```

3. **Test Coverage**
   ```bash
   # Backend with coverage
   cd backend
   python -m pytest tests/ --cov=. --cov-report=html
   
   # Frontend with coverage
   npm run test:coverage
   ```

### Test Categories

- **Unit Tests**: Individual component testing
- **Integration Tests**: Service interaction testing
- **API Tests**: Endpoint contract testing
- **Performance Tests**: Load and scalability testing

For detailed testing information, see [MEAL_SCANNER_DEBUG_REPORT.md](MEAL_SCANNER_DEBUG_REPORT.md) and [MEAL_SCANNER_TECHNICAL_GUIDE.md](MEAL_SCANNER_TECHNICAL_GUIDE.md).

## Deployment

### Production Deployment

1. **Environment Setup**
   ```bash
   # Production environment variables
   NODE_ENV=production
   DATABASE_URL=postgresql://user:password@prod-db/kawkawtrack
   REDIS_URL=redis://prod-redis:6379
   GEMINI_API_KEY=production_gemini_key
   ```

2. **Build Frontend**
   ```bash
   npm run build
   ```

3. **Deploy Backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

4. **Configure Web Server**
   ```nginx
   # Nginx configuration example
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://localhost:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
       
       location /static/ {
           alias /path/to/frontend/dist/;
       }
   }
   ```

### Docker Deployment

1. **Build Docker Image**
   ```bash
   docker build -t kawkawtrack .
   ```

2. **Run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

## Contributing

We welcome contributions to KawKaw Track! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Workflow

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style

- **Frontend**: ESLint + Prettier configuration
- **Backend**: Black + isort formatting
- **Commits**: Conventional commit messages

### Testing Requirements

- All new features must include tests
- Maintain test coverage above 80%
- All tests must pass before merging

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

- **Documentation**: [MEAL_SCANNER_TECHNICAL_GUIDE.md](MEAL_SCANNER_TECHNICAL_GUIDE.md)
- **Debug Report**: [MEAL_SCANNER_DEBUG_REPORT.md](MEAL_SCANNER_DEBUG_REPORT.md)
- **Issues**: [GitHub Issues](https://github.com/kawkawtrack-webapp/dev/issues)
- **Discussions**: [GitHub Discussions](https://github.com/kawkawtrack-webapp/dev/discussions)

## Acknowledgments

- **Google Gemini AI** for providing the image recognition capabilities
- **Edamam** for nutrition database access
- **Malaysian Food Database** contributors for cultural food data
- **Open Food Facts** community for crowdsourced nutrition data

## Changelog

See [CHANGELOG_MEAL_SCANNER.md](CHANGELOG_MEAL_SCANNER.md) for a detailed history of changes.

---

**KawKaw Track** - Your comprehensive health and nutrition companion 🍽🇲🇾

Development repository: https://github.com/kawkawtrack-webapp/dev/tree/main
