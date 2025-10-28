"""
KawKaw Track - Main FastAPI Application
Consolidated backend application with proper structure and configuration
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import uvicorn
import os
from pathlib import Path

# Import database models and engine
import models
from db.database import engine, get_db

# Import all routers
from routers import auth, dashboard, health, nutrition, food_scanner, badges, demo, emotion_detection

# Import configuration
from config import APP_NAME, APP_VERSION, DEBUG, CORS_ORIGINS, UPLOAD_DIRECTORY


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager for startup and shutdown events
    """
    # Startup
    print(f"🚀 Starting {APP_NAME} v{APP_VERSION}")

    # Create database tables
    models.Base.metadata.create_all(bind=engine)
    print("✅ Database tables created/verified")

    # Ensure upload directory exists
    Path(UPLOAD_DIRECTORY).mkdir(parents=True, exist_ok=True)
    print(f"✅ Upload directory ensured: {UPLOAD_DIRECTORY}")

    yield

    # Shutdown
    print("👋 Shutting down KawKaw Track API")


# Initialize FastAPI application
app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="A comprehensive wellness tracking application with AI-powered insights",
    docs_url="/docs" if DEBUG else None,
    redoc_url="/redoc" if DEBUG else None,
    lifespan=lifespan,
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Mount static files for uploads
if os.path.exists("uploads"):
    app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Include API routers with proper prefixes
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])

app.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])

app.include_router(health.router, prefix="/api/health", tags=["Health & Wellness"])

app.include_router(nutrition.router, prefix="/api/nutrition", tags=["Nutrition"])

app.include_router(food_scanner.router, prefix="/api/food", tags=["Food Scanner"])

app.include_router(badges.router, prefix="/api/badges", tags=["Badges & Rewards"])

app.include_router(demo.router, prefix="/api/demo", tags=["Demo & Testing"])

app.include_router(emotion_detection.router, prefix="/api/emotion", tags=["Emotion Detection"])


# Root endpoint
@app.get("/", tags=["Root"])
async def read_root():
    """
    Root endpoint providing API information
    """
    return {
        "message": f"Welcome to {APP_NAME} API",
        "version": APP_VERSION,
        "status": "healthy",
        "docs": "/docs" if DEBUG else "Documentation disabled in production",
    }


# Health check endpoint
@app.get("/ping", tags=["Health"])
async def ping():
    """
    Simple health check endpoint
    """
    return {"status": "ok", "message": "pong"}


# Global exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """
    Global HTTP exception handler
    """
    from fastapi.responses import JSONResponse
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.detail,
            "status_code": exc.status_code,
            "path": str(request.url),
        }
    )


# Catch-all exception handler
@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """
    Global exception handler for unexpected errors
    """
    from fastapi.responses import JSONResponse
    import traceback
    
    if DEBUG:
        error_detail = {
            "error": True,
            "message": "Internal server error",
            "debug_info": str(exc),
            "traceback": traceback.format_exc(),
            "path": str(request.url),
        }
    else:
        error_detail = {
            "error": True,
            "message": "Internal server error",
            "path": str(request.url),
        }

    return JSONResponse(
        status_code=500,
        content=error_detail
    )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=DEBUG,
        log_level="debug" if DEBUG else "info",
    )
