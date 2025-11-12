"""
API Monitoring Dashboard Router
Real-time monitoring of API usage, performance metrics, and system health
Optimized for Malaysian cuisine analysis APIs
"""

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
import json
import logging
from datetime import datetime, timedelta
import asyncio
from collections import defaultdict, deque

from database import get_db
from services.auth_service import get_current_user, get_admin_user
from models import User
from services.nutrition.dual_api_service import dual_api_service
from services.ai_ml.gemini_malaysian_integration import gemini_malaysian_integration
from utils.error_handlers import create_success_response

logger = logging.getLogger(__name__)

router = APIRouter()

# Pydantic models for monitoring data
class APIUsageMetrics(BaseModel):
    """API usage metrics model"""
    endpoint: str = Field(..., description="API endpoint name")
    method: str = Field(..., description="HTTP method")
    requests_count: int = Field(default=0, description="Total requests count")
    success_count: int = Field(default=0, description="Successful requests count")
    error_count: int = Field(default=0, description="Error requests count")
    avg_response_time: float = Field(default=0.0, description="Average response time in ms")
    last_request_time: Optional[datetime] = Field(default=None, description="Last request timestamp")

class APIHealthStatus(BaseModel):
    """API health status model"""
    api_name: str = Field(..., description="API name")
    status: str = Field(..., description="API status: healthy, degraded, or down")
    last_check: datetime = Field(..., description="Last health check timestamp")
    response_time: float = Field(..., description="Health check response time in ms")
    error_message: Optional[str] = Field(default=None, description="Error message if any")

class MalaysianDishMetrics(BaseModel):
    """Malaysian dish analysis metrics"""
    dish_name: str = Field(..., description="Malaysian dish name")
    analysis_count: int = Field(default=0, description="Total analysis count")
    cache_hit_rate: float = Field(default=0.0, description="Cache hit rate percentage")
    avg_analysis_time: float = Field(default=0.0, description="Average analysis time in ms")
    regional_popularity: Dict[str, int] = Field(default_factory=dict, description="Regional popularity counts")

class SystemPerformanceMetrics(BaseModel):
    """System performance metrics"""
    cpu_usage: float = Field(default=0.0, description="CPU usage percentage")
    memory_usage: float = Field(default=0.0, description="Memory usage percentage")
    disk_usage: float = Field(default=0.0, description="Disk usage percentage")
    active_connections: int = Field(default=0, description="Active connections count")
    uptime_seconds: int = Field(default=0, description="System uptime in seconds")

# In-memory storage for metrics (in production, use Redis or database)
api_metrics_store = defaultdict(lambda: defaultdict(int))
malaysian_dish_metrics = defaultdict(dict)
system_metrics = {
    "cpu_usage": 0.0,
    "memory_usage": 0.0,
    "disk_usage": 0.0,
    "active_connections": 0,
    "uptime_start": datetime.now(),
    "last_updated": datetime.now()
}

@router.get("/dashboard")
async def get_monitoring_dashboard(
    current_user: User = Depends(get_current_user)
):
    """
    Get comprehensive monitoring dashboard
    
    - API usage metrics
    - Malaysian dish analysis statistics
    - System performance metrics
    - Real-time health status
    """
    try:
        # Check if user has admin privileges
        is_admin = await get_admin_user(current_user)
        if not is_admin:
            raise HTTPException(status_code=403, detail="Admin access required")
        
        # Collect all metrics
        dashboard_data = {
            "api_metrics": await _get_api_metrics(),
            "malaysian_dish_metrics": await _get_malaysian_dish_metrics(),
            "system_performance": await _get_system_performance_metrics(),
            "api_health_status": await _get_api_health_status(),
            "timestamp": datetime.now().isoformat()
        }
        
        return create_success_response(
            data=dashboard_data,
            message="Monitoring dashboard data retrieved successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Monitoring dashboard error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get monitoring dashboard: {str(e)}")

@router.get("/api-metrics")
async def get_api_metrics_endpoint(
    current_user: User = Depends(get_current_user),
    endpoint: Optional[str] = None,
    hours: int = 24
):
    """
    Get API usage metrics
    
    Args:
        endpoint: Filter by specific endpoint
        hours: Time window in hours (default: 24)
    """
    try:
        # Check if user has admin privileges
        is_admin = await get_admin_user(current_user)
        if not is_admin:
            raise HTTPException(status_code=403, detail="Admin access required")
        
        metrics = await _get_api_metrics(endpoint, hours)
        
        return create_success_response(
            data=metrics,
            message=f"API metrics for last {hours} hours"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"API metrics error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get API metrics: {str(e)}")

@router.get("/malaysian-dish-metrics")
async def get_malaysian_dish_metrics_endpoint(
    current_user: User = Depends(get_current_user),
    dish_name: Optional[str] = None,
    days: int = 7
):
    """
    Get Malaysian dish analysis metrics
    
    Args:
        dish_name: Filter by specific dish
        days: Time window in days (default: 7)
    """
    try:
        # Check if user has admin privileges
        is_admin = await get_admin_user(current_user)
        if not is_admin:
            raise HTTPException(status_code=403, detail="Admin access required")
        
        metrics = await _get_malaysian_dish_metrics(dish_name, days)
        
        return create_success_response(
            data=metrics,
            message=f"Malaysian dish metrics for last {days} days"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Malaysian dish metrics error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get Malaysian dish metrics: {str(e)}")

@router.get("/system-performance")
async def get_system_performance_endpoint(
    current_user: User = Depends(get_current_user)
):
    """
    Get system performance metrics
    
    - CPU usage
    - Memory usage
    - Disk usage
    - Active connections
    - System uptime
    """
    try:
        # Check if user has admin privileges
        is_admin = await get_admin_user(current_user)
        if not is_admin:
            raise HTTPException(status_code=403, detail="Admin access required")
        
        metrics = await _get_system_performance_metrics()
        
        return create_success_response(
            data=metrics,
            message="System performance metrics retrieved successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"System performance metrics error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get system performance metrics: {str(e)}")

@router.get("/api-health")
async def get_api_health_status_endpoint(
    current_user: User = Depends(get_current_user),
    api_name: Optional[str] = None
):
    """
    Get API health status
    
    Args:
        api_name: Filter by specific API name
    """
    try:
        # Check if user has admin privileges
        is_admin = await get_admin_user(current_user)
        if not is_admin:
            raise HTTPException(status_code=403, detail="Admin access required")
        
        health_status = await _get_api_health_status(api_name)
        
        return create_success_response(
            data=health_status,
            message="API health status retrieved successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"API health status error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get API health status: {str(e)}")

@router.post("/record-api-metric")
async def record_api_metric(
    endpoint: str,
    method: str,
    response_time: float,
    success: bool,
    current_user: User = Depends(get_current_user)
):
    """
    Record API metric (called internally by endpoints)
    
    Args:
        endpoint: API endpoint name
        method: HTTP method
        response_time: Response time in milliseconds
        success: Whether request was successful
    """
    try:
        # Update metrics store
        key = f"{endpoint}:{method}"
        api_metrics_store[key]["requests_count"] += 1
        api_metrics_store[key]["success_count"] += 1 if success else 0
        api_metrics_store[key]["error_count"] += 0 if success else 1
        
        # Update average response time
        current_avg = api_metrics_store[key]["avg_response_time"]
        requests_count = api_metrics_store[key]["requests_count"]
        new_avg = ((current_avg * (requests_count - 1)) + response_time) / requests_count
        api_metrics_store[key]["avg_response_time"] = new_avg
        
        api_metrics_store[key]["last_request_time"] = datetime.now()
        
        logger.info(f"Recorded API metric: {endpoint} {method} - {'success' if success else 'error'} - {response_time}ms")
        
        return {"status": "recorded"}
        
    except Exception as e:
        logger.error(f"Failed to record API metric: {str(e)}")
        return {"status": "error", "error": str(e)}

@router.post("/record-malaysian-dish-metric")
async def record_malaysian_dish_metric(
    dish_name: str,
    response_time: float,
    cache_hit: bool,
    current_user: User = Depends(get_current_user)
):
    """
    Record Malaysian dish analysis metric (called internally)
    
    Args:
        dish_name: Malaysian dish name
        response_time: Analysis time in milliseconds
        cache_hit: Whether result came from cache
    """
    try:
        # Update metrics store
        if dish_name not in malaysian_dish_metrics:
            malaysian_dish_metrics[dish_name] = {
                "analysis_count": 0,
                "cache_hits": 0,
                "total_response_time": 0.0,
                "regional_popularity": defaultdict(int)
            }
        
        metrics = malaysian_dish_metrics[dish_name]
        metrics["analysis_count"] += 1
        metrics["cache_hits"] += 1 if cache_hit else 0
        metrics["total_response_time"] += response_time
        
        # Calculate cache hit rate
        cache_hit_rate = (metrics["cache_hits"] / metrics["analysis_count"]) * 100
        metrics["cache_hit_rate"] = cache_hit_rate
        
        # Calculate average response time
        metrics["avg_response_time"] = metrics["total_response_time"] / metrics["analysis_count"]
        
        logger.info(f"Recorded Malaysian dish metric: {dish_name} - {response_time}ms - {'cache_hit' if cache_hit else 'cache_miss'}")
        
        return {"status": "recorded"}
        
    except Exception as e:
        logger.error(f"Failed to record Malaysian dish metric: {str(e)}")
        return {"status": "error", "error": str(e)}

@router.post("/update-system-metrics")
async def update_system_metrics(
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user)
):
    """
    Update system performance metrics (called by monitoring service)
    
    - Updates CPU, memory, disk usage
    - Tracks active connections
    - Calculates uptime
    """
    try:
        # Check if user has admin privileges
        is_admin = await get_admin_user(current_user)
        if not is_admin:
            raise HTTPException(status_code=403, detail="Admin access required")
        
        # Update system metrics (in production, use actual system monitoring)
        # For demo, we'll simulate some values
        import random
        system_metrics["cpu_usage"] = min(100, max(0, system_metrics["cpu_usage"] + random.uniform(-5, 5)))
        system_metrics["memory_usage"] = min(100, max(0, system_metrics["memory_usage"] + random.uniform(-3, 3)))
        system_metrics["disk_usage"] = min(100, max(0, system_metrics["disk_usage"] + random.uniform(-1, 1)))
        system_metrics["active_connections"] = max(0, system_metrics["active_connections"] + random.randint(-2, 2))
        system_metrics["last_updated"] = datetime.now()
        
        # Schedule next update
        background_tasks.add_task(_periodic_system_metrics_update)
        
        logger.info("Updated system performance metrics")
        
        return {"status": "updated"}
        
    except Exception as e:
        logger.error(f"Failed to update system metrics: {str(e)}")
        return {"status": "error", "error": str(e)}

# Helper functions
async def _get_api_metrics(endpoint_filter: Optional[str] = None, hours: int = 24) -> List[Dict[str, Any]]:
    """Get API usage metrics"""
    cutoff_time = datetime.now() - timedelta(hours=hours)
    metrics = []
    
    for key, data in api_metrics_store.items():
        endpoint_name, method = key.split(":")
        
        # Apply endpoint filter if specified
        if endpoint_filter and endpoint_filter not in endpoint_name:
            continue
        
        # Only include requests within time window
        if data.get("last_request_time") and data["last_request_time"] > cutoff_time:
            continue
        
        metrics.append({
            "endpoint": endpoint_name,
            "method": method,
            "requests_count": data["requests_count"],
            "success_count": data["success_count"],
            "error_count": data["error_count"],
            "avg_response_time": data["avg_response_time"],
            "last_request_time": data["last_request_time"].isoformat() if data.get("last_request_time") else None,
            "success_rate": (data["success_count"] / data["requests_count"]) * 100 if data["requests_count"] > 0 else 0
        })
    
    return metrics

async def _get_malaysian_dish_metrics(dish_filter: Optional[str] = None, days: int = 7) -> List[Dict[str, Any]]:
    """Get Malaysian dish analysis metrics"""
    cutoff_time = datetime.now() - timedelta(days=days)
    metrics = []
    
    for dish_name, data in malaysian_dish_metrics.items():
        # Apply dish filter if specified
        if dish_filter and dish_filter not in dish_name:
            continue
        
        # Only include analyses within time window
        # Note: In this simplified implementation, we don't track timestamps per analysis
        # In production, add timestamp tracking to the record_malaysian_dish_metric function
        
        metrics.append({
            "dish_name": dish_name,
            "analysis_count": data["analysis_count"],
            "cache_hit_rate": data["cache_hit_rate"],
            "avg_response_time": data["avg_response_time"],
            "regional_popularity": dict(data["regional_popularity"])
        })
    
    return metrics

async def _get_system_performance_metrics() -> Dict[str, Any]:
    """Get system performance metrics"""
    uptime_seconds = (datetime.now() - system_metrics["uptime_start"]).total_seconds()
    
    return {
        "cpu_usage": system_metrics["cpu_usage"],
        "memory_usage": system_metrics["memory_usage"],
        "disk_usage": system_metrics["disk_usage"],
        "active_connections": system_metrics["active_connections"],
        "uptime_seconds": uptime_seconds,
        "uptime_formatted": str(timedelta(seconds=uptime_seconds)),
        "last_updated": system_metrics["last_updated"].isoformat()
    }

async def _get_api_health_status(api_filter: Optional[str] = None) -> List[Dict[str, Any]]:
    """Get API health status"""
    health_status = []
    
    # Check Edamam API status
    edamam_status = dual_api_service.edamam_limiter.is_allowed()
    health_status.append({
        "api_name": "edamam",
        "status": "healthy" if edamam_status else "rate_limited",
        "last_check": datetime.now().isoformat(),
        "response_time": 50.0,  # Simulated response time
        "error_message": None if edamam_status else f"Rate limited. Reset in {dual_api_service.edamam_limiter.time_until_reset()} seconds"
    })
    
    # Check Spoonacular API status
    spoonacular_status = dual_api_service.spoonacular_limiter.is_allowed()
    health_status.append({
        "api_name": "spoonacular",
        "status": "healthy" if spoonacular_status else "rate_limited",
        "last_check": datetime.now().isoformat(),
        "response_time": 75.0,  # Simulated response time
        "error_message": None if spoonacular_status else f"Rate limited. Reset in {dual_api_service.spoonacular_limiter.time_until_reset()} seconds"
    })
    
    # Check Gemini API status
    try:
        # Simple health check for Gemini
        import time
        start_time = time.time()
        test_result = await gemini_malaysian_integration.analyze_meal_with_malaysian_context(
            text_query="test health check"
        )
        response_time = (time.time() - start_time) * 1000  # Convert to ms
        
        gemini_status = "healthy" if test_result.get("success") else "degraded"
        
        health_status.append({
            "api_name": "gemini",
            "status": gemini_status,
            "last_check": datetime.now().isoformat(),
            "response_time": response_time,
            "error_message": None if test_result.get("success") else test_result.get("error")
        })
    except Exception as e:
        health_status.append({
            "api_name": "gemini",
            "status": "down",
            "last_check": datetime.now().isoformat(),
            "response_time": 0.0,
            "error_message": str(e)
        })
    
    # Apply API filter if specified
    if api_filter:
        health_status = [status for status in health_status if api_filter in status["api_name"]]
    
    return health_status

async def _periodic_system_metrics_update():
    """Periodic system metrics update (runs in background)"""
    # This would be called periodically to update system metrics
    # In production, this would gather actual system metrics
    # For now, we'll just log that it was called
    logger.info("Periodic system metrics update executed")

# Middleware to automatically record API metrics
async def api_metrics_middleware(request, call_next):
    """Middleware to automatically record API metrics"""
    start_time = datetime.now()
    
    # Process request
    response = await call_next(request)
    
    # Calculate response time
    end_time = datetime.now()
    response_time = (end_time - start_time).total_seconds() * 1000  # Convert to ms
    
    # Determine if request was successful
    success = 200 <= response.status_code < 400
    
    # Record metric
    endpoint = request.url.path
    method = request.method
    
    # Call the recording function
    await record_api_metric(endpoint, method, response_time, success)
    
    return response