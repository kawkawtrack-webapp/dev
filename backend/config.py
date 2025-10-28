"""
KawKaw Track - Configuration Settings
Centralized configuration management with environment variable support
"""

import os
from pathlib import Path
from typing import List

# Base directory
BASE_DIR = Path(__file__).resolve().parent

# Application Settings
APP_NAME = "KawKaw Track API"
APP_VERSION = "1.0.0"
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Security Settings
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
ALGORITHM = "HS256"

# Database Settings
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR}/kawkaw_track.db")
DB_ECHO = DEBUG  # Echo SQL queries in debug mode

# CORS Settings
CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
]

# Add production origins from environment
if production_origins := os.getenv("CORS_ORIGINS"):
    CORS_ORIGINS.extend(production_origins.split(","))

# File Upload Settings
UPLOAD_DIRECTORY = os.getenv("UPLOAD_DIRECTORY", str(BASE_DIR / "uploads"))
MAX_UPLOAD_SIZE = int(os.getenv("MAX_UPLOAD_SIZE", "10485760"))  # 10MB
ALLOWED_FILE_TYPES = {
    "image": ["jpg", "jpeg", "png", "gif", "webp"],
    "audio": ["mp3", "wav", "m4a", "ogg"],
    "video": ["mp4", "webm", "mov", "avi"],
}

# AI Service Settings - Google Gemini Only
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyA7SfX2ods6kJ-zKCVKpKtN5iYkZl4gLMA")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
GEMINI_MAX_TOKENS = int(os.getenv("GEMINI_MAX_TOKENS", "2000"))
GEMINI_TEMPERATURE = float(os.getenv("GEMINI_TEMPERATURE", "0.7"))
AI_SERVICE_TIMEOUT = int(os.getenv("AI_SERVICE_TIMEOUT", "30"))
AI_SERVICE_PROVIDER = "gemini"

# Emotion Detection Settings
EMOTION_MODEL_PATH = os.getenv(
    "EMOTION_MODEL_PATH", str(BASE_DIR / "models" / "emotion")
)
EMOTION_CONFIDENCE_THRESHOLD = float(os.getenv("EMOTION_CONFIDENCE_THRESHOLD", "0.7"))

# Food Recognition Settings
FOOD_MODEL_PATH = os.getenv("FOOD_MODEL_PATH", str(BASE_DIR / "models" / "food"))
USDA_API_KEY = os.getenv("USDA_API_KEY")

# Redis Settings (for caching and sessions)
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
CACHE_TTL = int(os.getenv("CACHE_TTL", "3600"))  # 1 hour

# Email Settings (for notifications)
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
EMAIL_FROM = os.getenv("EMAIL_FROM", f"noreply@{APP_NAME.lower().replace(' ', '')}.com")

# Logging Settings
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO" if not DEBUG else "DEBUG")
LOG_FILE = os.getenv("LOG_FILE", str(BASE_DIR / "logs" / "app.log"))
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Rate Limiting Settings
RATE_LIMIT_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", "100"))
RATE_LIMIT_WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", "3600"))  # 1 hour

# Demo Mode Settings
DEMO_MODE = os.getenv("DEMO_MODE", "False").lower() == "true"
DEMO_USER_ID = os.getenv("DEMO_USER_ID", "demo_user_123")

# Feature Flags
FEATURES = {
    "emotion_detection": os.getenv("FEATURE_EMOTION_DETECTION", "True").lower()
    == "true",
    "food_scanner": os.getenv("FEATURE_FOOD_SCANNER", "True").lower() == "true",
    "ai_coaching": os.getenv("FEATURE_AI_COACHING", "True").lower() == "true",
    "community": os.getenv("FEATURE_COMMUNITY", "True").lower() == "true",
    "rewards": os.getenv("FEATURE_REWARDS", "True").lower() == "true",
}

# API Rate Limits per feature
API_LIMITS = {
    "emotion_analysis": int(os.getenv("EMOTION_API_LIMIT", "50")),  # per hour
    "food_scan": int(os.getenv("FOOD_API_LIMIT", "100")),  # per hour
    "ai_chat": int(os.getenv("AI_CHAT_LIMIT", "30")),  # per hour
}

# Health Check Settings
HEALTH_CHECK_ENDPOINTS = [
    "/ping",
    "/health",
    "/api/health/check",
]

# Development Settings
if DEBUG:
    # Additional debug settings
    import logging

    logging.basicConfig(level=logging.DEBUG, format=LOG_FORMAT)

    # Disable some features in development
    FEATURES["email_notifications"] = False

# Production Security Settings
if not DEBUG:
    # Ensure secure settings in production
    if SECRET_KEY == "your-secret-key-change-in-production":
        raise ValueError("SECRET_KEY must be set in production environment")

    if not GEMINI_API_KEY and FEATURES["ai_coaching"]:
        print("Warning: GEMINI_API_KEY not set, AI coaching features will be disabled")
        FEATURES["ai_coaching"] = False

# Create necessary directories
Path(UPLOAD_DIRECTORY).mkdir(parents=True, exist_ok=True)
Path(LOG_FILE).parent.mkdir(parents=True, exist_ok=True)

# Export commonly used settings
__all__ = [
    "APP_NAME",
    "APP_VERSION",
    "DEBUG",
    "SECRET_KEY",
    "DATABASE_URL",
    "CORS_ORIGINS",
    "UPLOAD_DIRECTORY",
    "FEATURES",
    "API_LIMITS",
]
