# Project Structure & Architecture

## Directory Organization

```
kawkawtrack/
├── backend/              # FastAPI backend application
│   ├── routers/         # API route handlers (auth, dashboard, nutrition, etc.)
│   ├── services/        # Business logic services (AI, nutrition APIs, image processing)
│   ├── db/              # Database configuration and session management
│   ├── utils/           # Utility functions (logger, helpers)
│   ├── uploads/         # File upload storage
│   ├── models.py        # SQLAlchemy database models
│   ├── main.py          # FastAPI application entry point
│   └── config.py        # Centralized configuration with environment variables
├── src/                 # React frontend application
│   ├── components/      # Reusable UI components
│   │   ├── cards/       # Card-based components
│   │   ├── dashboard/   # Dashboard-specific components
│   │   ├── modals/      # Modal dialogs
│   │   ├── landing/     # Landing page components
│   │   └── ...          # Other component categories
│   ├── pages/           # Page components (route views)
│   ├── contexts/        # React contexts (AuthContext, ThemeContext)
│   ├── services/        # API service functions
│   ├── utils/           # Utility functions
│   ├── assets/          # Static assets
│   ├── App.jsx          # Main application component
│   └── index.js         # Application entry point
├── docs/                # Documentation files
├── docker/              # Docker configuration
└── public/              # Public static files
```

## Backend Architecture

### Router Organization
- **auth.py**: User registration, login, JWT authentication
- **dashboard.py**: Dashboard data aggregation and overview
- **nutrition.py**: Meal tracking and nutrition data
- **food_scanner.py**: AI-powered food recognition endpoints
- **emotion_detection.py**: Mood analysis and emotion tracking
- **health.py**: Health metrics and wellness data
- **badges.py**: Rewards and gamification system
- **demo.py**: Demo mode endpoints

### Service Layer Pattern
Services contain business logic and external API integrations:
- **meal_recognition.py**: AI meal analysis orchestration
- **gemini_meal_recognition.py**: Google Gemini integration
- **gemini_service.py**: AI chat service
- **unified_nutrition_service.py**: Nutrition API aggregation
- **usda_fooddata_service.py**: USDA API integration
- **openfoodfacts_service.py**: OpenFoodFacts API
- **dietmate_service.py**: Malaysian food database
- **mynutriweb_service.py**: Additional nutrition API
- **emotion_detection_service.py**: Emotion analysis
- **image_service.py**: Image processing utilities

### Configuration Management
- Centralized in `config.py` with environment variable support
- Feature flags for enabling/disabling features
- API rate limits per feature
- Separate debug and production settings

### Database Models
- SQLAlchemy ORM models in `models.py`
- User, Meal, Activity, Badge, EmotionLog, etc.
- Relationships defined with foreign keys

## Frontend Architecture

### Component Structure
- **Functional components only** (no class components)
- React hooks for state management
- Framer Motion for animations
- Tailwind CSS for styling

### Page Components
Each page is a self-contained component in `src/pages/`:
- DashboardPage, MealScannerPage, AIBuddyPage, etc.
- Pages handle their own state and API calls
- Navigation handled via App.jsx

### Context Providers
- **AuthContext**: User authentication state, login/logout
- **ThemeContext**: Dark/light theme management

### Service Layer
API calls abstracted in `src/services/`:
- `api.js`: Base API client with axios
- `auth.js`: Authentication services
- `emotionDetection.js`: Emotion detection services
- Each service handles specific API domain

### Styling Approach
- Tailwind utility classes for styling
- CSS variables for theming (defined in theme.css)
- Custom color palette with mint-fresh theme
- Responsive design with mobile-first approach

## Code Conventions

### Backend
- **Python style**: PEP 8 compliant
- **Type hints**: Use Pydantic models for request/response
- **Async/await**: Use async functions for I/O operations
- **Error handling**: Proper HTTP exceptions with status codes
- **Logging**: Use centralized logger from utils/logger.py
- **Router structure**: Group related endpoints, use tags for documentation

### Frontend
- **JavaScript style**: ES6+ features, arrow functions
- **Component naming**: PascalCase for components
- **File naming**: PascalCase for component files, camelCase for utilities
- **Props**: Destructure props in function parameters
- **State**: Use useState, useEffect, useContext hooks
- **Styling**: Tailwind classes, avoid inline styles
- **API calls**: Use service layer, handle loading/error states

## API Patterns

### Endpoint Structure
```
/auth/*              # Authentication endpoints
/api/dashboard/*     # Dashboard data
/api/nutrition/*     # Nutrition tracking
/api/food/*          # Food scanner
/api/emotion/*       # Emotion detection
/api/health/*        # Health metrics
/api/badges/*        # Rewards system
/api/demo/*          # Demo mode
```

### Authentication
- JWT tokens in Authorization header: `Bearer <token>`
- Token expiration: 30 minutes (configurable)
- Protected routes require valid token

### Response Format
```json
{
  "success": true,
  "data": {...},
  "message": "Optional message"
}
```

### Error Format
```json
{
  "error": true,
  "message": "Error description",
  "status_code": 400
}
```

## File Upload Handling
- Uploads stored in `backend/uploads/`
- File validation: type, size limits
- Async file operations with aiofiles
- Static file serving via FastAPI

## Testing Strategy
- Backend: pytest for unit and integration tests
- Frontend: React Testing Library for component tests
- API testing: Use test_nutrition_apis.py for external API validation

## Development Workflow
1. Backend changes: Update router → service → model if needed
2. Frontend changes: Update page → component → service if needed
3. API changes: Update both backend endpoint and frontend service
4. Database changes: Update models.py → run migrations
5. New features: Check feature flags in config.py
