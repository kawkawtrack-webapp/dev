# KawKaw Track - Project Structure Documentation

## Overview
KawKaw Track is a comprehensive wellness tracking application with AI-powered insights, built with React frontend and FastAPI backend.

## 📁 Project Structure

```
KKT-Test/
├── 📁 backend/                     # FastAPI Backend Application
│   ├── 📁 db/                      # Database configuration and models
│   │   ├── database.py             # Database connection and session management
│   │   └── __init__.py
│   ├── 📁 emotion-detection/       # Emotion detection service
│   │   ├── 📁 emomonitor/          # Django app for emotion monitoring
│   │   ├── 📁 monitor/             # Core emotion detection logic
│   │   ├── 📁 static/              # Static files for emotion detection UI
│   │   └── 📁 tools/               # Utilities and testing tools
│   ├── 📁 routers/                 # API route handlers
│   │   ├── auth.py                 # Authentication endpoints
│   │   ├── badges.py               # Rewards and badges system
│   │   ├── dashboard.py            # Dashboard data endpoints
│   │   ├── demo.py                 # Demo mode endpoints
│   │   ├── emotion_detection.py    # Emotion analysis endpoints
│   │   ├── food_scanner.py         # Food recognition endpoints
│   │   ├── health.py               # Health data endpoints
│   │   └── nutrition.py            # Nutrition tracking endpoints
│   ├── 📁 services/                # Business logic services
│   ├── 📁 uploads/                 # File upload storage
│   ├── 📁 utils/                   # Utility functions
│   │   └── logger.py               # Centralized logging system
│   ├── app_old.py                  # Legacy FastAPI app (deprecated)
│   ├── config.py                   # Application configuration
│   ├── init_db.py                  # Database initialization script
│   ├── main.py                     # Main FastAPI application entry point
│   ├── models.py                   # SQLAlchemy database models
│   └── requirements.txt            # Python dependencies
├── 📁 src/                         # React Frontend Application
│   ├── 📁 assets/                  # Static assets
│   ├── 📁 components/              # Reusable React components
│   │   ├── 📁 auth/                # Authentication components
│   │   ├── 📁 cards/               # Card-based UI components
│   │   ├── 📁 charts/              # Data visualization components
│   │   ├── 📁 dashboard/           # Dashboard-specific components
│   │   ├── 📁 forms/               # Form components
│   │   ├── 📁 modals/              # Modal dialog components
│   │   ├── 📁 navigation/          # Navigation components
│   │   └── 📁 ui/                  # Basic UI components
│   ├── 📁 contexts/                # React context providers
│   │   ├── AuthContext.jsx         # Authentication context
│   │   └── ThemeContext.jsx        # Theme management context
│   ├── 📁 data/                    # Static data and constants
│   ├── 📁 lib/                     # Third-party library configurations
│   ├── 📁 pages/                   # Page components (routes)
│   │   ├── 📁 auth/                # Authentication pages
│   │   ├── AIBuddyPage.jsx         # AI chat companion
│   │   ├── DashboardPage.jsx       # Main dashboard
│   │   ├── MealTrackingPage.jsx    # Nutrition tracking
│   │   └── ... (other pages)
│   ├── 📁 services/                # API service functions
│   │   ├── api.js                  # Main API client
│   │   ├── auth.js                 # Authentication services
│   │   └── emotionDetection.js     # Emotion detection services
│   ├── 📁 utils/                   # Utility functions
│   │   └── logger.js               # Frontend logging system
│   ├── App.jsx                     # Main application component
│   ├── index.css                   # Global styles
│   └── index.js                    # Application entry point
├── 📁 public/                      # Public static files
├── 📁 docs/                        # Documentation
├── 📁 docker/                      # Docker configuration
├── 📁 build/                       # Production build output
├── package.json                    # Node.js dependencies and scripts
├── tailwind.config.js             # Tailwind CSS configuration
├── vite.config.js                 # Vite build configuration
├── docker-compose.yml             # Docker Compose configuration
├── env.example                    # Environment variables template
└── README.md                      # Project documentation
```

## 🔧 Key Components

### Backend Architecture

#### **FastAPI Application (`main.py`)**
- Centralized FastAPI application with proper error handling
- Structured router organization with prefixes and tags
- CORS middleware configuration
- Static file serving for uploads
- Health check endpoints

#### **Database Layer (`db/`)**
- SQLAlchemy ORM models
- Database session management
- Migration scripts and initialization

#### **API Routers (`routers/`)**
- **Authentication (`auth.py`)**: User registration, login, JWT management
- **Dashboard (`dashboard.py`)**: Dashboard data aggregation
- **Health (`health.py`)**: Health metrics and wellness tracking
- **Nutrition (`nutrition.py`)**: Meal tracking and nutrition analysis
- **Food Scanner (`food_scanner.py`)**: AI-powered food recognition
- **Emotion Detection (`emotion_detection.py`)**: Mood analysis
- **Badges (`badges.py`)**: Gamification and rewards system

#### **Configuration (`config.py`)**
- Environment-based configuration management
- Feature flags and API limits
- Security settings and CORS configuration

### Frontend Architecture

#### **React Application (`src/`)**
- Component-based architecture with clear separation of concerns
- Context-based state management for auth and theme
- Service layer for API communication

#### **Key Pages**
- **Dashboard**: Central hub with health metrics and quick actions
- **Meal Tracking**: Food logging and nutrition analysis
- **AI Buddy**: Conversational AI for health coaching
- **Wellness Journal**: Mood and emotion tracking
- **Insights**: Data visualization and progress tracking

#### **Component Organization**
- **UI Components**: Reusable design system components
- **Cards**: Data display components
- **Forms**: Input and validation components
- **Modals**: Dialog and overlay components
- **Charts**: Data visualization components

## 🚀 Getting Started

### Prerequisites
- Node.js 14+
- Python 3.8+
- SQLite (default) or PostgreSQL

### Frontend Setup
```bash
cd KKT-Test
npm install
npm start
```

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python main.py
```

## 🛠️ Development Workflow

### Adding New Features
1. **Backend**: Create router in `routers/`, add models in `models.py`
2. **Frontend**: Create page in `pages/`, add components in `components/`
3. **Services**: Add API calls in `services/`
4. **Configuration**: Update feature flags in `config.py`

### Database Changes
1. Modify models in `models.py`
2. Run migration scripts
3. Update initialization scripts if needed

### API Development
1. Define endpoints in appropriate router
2. Add authentication if required
3. Implement proper error handling
4. Add logging for monitoring

## 📋 Scripts and Commands

### Frontend Scripts
```bash
npm start          # Development server
npm run build      # Production build
npm run test       # Run tests
npm run lint       # Code linting
npm run audit:fix  # Fix security vulnerabilities
```

### Backend Scripts
```bash
python main.py           # Start API server
python init_db.py        # Initialize database
python check_db.py       # Database health check
```

## 🔐 Security Considerations

### Authentication
- JWT-based authentication with configurable expiration
- Secure password hashing with proper salting
- Protected routes and middleware

### Data Protection
- Input validation and sanitization
- File upload restrictions and validation
- SQL injection prevention through ORM

### API Security
- CORS configuration for trusted origins
- Rate limiting implementation
- Request size limits

## 🏗️ Architecture Decisions

### Backend Choices
- **FastAPI**: High performance, automatic documentation, type hints
- **SQLAlchemy**: Robust ORM with migration support
- **JWT**: Stateless authentication for scalability

### Frontend Choices
- **React**: Component-based UI development
- **Context API**: Simple state management for auth/theme
- **Tailwind CSS**: Utility-first styling approach
- **Framer Motion**: Smooth animations and transitions

### Database Strategy
- **SQLite**: Default for development and small deployments
- **PostgreSQL**: Production-ready with full feature support
- **Migrations**: Version-controlled database schema changes

## 📊 Monitoring and Logging

### Backend Logging
- Centralized logging system with multiple levels
- Structured JSON logging for production
- Performance metrics and API monitoring
- Error tracking with full context

### Frontend Logging
- Client-side error tracking
- User action logging for analytics
- Performance monitoring
- Development debugging tools

## 🔄 Deployment Strategy

### Development Environment
- Local development with hot reloading
- SQLite database for simplicity
- Debug logging enabled

### Production Environment
- Containerized deployment with Docker
- PostgreSQL for data persistence
- Optimized builds and asset serving
- Comprehensive monitoring and alerting

## 🧪 Testing Strategy

### Backend Testing
- Unit tests for business logic
- Integration tests for API endpoints
- Database testing with test fixtures

### Frontend Testing
- Component unit tests with React Testing Library
- Integration tests for user workflows
- End-to-end tests for critical paths

## 📈 Performance Optimization

### Backend Optimizations
- Database query optimization
- Caching strategies for frequently accessed data
- Asynchronous processing for heavy operations

### Frontend Optimizations
- Code splitting and lazy loading
- Image optimization and caching
- Bundle size monitoring and optimization

## 🔧 Configuration Management

### Environment Variables
- Development, staging, and production configurations
- Secure secret management
- Feature flag configuration

### Build Configuration
- Vite for fast development and optimized builds
- Tailwind CSS purging for production
- Environment-specific optimizations

## 📚 Additional Resources

### Documentation
- API documentation available at `/docs` (development)
- Component Storybook for UI documentation
- Architecture decision records (ADRs)

### Development Tools
- ESLint and Prettier for code formatting
- Pre-commit hooks for code quality
- Automated dependency updates

---

*Last Updated: [Current Date]*
*Version: 1.0.0*