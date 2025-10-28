# 🗺️ Git Repository Map & Structure

## 📊 Repository Overview

**Repository**: KawKaw Track - Smart Nutrition & Wellness Tracker  
**GitLab URL**: https://gitlab.gamuda.app/shaidan/kawkawtrack  
**Type**: Full-stack web application  
**Architecture**: Frontend (React) + Backend (FastAPI) + Database (SQLite/PostgreSQL)

## 🌳 Git Repository Structure

```
kawkawtrack/
├── 📁 .git/                           # Git version control
├── 📁 .vscode/                        # VS Code workspace settings
├── 📁 backend/                        # Python FastAPI backend
│   ├── 📁 routers/                    # API route handlers
│   │   ├── auth.py                    # Authentication endpoints
│   │   ├── dashboard.py               # Dashboard data endpoints
│   │   ├── nutrition.py               # Nutrition tracking endpoints
│   │   ├── emotion_detection.py       # Emotion analysis endpoints
│   │   ├── meal_recognition.py        # AI meal recognition endpoints
│   │   └── __init__.py
│   ├── 📁 services/                   # Business logic services
│   │   ├── meal_recognition.py        # Gemini AI meal analysis
│   │   ├── emotion_detection_service.py # Emotion detection logic
│   │   ├── image_service.py           # Image processing utilities
│   │   └── __init__.py
│   ├── 📁 db/                         # Database configuration
│   │   ├── database.py                # Database connection setup
│   │   ├── session.py                 # Database session management
│   │   └── __init__.py
│   ├── 📁 uploads/                    # File upload storage
│   │   └── meal_images/               # Meal image uploads
│   ├── 📁 migrations/                 # Database migrations (if using Alembic)
│   ├── models.py                      # SQLAlchemy database models
│   ├── main.py                        # FastAPI application entry point
│   ├── config.py                      # Configuration settings
│   ├── requirements.txt               # Python dependencies
│   ├── init_db.py                     # Database initialization script
│   ├── seed_db.py                     # Database seeding script
│   ├── init_demo_data.py              # Demo data initialization
│   └── .env                           # Backend environment variables
├── 📁 src/                            # React frontend source
│   ├── 📁 components/                 # Reusable UI components
│   │   ├── 📁 cards/                  # Card components
│   │   │   ├── ActivityCard.jsx
│   │   │   ├── NutritionCard.jsx
│   │   │   ├── WellnessCard.jsx
│   │   │   └── RewardsCard.jsx
│   │   ├── 📁 dashboard/              # Dashboard-specific components
│   │   │   ├── StatsOverview.jsx
│   │   │   ├── RecentActivities.jsx
│   │   │   ├── NutritionChart.jsx
│   │   │   └── WellnessMetrics.jsx
│   │   ├── 📁 modals/                 # Modal dialog components
│   │   │   ├── MealScanModal.jsx
│   │   │   ├── EmotionDetectionModal.jsx
│   │   │   └── SettingsModal.jsx
│   │   ├── 📁 landing/                # Landing page components
│   │   │   ├── HeroSection.jsx
│   │   │   ├── FeatureSection.jsx
│   │   │   └── DemoButton.jsx
│   │   ├── Header.jsx                 # Main navigation header
│   │   ├── Sidebar.jsx                # Side navigation
│   │   ├── RightPanel.jsx             # Right sidebar panel
│   │   └── icons.js                   # Icon components
│   ├── 📁 pages/                      # Page components
│   │   ├── LandingPage.jsx            # Landing/welcome page
│   │   ├── DashboardPage.jsx          # Main dashboard
│   │   ├── MealScannerPage.jsx        # AI meal scanning
│   │   ├── JoyMoodPage.jsx            # Emotion tracking
│   │   ├── ActivitiesPage.jsx         # Activity management
│   │   ├── NutritionPage.jsx          # Nutrition tracking
│   │   ├── WellnessPage.jsx           # Wellness journal
│   │   ├── RewardsPage.jsx            # Rewards and achievements
│   │   ├── CommunityPage.jsx          # Community features
│   │   ├── SettingsPage.jsx           # User settings
│   │   └── PlaceholderPage.jsx        # Template for new pages
│   ├── 📁 contexts/                   # React context providers
│   │   ├── AuthContext.jsx            # Authentication state
│   │   ├── ThemeContext.jsx           # Theme management
│   │   └── DataContext.jsx            # Global data state
│   ├── 📁 services/                   # API service functions
│   │   ├── api.js                     # Base API configuration
│   │   ├── authService.js             # Authentication API calls
│   │   ├── nutritionService.js        # Nutrition API calls
│   │   ├── emotionService.js          # Emotion detection API calls
│   │   └── dashboardService.js        # Dashboard API calls
│   ├── 📁 utils/                      # Utility functions
│   │   ├── helpers.js                 # General helper functions
│   │   ├── dateUtils.js               # Date manipulation utilities
│   │   ├── formatters.js              # Data formatting functions
│   │   └── validators.js              # Input validation functions
│   ├── 📁 assets/                     # Static assets
│   │   ├── 📁 images/                 # Image files
│   │   ├── 📁 icons/                  # Icon files
│   │   └── 📁 styles/                 # Additional CSS files
│   ├── App.jsx                        # Main React application
│   ├── index.js                       # React application entry point
│   └── index.css                      # Global CSS styles
├── 📁 public/                         # Public static files
│   ├── index.html                     # HTML template
│   ├── favicon.ico                    # Favicon
│   ├── manifest.json                  # PWA manifest
│   └── robots.txt                     # SEO robots file
├── 📁 docs/                           # Documentation
│   ├── DATABASE_ERD.md                # Database entity relationship diagram
│   ├── DOCKER_SETUP.md                # Docker setup instructions
│   ├── POSTGRESQL_SETUP.md            # PostgreSQL setup guide
│   ├── API_DOCUMENTATION.md           # API endpoint documentation
│   ├── DEPLOYMENT_GUIDE.md            # Deployment instructions
│   └── GIT_REPOSITORY_MAP.md          # This file
├── 📁 docker/                         # Docker configuration
│   ├── Dockerfile.frontend            # Frontend Docker image
│   ├── Dockerfile.backend             # Backend Docker image
│   └── nginx.conf                     # Nginx configuration
├── 📁 .github/                        # GitHub Actions (if mirrored)
│   └── 📁 workflows/
│       ├── ci.yml                     # Continuous integration
│       └── deploy.yml                 # Deployment workflow
├── docker-compose.yml                 # Docker Compose configuration
├── package.json                       # Frontend dependencies
├── package-lock.json                  # Frontend dependency lock
├── tailwind.config.js                 # Tailwind CSS configuration
├── postcss.config.js                  # PostCSS configuration
├── .env                               # Frontend environment variables
├── .env.example                       # Environment variables template
├── .gitignore                         # Git ignore rules
├── README.md                          # Project documentation
├── LICENSE                            # Project license
└── CHANGELOG.md                       # Version history
```

## 🔗 Dependency Graph

### Frontend Dependencies Flow

```mermaid
graph TD
    A[React App] --> B[React Router DOM]
    A --> C[Tailwind CSS]
    A --> D[Framer Motion]
    A --> E[Lucide React]
    A --> F[React Icons]
    A --> G[Recharts]
    A --> H[React Webcam]
    A --> I[Google Generative AI]
    
    B --> J[Page Components]
    C --> K[Styled Components]
    D --> L[Animations]
    E --> M[Modern Icons]
    F --> N[Icon Library]
    G --> O[Data Visualization]
    H --> P[Camera Features]
    I --> Q[AI Integration]
    
    J --> R[Dashboard]
    J --> S[Meal Scanner]
    J --> T[Wellness Journal]
    J --> U[Activities]
```

### Backend Dependencies Flow

```mermaid
graph TD
    A[FastAPI App] --> B[SQLAlchemy]
    A --> C[Uvicorn]
    A --> D[Pydantic]
    A --> E[Python-Jose]
    A --> F[Passlib]
    A --> G[Aiofiles]
    A --> H[Google Generative AI]
    A --> I[Requests]
    A --> J[Pillow]
    
    B --> K[Database Models]
    C --> L[ASGI Server]
    D --> M[Data Validation]
    E --> N[JWT Authentication]
    F --> O[Password Hashing]
    G --> P[File Operations]
    H --> Q[AI Meal Recognition]
    I --> R[HTTP Requests]
    J --> S[Image Processing]
    
    K --> T[User Management]
    K --> U[Nutrition Data]
    K --> V[Emotion Tracking]
    K --> W[Activity Logs]
```

### Database Schema Dependencies

```mermaid
erDiagram
    USERS ||--o{ MEALS : has
    USERS ||--o{ EMOTIONS : tracks
    USERS ||--o{ ACTIVITIES : performs
    USERS ||--o{ WELLNESS_ENTRIES : creates
    
    USERS {
        int id PK
        string username
        string email
        string password_hash
        datetime created_at
        boolean is_demo
    }
    
    MEALS {
        int id PK
        int user_id FK
        string meal_name
        json nutrition_data
        string image_path
        datetime created_at
    }
    
    EMOTIONS {
        int id PK
        int user_id FK
        string emotion_type
        float confidence
        string image_path
        datetime detected_at
    }
    
    ACTIVITIES {
        int id PK
        int user_id FK
        string activity_type
        int duration
        json metadata
        datetime logged_at
    }
    
    WELLNESS_ENTRIES {
        int id PK
        int user_id FK
        string mood
        string notes
        int stress_level
        datetime created_at
    }
```

## 🚀 Git Workflow & Branching Strategy

### Branch Structure
```
main (production)
├── develop (development)
│   ├── feature/meal-scanner-enhancement
│   ├── feature/emotion-detection-v2
│   ├── feature/community-features
│   └── feature/mobile-optimization
├── hotfix/critical-bug-fix
└── release/v1.2.0
```

### Commit Convention
```
type(scope): description

Types:
- feat: New feature
- fix: Bug fix
- docs: Documentation changes
- style: Code style changes
- refactor: Code refactoring
- test: Adding tests
- chore: Maintenance tasks

Examples:
- feat(meal-scanner): add AI-powered nutrition analysis
- fix(auth): resolve demo login authentication issue
- docs(readme): update installation instructions
- style(dashboard): improve responsive design
- refactor(api): optimize database queries
```

## 📦 Build & Deployment Pipeline

### Development Workflow
1. **Local Development**
   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b feature/new-feature
   # Development work
   git add .
   git commit -m "feat(scope): description"
   git push origin feature/new-feature
   ```

2. **Code Review & Merge**
   - Create Merge Request to `develop`
   - Code review and approval
   - Merge to `develop` branch

3. **Release Process**
   ```bash
   git checkout -b release/v1.x.x
   # Final testing and bug fixes
   git checkout main
   git merge release/v1.x.x
   git tag v1.x.x
   git push origin main --tags
   ```

### CI/CD Pipeline
```yaml
stages:
  - test
  - build
  - deploy

test:
  - Frontend: npm test
  - Backend: pytest
  - Linting: eslint, flake8

build:
  - Frontend: npm run build
  - Backend: Docker image build
  - Database migrations

deploy:
  - Staging: Auto-deploy on develop
  - Production: Manual deploy on main
```

## 🔧 Configuration Management

### Environment Variables
- **Development**: `.env` files
- **Staging**: GitLab CI/CD variables
- **Production**: Secure environment configuration

### Database Migrations
```bash
# Create migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## 📊 Repository Statistics

### File Distribution
- **Frontend**: ~60% (React components, pages, services)
- **Backend**: ~30% (API routes, services, models)
- **Documentation**: ~5% (README, setup guides)
- **Configuration**: ~5% (Docker, environment files)

### Technology Stack Distribution
- **JavaScript/JSX**: 45%
- **Python**: 35%
- **Markdown**: 10%
- **CSS/Tailwind**: 5%
- **Configuration Files**: 5%

## 🔍 Code Quality & Standards

### Frontend Standards
- **React**: Functional components with hooks
- **Styling**: Tailwind CSS utility classes
- **State Management**: React Context API
- **Code Style**: ESLint + Prettier
- **Testing**: Jest + React Testing Library

### Backend Standards
- **Python**: PEP 8 compliance
- **API**: RESTful design principles
- **Documentation**: FastAPI auto-generated docs
- **Testing**: Pytest with async support
- **Security**: JWT authentication, password hashing

## 🚀 Future Roadmap

### Planned Features
1. **Mobile App**: React Native implementation
2. **Advanced Analytics**: Machine learning insights
3. **Social Features**: Enhanced community interaction
4. **Offline Support**: PWA capabilities
5. **Multi-language**: Internationalization support

### Technical Improvements
1. **TypeScript Migration**: Gradual type safety adoption
2. **Microservices**: Service decomposition
3. **GraphQL**: API evolution
4. **Real-time Features**: WebSocket integration
5. **Performance**: Optimization and caching

---

**Last Updated**: December 2024  
**Maintainer**: KawKaw Track Development Team  
**Repository**: https://gitlab.gamuda.app/shaidan/kawkawtrack