"""
KawKaw Track - Centralized Logging Utility
Professional logging system to replace console.log statements throughout the application
"""

import logging
import logging.handlers
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional
import json
import traceback

from config import LOG_LEVEL, LOG_FILE, LOG_FORMAT, DEBUG, APP_NAME


class ColoredFormatter(logging.Formatter):
    """
    Custom formatter to add colors to console output in development
    """

    # ANSI color codes
    COLORS = {
        "DEBUG": "\033[36m",  # Cyan
        "INFO": "\033[32m",  # Green
        "WARNING": "\033[33m",  # Yellow
        "ERROR": "\033[31m",  # Red
        "CRITICAL": "\033[35m",  # Magenta
        "ENDC": "\033[0m",  # End color
    }

    def format(self, record):
        if DEBUG and hasattr(sys.stderr, "isatty") and sys.stderr.isatty():
            # Add color in development console output
            color = self.COLORS.get(record.levelname, "")
            record.levelname = f"{color}{record.levelname}{self.COLORS['ENDC']}"

        return super().format(record)


class JSONFormatter(logging.Formatter):
    """
    Custom formatter for structured JSON logging in production
    """

    def format(self, record):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        # Add exception info if present
        if record.exc_info:
            log_entry["exception"] = {
                "type": record.exc_info[0].__name__,
                "message": str(record.exc_info[1]),
                "traceback": traceback.format_exception(*record.exc_info),
            }

        # Add extra fields if present
        if hasattr(record, "user_id"):
            log_entry["user_id"] = record.user_id
        if hasattr(record, "request_id"):
            log_entry["request_id"] = record.request_id
        if hasattr(record, "endpoint"):
            log_entry["endpoint"] = record.endpoint

        return json.dumps(log_entry)


class KKTLogger:
    """
    Main logger class for KawKaw Track application
    """

    _loggers = {}
    _configured = False

    @classmethod
    def setup_logging(cls):
        """
        Setup application-wide logging configuration
        """
        if cls._configured:
            return

        # Create logs directory
        log_dir = Path(LOG_FILE).parent
        log_dir.mkdir(parents=True, exist_ok=True)

        # Root logger configuration
        root_logger = logging.getLogger()
        root_logger.setLevel(LOG_LEVEL)

        # Clear existing handlers
        root_logger.handlers.clear()

        # Console handler for development
        if DEBUG:
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setLevel(logging.DEBUG)
            console_formatter = ColoredFormatter(LOG_FORMAT)
            console_handler.setFormatter(console_formatter)
            root_logger.addHandler(console_handler)

        # File handler for all environments
        file_handler = logging.handlers.RotatingFileHandler(
            LOG_FILE,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
            encoding="utf-8",
        )
        file_handler.setLevel(LOG_LEVEL)

        # Use JSON formatter in production, simple format in development
        if DEBUG:
            file_formatter = logging.Formatter(LOG_FORMAT)
        else:
            file_formatter = JSONFormatter()

        file_handler.setFormatter(file_formatter)
        root_logger.addHandler(file_handler)

        # Error file handler for errors and above
        error_handler = logging.handlers.RotatingFileHandler(
            LOG_FILE.replace(".log", "_errors.log"),
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=3,
            encoding="utf-8",
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(file_formatter)
        root_logger.addHandler(error_handler)

        # Set third-party library log levels
        logging.getLogger("urllib3").setLevel(logging.WARNING)
        logging.getLogger("requests").setLevel(logging.WARNING)
        logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
        logging.getLogger("uvicorn.access").setLevel(logging.INFO)

        cls._configured = True

        # Log startup message
        logger = cls.get_logger("system")
        logger.info(f"🚀 {APP_NAME} logging system initialized")

    @classmethod
    def get_logger(cls, name: str) -> logging.Logger:
        """
        Get or create a logger with the given name

        Args:
            name: Logger name (typically module name)

        Returns:
            Configured logger instance
        """
        if not cls._configured:
            cls.setup_logging()

        if name not in cls._loggers:
            logger = logging.getLogger(name)
            cls._loggers[name] = logger

        return cls._loggers[name]


# Convenience functions for different log levels
def get_logger(name: str = None) -> logging.Logger:
    """
    Get a logger instance

    Args:
        name: Logger name, defaults to calling module name

    Returns:
        Logger instance
    """
    if name is None:
        # Get the calling module name
        frame = sys._getframe(1)
        name = frame.f_globals.get("__name__", "unknown")

    return KKTLogger.get_logger(name)


def log_api_request(
    endpoint: str,
    method: str,
    user_id: Optional[str] = None,
    request_id: Optional[str] = None,
):
    """
    Log API request with structured data

    Args:
        endpoint: API endpoint path
        method: HTTP method
        user_id: User ID if authenticated
        request_id: Request tracking ID
    """
    logger = get_logger("api")
    extra = {
        "endpoint": endpoint,
        "method": method,
        "user_id": user_id,
        "request_id": request_id,
    }
    logger.info(f"API Request: {method} {endpoint}", extra=extra)


def log_api_response(
    endpoint: str,
    method: str,
    status_code: int,
    duration_ms: float,
    user_id: Optional[str] = None,
    request_id: Optional[str] = None,
):
    """
    Log API response with performance metrics

    Args:
        endpoint: API endpoint path
        method: HTTP method
        status_code: HTTP status code
        duration_ms: Request duration in milliseconds
        user_id: User ID if authenticated
        request_id: Request tracking ID
    """
    logger = get_logger("api")
    extra = {
        "endpoint": endpoint,
        "method": method,
        "status_code": status_code,
        "duration_ms": duration_ms,
        "user_id": user_id,
        "request_id": request_id,
    }

    if status_code < 400:
        logger.info(
            f"API Response: {method} {endpoint} - {status_code} ({duration_ms}ms)",
            extra=extra,
        )
    elif status_code < 500:
        logger.warning(
            f"API Client Error: {method} {endpoint} - {status_code} ({duration_ms}ms)",
            extra=extra,
        )
    else:
        logger.error(
            f"API Server Error: {method} {endpoint} - {status_code} ({duration_ms}ms)",
            extra=extra,
        )


def log_user_action(action: str, user_id: str, details: Optional[dict] = None):
    """
    Log user actions for analytics and debugging

    Args:
        action: Action description
        user_id: User ID
        details: Additional action details
    """
    logger = get_logger("user_action")
    extra = {"user_id": user_id}

    if details:
        extra.update(details)

    logger.info(f"User Action: {action}", extra=extra)


def log_ai_interaction(
    service: str,
    user_id: str,
    prompt_tokens: int,
    response_tokens: int,
    cost: Optional[float] = None,
):
    """
    Log AI service interactions for monitoring and cost tracking

    Args:
        service: AI service name (openai, gemini, etc.)
        user_id: User ID
        prompt_tokens: Number of tokens in prompt
        response_tokens: Number of tokens in response
        cost: Estimated cost if available
    """
    logger = get_logger("ai_service")
    extra = {
        "user_id": user_id,
        "service": service,
        "prompt_tokens": prompt_tokens,
        "response_tokens": response_tokens,
        "total_tokens": prompt_tokens + response_tokens,
        "cost": cost,
    }

    logger.info(
        f"AI Interaction: {service} - {prompt_tokens + response_tokens} tokens",
        extra=extra,
    )


def log_security_event(
    event: str,
    user_id: Optional[str] = None,
    ip_address: Optional[str] = None,
    details: Optional[dict] = None,
):
    """
    Log security-related events

    Args:
        event: Security event description
        user_id: User ID if available
        ip_address: Client IP address
        details: Additional event details
    """
    logger = get_logger("security")
    extra = {"user_id": user_id, "ip_address": ip_address, "event_type": "security"}

    if details:
        extra.update(details)

    logger.warning(f"Security Event: {event}", extra=extra)


def log_performance_metric(
    metric_name: str,
    value: float,
    unit: str = "ms",
    user_id: Optional[str] = None,
    endpoint: Optional[str] = None,
):
    """
    Log performance metrics

    Args:
        metric_name: Name of the metric
        value: Metric value
        unit: Unit of measurement
        user_id: User ID if relevant
        endpoint: API endpoint if relevant
    """
    logger = get_logger("performance")
    extra = {
        "metric_name": metric_name,
        "value": value,
        "unit": unit,
        "user_id": user_id,
        "endpoint": endpoint,
    }

    logger.info(f"Performance Metric: {metric_name} = {value}{unit}", extra=extra)


# Initialize logging when module is imported
KKTLogger.setup_logging()

# Export main logger function
__all__ = [
    "get_logger",
    "log_api_request",
    "log_api_response",
    "log_user_action",
    "log_ai_interaction",
    "log_security_event",
    "log_performance_metric",
    "KKTLogger",
]
