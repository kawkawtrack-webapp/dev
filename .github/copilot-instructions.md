# KawKawTrack AI Assistant Instructions

This guide helps AI agents understand key patterns and workflows in the KawKawTrack codebase, a nutrition tracking application that uses computer vision and AI to analyze meals.

## Architecture Overview

- **Frontend**: React + Vite application with TailwindCSS for styling (`src/`)
  - Key features: 
    - Real-time video capture and processing using `react-webcam`
    - Interactive nutrition tracking dashboards
    - Data visualization with ECharts and Recharts
    - Animation-rich UI with Framer Motion
  - Component structure follows feature-based organization:
    - `src/components/video/` - Video capture components
    - `src/components/charts/` - Data visualization
    - `src/components/auth/` - Authentication UI
    - `src/components/nutrition/` - Meal tracking interface

- **Backend**: FastAPI service (`backend/`)
  - JWT-based authentication with 30-min token expiry
  - PostgreSQL database (v16) with SQLAlchemy ORM
  - Key service patterns:
    - Composite meal service for orchestrating AI analysis
    - Modular nutrition services with fallback providers
    - Asynchronous image processing pipeline

- **Infrastructure**: Docker-based development environment
  - PostgreSQL 16 (port 5432)
  - Redis for caching (port 6379)
  - pgAdmin for database management (port 5050)

## Key Development Workflows

### Prerequisites
- Docker Desktop
- Python 3.11+
- Node.js 18+
- Google Cloud SDK (for AI features)
- PostgreSQL client tools

### Environment Setup

1. **Google Cloud Setup**:
   ```bash
   # Install Google Cloud SDK
   winget install --id Google.CloudSDK

   # Login with your premium account
   gcloud auth login
   gcloud auth application-default login

   # Configure project
   gcloud config set project YOUR_PROJECT_ID
   ```

2. **Environment Variables**:
   Create `.env` file in project root:
   ```bash
   # Database Configuration
   DATABASE_URL=postgresql://kkt_user:kkt_password123@localhost:5432/kktweb_app
   
   # Google API Configuration
   GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/credentials.json
   GOOGLE_API_KEY=your_api_key
   
   # JWT Configuration
   SECRET_KEY=your-secret-key
   ALGORITHM=HS256
   
   # LangChain Configuration
   LANGCHAIN_API_KEY=your_langchain_key
   LANGCHAIN_PROJECT_ID=your_project_id
   
   # Copy to backend/.env
   cp .env backend/.env
   ```

3. **PostgreSQL Setup**:
   ```sql
   -- Connect to PostgreSQL
   psql -U kkt_user -d kktweb_app
   
   -- Verify connection
   SELECT version();
   
   -- Create extensions
   CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
   CREATE EXTENSION IF NOT EXISTS "pgvector";  -- For LangChain embeddings
   ```

4. **Dependencies Installation**:
   ```bash
   # Frontend
   npm install

   # Backend
   python -m venv env
   .\env\Scripts\Activate
   
   # Install core dependencies
   pip install -r backend/requirements.txt
   
   # Install AI/ML dependencies
   pip install langchain langchain-google-genai google-generativeai psycopg2-binary
   ```

2. Start Infrastructure:
   ```bash
   # Start Docker services (PostgreSQL, Redis, pgAdmin)
   ./start-docker-desktop.bat
   ./start-postgres.bat
   
   # Initialize database
   python setup_postgres.py
   python backend/init_db.py
   ```

3. Start Services:
   ```bash
   # Terminal 1: Backend server
   cd backend
   python run_server.py
   
   # Terminal 2: Frontend dev server
   npm run dev  # Vite server on port 3000
   ```

4. Access Points:
   - Frontend: http://localhost:3000
   - API: http://localhost:8000
   - pgAdmin: http://localhost:5050 (admin@kkt.com / admin123)
   - Swagger UI: http://localhost:8000/docs

### Testing & Quality Assurance

1. **Frontend Testing**:
   ```bash
   # Unit/Integration Tests
   npm run test           # Run Vitest suite
   
   # E2E Tests (Playwright)
   npm run test:e2e        # Headless mode
   npm run test:e2e:headed # Browser UI
   npm run test:e2e:debug  # Debug mode
   npm run test:e2e:ui     # Interactive UI mode
   
   # Code Quality
   npm run lint           # ESLint
   npm run format:check   # Prettier
   ```

2. **Backend Testing**:
   ```bash
   # In backend/ directory
   pytest                     # Run all tests
   pytest test_api_format.py  # Specific test file
   pytest -k "test_nutrition" # Filter by name
   
   # Coverage report
   pytest --cov=backend --cov-report=html
   ```

3. **Test Architecture**:
   - Frontend fixtures in `tests/e2e/fixtures/`
   - Backend fixtures in `backend/conftest.py`
   - Mock data generators in `scripts/database/`
   - Automated test data setup in `populate_mock_data.sql`

## Integration Testing

### Database Connection Test
```python
# backend/test_db_connection.py
from sqlalchemy import create_engine, text
from config import DATABASE_URL

def test_postgres_connection():
    try:
        # Create engine
        engine = create_engine(DATABASE_URL)
        
        # Test connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version()"))
            version = result.scalar()
            print(f"✅ PostgreSQL Connection Successful: {version}")
        
        return True
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

if __name__ == "__main__":
    test_postgres_connection()
```

### LangChain Integration Test
```python
# backend/test_langchain_integration.py
from langchain_google_genai import GoogleGenerativeAI
from langchain.chains import ConversationChain
from langchain.memory import PostgresChatMessageHistory

async def test_langchain_setup():
    try:
        # Initialize Gemini Pro
        llm = GoogleGenerativeAI(model="gemini-pro")
        
        # Create conversation chain
        conversation = ConversationChain(
            llm=llm,
            memory=PostgresChatMessageHistory(
                connection_string=DATABASE_URL,
                session_id="test-session"
            )
        )
        
        # Test response
        response = await conversation.apredict(
            input="What are the benefits of tracking nutrition?"
        )
        print(f"✅ LangChain Response: {response}")
        
        return True
    except Exception as e:
        print(f"❌ LangChain test failed: {e}")
        return False
```

## Project-Specific Patterns

### Authentication Flow
1. **Token Management**:
   - JWT tokens with 30-minute expiry (`backend/main.py`)
   - Refresh tokens stored in HttpOnly cookies
   - Auto-refresh mechanism in `src/services/auth/tokenManager.js`

2. **Security Measures**:
   - Password hashing with bcrypt
   - CORS restrictions to localhost origins
   - Rate limiting on auth endpoints

### Meal Analysis Pipeline
1. **Image Capture**:
   - Real-time video via `react-webcam`
   - Frame buffering and quality checks
   - Image preprocessing in `src/utils/imageProcessing.js`

2. **AI Analysis**:
   ```python
   # Example from composite_meal_service.py
   async def analyze_meal_image(self, image_path: str):
       # 1. Get meal description using Gemini
       gemini_analysis = await self.gemini_service.analyze_meal_image(image_path)
       
       # 2. Extract food items
       food_names = [food['food_item'] for food in gemini_analysis['detected_foods']]
       
       # 3. Get nutrition data
       nutrition_data = await self.api_ninjas_service.get_nutrition_data(query)
   ```

3. **Data Flow**:
   - Frontend → Backend: Base64 encoded images
   - Backend → AI Services: Processed image chunks
   - AI → Database: Structured nutrition data

### Error Handling & Recovery
1. **Backend**:
   - Standardized error responses via `HTTPException`
   - Fallback nutrition providers
   - Retry mechanisms for external services

2. **Frontend**:
   - Global error boundary in `src/components/ErrorBoundary`
   - Offline mode with local storage
   - Optimistic UI updates with rollback

## Key Integration Points

1. **Frontend-Backend Communication**
   - API endpoints defined in `src/services/api/`
   - CORS configured for localhost:3000 and localhost:3001

2. **Database Interactions**
   - SQLAlchemy models in `backend/models.py`
   - Migration scripts in `backend/db/`

3. **External Services**
   - Google Generative AI integration
   - NutriWeb API for nutrition data

## Common Development Tasks

### 1. Adding New Features

a) **New API Endpoint**:
   ```python
   # 1. Create route (backend/routers/nutrition.py)
   @router.post("/analyze/meal")
   async def analyze_meal(
       image: UploadFile,
       user: User = Depends(get_current_user)
   ):
       return await meal_service.analyze(image, user)
   
   # 2. Add service logic (backend/services/)
   # 3. Update API client (src/services/api/)
   ```

b) **New UI Component**:
   ```jsx
   // Follow component structure:
   src/components/
   ├── {feature}/
   │   ├── index.jsx        # Main export
   │   ├── SubComponent.jsx # Child components
   │   └── utils.js         # Helper functions
   ```

### 2. Database Operations

a) **Schema Changes**:
   ```python
   # 1. Update models (backend/models.py)
   class Meal(Base):
       __tablename__ = "meals"
       id = Column(Integer, primary_key=True)
       
   # 2. Create migration (backend/db/migrations/)
   # 3. Run migrations
   python setup_postgres.py
   ```

b) **Data Access**:
   - Use SQLAlchemy sessions via dependency injection
   - Follow repository pattern in `backend/repositories/`
   - Cache frequently accessed data in Redis

### 3. Testing New Features

a) **Backend Tests**:
   ```python
   # Add test in appropriate module
   def test_meal_analysis(client, test_image):
       response = client.post(
           "/api/analyze/meal",
           files={"image": test_image}
       )
       assert response.status_code == 200
   ```

b) **Frontend Tests**:
   ```javascript
   // E2E test for critical flows
   test('meal analysis workflow', async ({ page }) => {
     await page.goto('/track-meal');
     await page.click('[data-testid="capture-btn"]');
   });
   ```

### 4. Performance Optimization

- Use React.memo() for expensive renders
- Implement lazy loading with Suspense
- Cache API responses in Redux store
- Use WebWorkers for image processing
- Implement database indexes strategically