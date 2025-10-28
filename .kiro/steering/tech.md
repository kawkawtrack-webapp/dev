# Technology Stack

## Frontend

- **React 18.2.0**: Functional components with hooks (no class components)
- **React Router DOM 6.3.0**: Client-side routing
- **Tailwind CSS 3.1.6**: Utility-first styling with custom theme variables
- **Framer Motion 12.23.24**: Animations and transitions
- **Recharts 3.2.1**: Data visualization
- **Lucide React 0.545.0**: Primary icon library
- **React Webcam 7.2.0**: Camera integration for meal scanning

### Build System

- **React Scripts 5.0.1**: Create React App build system
- **PostCSS & Autoprefixer**: CSS processing
- **Vite**: Alternative build tool (configured but not primary)

## Backend

- **FastAPI 0.104.1**: Modern async Python web framework
- **SQLAlchemy 2.0.23**: ORM for database operations
- **Uvicorn 0.24.0**: ASGI server
- **Pydantic**: Data validation with type hints
- **Python-Jose**: JWT authentication
- **Passlib**: Password hashing with bcrypt
- **Aiofiles 23.2.0**: Async file operations

### AI Services

- **Google Generative AI (Gemini)**: Meal recognition, analysis, AI chat and coaching features
- **Custom Emotion Detection**: Mood analysis service

### External APIs

#### Nutrition APIs (Multi-Source Integration)
- **MyNutriWeb 2.0** 🇲🇾: Official Malaysian Ministry of Health food database (FREE, no API key)
- **DietMate Malaysia** 🇲🇾: Malaysian meal planning with halal status & spice levels (FREE, no API key)
- **Open Food Facts**: 2.8M+ products worldwide with barcode support (FREE, no API key)
- **USDA FoodData Central**: 1M+ foods, best for fresh ingredients (FREE API key required)
- **FatSecret**: Fallback nutrition database (Demo mode available)
- **Unified Nutrition Service**: Smart routing to best API based on food type

#### AI Services
- **Google Generative AI (Gemini)**: Meal recognition, analysis, AI chat and coaching features
- **Custom Emotion Detection**: Mood analysis service

## Database

- **SQLite**: Default for development (kawkaw_track.db, kkt_test.db)
- **PostgreSQL**: Production option (configured in docker-compose)
- **Redis**: Caching and sessions (Docker setup)

## DevOps

- **Docker & Docker Compose**: Containerization for PostgreSQL, pgAdmin, Redis
- **GitLab CI/CD**: Configured pipeline (.gitlab-ci.yml)

## Common Commands

### Frontend Development
```bash
npm start                 # Start dev server (port 3000)
npm run build            # Production build
npm test                 # Run tests
npm run lint             # ESLint check
npm run lint:fix         # Auto-fix linting issues
npm run format           # Prettier formatting
```

### Backend Development
```bash
# From backend/ directory
python main.py                    # Start API server (port 8000)
uvicorn main:app --reload        # Start with auto-reload
python init_db.py                # Initialize database
python seed_db.py                # Seed demo data
python check_db.py               # Database health check
python test_nutrition_apis.py    # Test nutrition API integrations (includes Malaysian APIs)
```

### Nutrition API Testing
```bash
# Test all nutrition APIs
cd backend
python test_nutrition_apis.py

# Test specific endpoints
curl "http://localhost:8000/api/food/malaysian/search/nasi%20lemak"
curl "http://localhost:8000/api/food/search-nutrition?query=chicken"
curl "http://localhost:8000/api/food/barcode/3017620422003"
```

### Quick Start
```bash
# Windows
START-APP.bat            # Auto-setup and start both servers

# Manual start
# Terminal 1: cd backend && python main.py
# Terminal 2: npm start
```

### Docker
```bash
docker-compose up -d     # Start PostgreSQL, pgAdmin, Redis
docker-compose down      # Stop services
docker-compose logs -f   # View logs
```

## Environment Variables

### Frontend (.env)
- `VITE_GEMINI_API_KEY`: Google Gemini API key
- `VITE_API_BASE_URL`: Backend API URL (default: http://localhost:8000)

### Backend (backend/.env)
- `DATABASE_URL`: Database connection string
- `SECRET_KEY`: JWT secret key
- `GEMINI_API_KEY`: Google Gemini API key
- `USDA_API_KEY`: USDA FoodData Central API key (optional, free from https://fdc.nal.usda.gov/api-key-signup.html)
- `DEBUG`: Enable debug mode (True/False)
- `UPLOAD_DIR`: File upload directory
- Feature flags: `FEATURE_EMOTION_DETECTION`, `FEATURE_FOOD_SCANNER`, etc.

**Note:** Malaysian APIs (MyNutriWeb, DietMate) and Open Food Facts work without API keys!

## API Documentation

- Interactive docs: http://localhost:8000/docs (Swagger UI)
- Alternative docs: http://localhost:8000/redoc (ReDoc)
- Health check: http://localhost:8000/ping

### Nutrition API Endpoints

#### Malaysian Food Endpoints 🇲🇾
- `GET /api/food/malaysian/search/{query}` - Search Malaysian foods
- `GET /api/food/malaysian/recommendations` - Get meal recommendations
- `GET /api/food/malaysian/popular` - Get popular Malaysian foods

#### International Food Endpoints 🌍
- `POST /api/food/search-nutrition` - Smart search (auto-routes to best API)
- `GET /api/food/search-all/{query}` - Search all databases
- `GET /api/food/barcode/{barcode}` - Lookup by barcode
- `POST /api/food/compare-foods` - Compare multiple foods

### Documentation Files
- `MEAL_SCANNER_API_INTEGRATION.md` - Complete API integration guide
- `MALAYSIAN_FOOD_API_GUIDE.md` - Malaysian-specific features
- `API_TESTING_GUIDE.md` - Testing instructions
- `QUICK_START_NUTRITION_APIS.md` - Quick start guide
- `IMPLEMENTATION_SUMMARY.md` - Implementation overview
