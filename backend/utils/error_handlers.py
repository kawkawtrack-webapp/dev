"""Centralized error handling utilities for FastAPI application"""

from typing import Dict, Any, Optional
from fastapi import HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.requests import Request
import logging
import traceback
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class APIError(Exception):
    """Custom API error class with structured error information"""
    
    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        error_code: str = None,
        details: Dict[str, Any] = None
    ):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        self.details = details or {}
        self.timestamp = datetime.utcnow().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert error to dictionary format"""
        return {
            "error": {
                "message": self.message,
                "code": self.error_code,
                "details": self.details,
                "timestamp": self.timestamp
            },
            "success": False
        }

class ErrorHandler:
    """Centralized error handling utility"""
    
    @staticmethod
    def create_error_response(
        error: APIError,
        include_traceback: bool = False
    ) -> JSONResponse:
        """Create standardized error response"""
        # Log the error
        logger.error(f"API Error: {error.message} (Code: {error.error_code})")
        
        if include_traceback:
            logger.error(f"Traceback: {traceback.format_exc()}")
        
        return JSONResponse(
            status_code=error.status_code,
            content=error.to_dict()
        )
    
    @staticmethod
    def handle_database_error(error: Exception, operation: str = "database operation") -> JSONResponse:
        """Handle database errors with appropriate messages"""
        error_message = f"Failed to {operation}"
        error_code = "DATABASE_ERROR"
        
        # Check for specific database error types
        if "unique constraint" in str(error).lower():
            error_message = "Resource already exists"
            error_code = "DUPLICATE_RESOURCE"
        elif "foreign key constraint" in str(error).lower():
            error_message = "Invalid reference to related resource"
            error_code = "INVALID_REFERENCE"
        elif "connection" in str(error).lower():
            error_message = "Database connection failed"
            error_code = "CONNECTION_ERROR"
        
        api_error = APIError(
            message=error_message,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            error_code=error_code,
            details={"original_error": str(error)}
        )
        
        return ErrorHandler.create_error_response(api_error)
    
    @staticmethod
    def handle_validation_error(error: Exception, field: str = None) -> JSONResponse:
        """Handle validation errors"""
        api_error = APIError(
            message=f"Validation error: {str(error)}",
            status_code=status.HTTP_400_BAD_REQUEST,
            error_code="VALIDATION_ERROR",
            details={"field": field} if field else {}
        )
        
        return ErrorHandler.create_error_response(api_error)
    
    @staticmethod
    def handle_authentication_error(error: Exception) -> JSONResponse:
        """Handle authentication errors"""
        api_error = APIError(
            message="Authentication failed",
            status_code=status.HTTP_401_UNAUTHORIZED,
            error_code="AUTHENTICATION_ERROR",
            details={"reason": str(error)}
        )
        
        return ErrorHandler.create_error_response(api_error)
    
    @staticmethod
    def handle_authorization_error(error: Exception) -> JSONResponse:
        """Handle authorization errors"""
        api_error = APIError(
            message="Access denied",
            status_code=status.HTTP_403_FORBIDDEN,
            error_code="AUTHORIZATION_ERROR",
            details={"reason": str(error)}
        )
        
        return ErrorHandler.create_error_response(api_error)
    
    @staticmethod
    def handle_not_found_error(resource: str = "Resource") -> JSONResponse:
        """Handle not found errors"""
        api_error = APIError(
            message=f"{resource} not found",
            status_code=status.HTTP_404_NOT_FOUND,
            error_code="NOT_FOUND"
        )
        
        return ErrorHandler.create_error_response(api_error)
    
    @staticmethod
    def handle_rate_limit_error() -> JSONResponse:
        """Handle rate limit errors"""
        api_error = APIError(
            message="Rate limit exceeded. Please try again later.",
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            error_code="RATE_LIMIT_EXCEEDED"
        )
        
        return ErrorHandler.create_error_response(api_error)
    
    @staticmethod
    def handle_external_service_error(service: str, error: Exception) -> JSONResponse:
        """Handle external service errors"""
        api_error = APIError(
            message=f"External service ({service}) error",
            status_code=status.HTTP_502_BAD_GATEWAY,
            error_code="EXTERNAL_SERVICE_ERROR",
            details={"service": service, "error": str(error)}
        )
        
        return ErrorHandler.create_error_response(api_error)

def create_success_response(
    data: Any = None,
    message: str = "Operation successful",
    status_code: int = status.HTTP_200_OK
) -> JSONResponse:
    """Create standardized success response"""
    return JSONResponse(
        status_code=status_code,
        content={
            "success": True,
            "message": message,
            "data": data,
            "timestamp": datetime.utcnow().isoformat()
        }
    )

def create_paginated_response(
    data: list,
    page: int,
    page_size: int,
    total: int,
    message: str = "Data retrieved successfully"
) -> JSONResponse:
    """Create standardized paginated response"""
    total_pages = (total + page_size - 1) // page_size
    
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            "success": True,
            "message": message,
            "data": data,
            "pagination": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": total_pages,
                "has_next": page < total_pages,
                "has_prev": page > 1
            },
            "timestamp": datetime.utcnow().isoformat()
        }
    )

# Global exception handler for FastAPI
async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Global exception handler for unhandled exceptions"""
    logger.error(f"Unhandled exception: {str(exc)}")
    logger.error(f"Traceback: {traceback.format_exc()}")
    
    api_error = APIError(
        message="An unexpected error occurred",
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        error_code="INTERNAL_SERVER_ERROR",
        details={"type": type(exc).__name__}
    )
    
    return ErrorHandler.create_error_response(api_error, include_traceback=True)