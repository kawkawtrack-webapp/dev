"""
Security middleware for FastAPI application
"""

import time
import hashlib
from typing import Callable
from fastapi import Request, Response, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette.middleware.base import BaseHTTPMiddleware
import secrets
import os

# Rate limiting configuration
RATE_LIMIT_REQUESTS = 100  # requests per minute
RATE_LIMIT_WINDOW = 60  # seconds

class SecurityMiddleware(BaseHTTPMiddleware):
    """Security middleware for rate limiting and security headers"""
    
    def __init__(self, app, calls: dict = None):
        super().__init__(app)
        self.rate_limiter = {}
        
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # Get client IP for rate limiting
        client_ip = self._get_client_ip(request)
        
        # Check rate limiting
        if not self._check_rate_limit(client_ip):
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded. Please try again later.",
                headers={"Retry-After": str(RATE_LIMIT_WINDOW)}
            )
        
        # Add security headers
        response = await call_next(request)
        self._add_security_headers(response, request)
        
        return response
    
    def _get_client_ip(self, request: Request) -> str:
        """Get client IP address from request"""
        # Check for forwarded headers first
        forwarded_for = request.headers.get("X-Forwarded-For")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("X-Real-IP")
        if real_ip:
            return real_ip
            
        # Fallback to client IP
        return request.client.host if request.client else "unknown"
    
    def _check_rate_limit(self, client_ip: str) -> bool:
        """Check if client has exceeded rate limit"""
        current_time = int(time.time())
        window_start = current_time - RATE_LIMIT_WINDOW
        
        # Clean old entries
        self.rate_limiter = {
            ip: (timestamp, count) 
            for ip, (timestamp, count) in self.rate_limiter.items()
            if timestamp > window_start
        }
        
        # Get or initialize client rate limit info
        if client_ip not in self.rate_limiter:
            self.rate_limiter[client_ip] = (current_time, 0)
        
        timestamp, count = self.rate_limiter[client_ip]
        
        # Reset if window has passed
        if current_time - timestamp > RATE_LIMIT_WINDOW:
            count = 0
            timestamp = current_time
        
        # Check if rate limit exceeded
        if count >= RATE_LIMIT_REQUESTS:
            return False
            
        # Increment count
        self.rate_limiter[client_ip] = (timestamp, count + 1)
        return True
    
    def _add_security_headers(self, response: Response, request: Request):
        """Add security headers to response"""
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        
        # Import SwaggerConfig here to avoid circular imports
        try:
            from config_swagger import SwaggerConfig
            request_path = request.url.path
            is_swagger_request = SwaggerConfig.is_swagger_route(request_path)
            
            # Use the centralized CSP configuration
            csp_header = SwaggerConfig.get_csp_header(is_swagger_request)
            response.headers["Content-Security-Policy"] = csp_header
            
        except ImportError:
            # Fallback to basic CSP if SwaggerConfig is not available
            response.headers["Content-Security-Policy"] = (
                "default-src 'self'; "
                "script-src 'self' 'unsafe-inline' 'unsafe-eval' https://cdn.jsdelivr.net; "
                "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
                "img-src 'self' data: https:; "
                "font-src 'self' https://cdn.jsdelivr.net; "
                "connect-src 'self' https://api.google.com https://generativelanguage.googleapis.com https://cdn.jsdelivr.net"
            )
        
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "geolocation=(), microphone=(), camera=()"

class InputValidator:
    """Input validation utilities"""
    
    @staticmethod
    def sanitize_string(input_string: str, max_length: int = 1000) -> str:
        """Sanitize string input"""
        if not input_string:
            return ""
            
        # Remove potentially dangerous characters
        dangerous_chars = ["<", ">", "&", "\"", "'", "/", "\\", "=", ";", ":", "(", ")", "{", "}", "[", "]"]
        sanitized = input_string
        
        for char in dangerous_chars:
            sanitized = sanitized.replace(char, "")
            
        # Limit length
        return sanitized[:max_length].strip()
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_password(password: str) -> tuple[bool, str]:
        """Validate password strength"""
        if not password:
            return False, "Password is required"
            
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
            
        if len(password) > 128:
            return False, "Password must be less than 128 characters"
            
        # Check for at least one uppercase, one lowercase, and one digit
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        
        if not (has_upper and has_lower and has_digit):
            return False, "Password must contain at least one uppercase letter, one lowercase letter, and one digit"
            
        return True, ""
    
    @staticmethod
    def validate_file_upload(file) -> tuple[bool, str]:
        """Validate uploaded file"""
        # Check file size (max 10MB)
        max_size = 10 * 1024 * 1024  # 10MB in bytes
        if hasattr(file, 'size') and file.size > max_size:
            return False, "File size exceeds maximum allowed size of 10MB"
        
        # Check file type
        allowed_types = ['image/jpeg', 'image/png', 'image/webp', 'image/gif']
        if hasattr(file, 'content_type') and file.content_type not in allowed_types:
            return False, f"File type {file.content_type} is not allowed. Allowed types: {', '.join(allowed_types)}"
        
        return True, ""

class CSRFProtection:
    """CSRF protection utilities"""
    
    @staticmethod
    def generate_token() -> str:
        """Generate CSRF token"""
        return secrets.token_urlsafe(32)
    
    @staticmethod
    def validate_token(token: str, session_token: str) -> bool:
        """Validate CSRF token"""
        return secrets.compare_digest(token, session_token)