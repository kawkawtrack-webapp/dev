from fastapi import FastAPI, Depends, HTTPException, status, Form, File, UploadFile, Request
from fastapi.security import OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
import hashlib
import os
import tempfile
from models import Base, User
from config import DATABASE_URL
from services.nutrition.composite_meal_service import CompositeMealService
from dotenv import load_dotenv
from routers import auth, food, hydration, timestamp, agent, demo, emotion
from utils.database import engine, get_db
from services.auth_service import get_current_user
from middleware.security import SecurityMiddleware, InputValidator

load_dotenv()  # Load environment variables from .env file

# JWT Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    """Verify a password against its hash"""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    """Generate password hash"""
    return pwd_context.hash(password)

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

# Create tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="KawKawTrack API",
    description="Health and nutrition tracking API",
    version="1.0.0",
    docs_url=None,  # Disable default docs to use custom implementation
    redoc_url="/redoc"
)

# Security middleware (added before CORS)
app.add_middleware(SecurityMiddleware)

# CORS middleware with settings that support Swagger UI
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",  # React dev server
        "*",  # Allow all origins for Swagger UI compatibility
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # Include OPTIONS for preflight
    allow_headers=["*"],  # Allow all headers for Swagger UI
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(food.router, prefix="/api/food", tags=["food"])
app.include_router(hydration.router, prefix="/api/hydration", tags=["hydration"])
app.include_router(timestamp.router, prefix="/api/timestamp", tags=["timestamp"])
app.include_router(agent.router, prefix="/api/agent", tags=["agent"])
app.include_router(demo.router, prefix="/api/demo", tags=["demo"])
app.include_router(emotion.router, prefix="/api/emotion", tags=["emotion"])

# Global exception handler
from utils.error_handlers import global_exception_handler
app.add_exception_handler(Exception, global_exception_handler)

# Mount static files for Swagger UI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os

# Create static directory if it doesn't exist
static_dir = os.path.join(os.path.dirname(__file__), "static")
os.makedirs(static_dir, exist_ok=True)
os.makedirs(os.path.join(static_dir, "swagger-ui"), exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", tags=["root"])
def read_root():
    return {"Hello": "World"}

@app.get("/docs", response_class=HTMLResponse, include_in_schema=False)
async def custom_swagger_ui_html():
    """Custom Swagger UI with proper CSP handling and error recovery"""
    try:
        from config_swagger import SwaggerConfig
        return SwaggerConfig.get_swagger_html()
    except ImportError:
        # Fallback to basic HTML if SwaggerConfig is not available
        return """
<!DOCTYPE html>
<html>
<head><title>API Documentation</title></head>
<body>
    <h1>API Documentation</h1>
    <p>Swagger UI is currently unavailable. Please check the server configuration.</p>
    <p>You can try accessing the <a href="/openapi.json">OpenAPI JSON schema</a> directly.</p>
</body>
</html>
        """


def create_access_token(data: dict, expires_delta: timedelta = None):
    """Create JWT access token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def get_user_by_email(db: Session, email: str):
    """Get user by email"""
    return db.query(User).filter(User.email == email).first()

def authenticate_user(db: Session, email: str, password: str):
    """Authenticate user with email and password"""
    user = get_user_by_email(db, email)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user


@app.post("/auth/token")
def login_for_access_token(username: str = Form(), password: str = Form(), db: Session = Depends(get_db)):
    """Login endpoint that returns JWT token"""
    user = authenticate_user(db, username, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/auth/profile")
async def get_user_profile(current_user: User = Depends(get_current_user)):
    """Get current user profile"""
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "first_name": current_user.first_name,
        "last_name": current_user.last_name,
        "avatar_url": current_user.avatar_url,
        "created_at": current_user.created_at,
    }