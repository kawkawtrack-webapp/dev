"""
Redis service for caching meal analysis results.

This module provides Redis caching functionality for meal analysis results
to improve performance and reduce API calls to external services.
"""

import json
import logging
from typing import Dict, Any, Optional
import redis
from backend.config import REDIS_HOST, REDIS_PORT, REDIS_DB, REDIS_PASSWORD

logger = logging.getLogger(__name__)

class RedisService:
    """Service for Redis caching operations."""
    
    def __init__(self):
        """Initialize Redis connection."""
        try:
            self.redis_client = redis.Redis(
                host=REDIS_HOST,
                port=REDIS_PORT,
                db=REDIS_DB,
                password=REDIS_PASSWORD if REDIS_PASSWORD else None,
                decode_responses=True
            )
            # Test connection
            self.redis_client.ping()
            logger.info("Redis connection established successfully")
        except Exception as e:
            logger.warning(f"Failed to connect to Redis: {e}. Caching will be disabled.")
            self.redis_client = None
    
    def is_available(self) -> bool:
        """Check if Redis is available."""
        return self.redis_client is not None
    
    def get_cached_meal_analysis(self, image_hash: str) -> Optional[Dict[str, Any]]:
        """Get cached meal analysis result by image hash.
        
        Args:
            image_hash: Hash of the image for identification
            
        Returns:
            Cached meal analysis result or None if not found
        """
        if not self.is_available():
            return None
            
        try:
            cached_data = self.redis_client.get(f"meal_analysis:{image_hash}")
            if cached_data:
                logger.info(f"Cache hit for meal analysis: {image_hash}")
                return json.loads(cached_data)
            return None
        except Exception as e:
            logger.error(f"Error getting cached meal analysis: {e}")
            return None
    
    def cache_meal_analysis(self, image_hash: str, analysis_result: Dict[str, Any], ttl: int = 3600) -> bool:
        """Cache meal analysis result.
        
        Args:
            image_hash: Hash of the image for identification
            analysis_result: Meal analysis result to cache
            ttl: Time to live in seconds (default: 1 hour)
            
        Returns:
            True if caching was successful, False otherwise
        """
        if not self.is_available():
            return False
            
        try:
            self.redis_client.setex(
                f"meal_analysis:{image_hash}",
                ttl,
                json.dumps(analysis_result)
            )
            logger.info(f"Cached meal analysis: {image_hash}")
            return True
        except Exception as e:
            logger.error(f"Error caching meal analysis: {e}")
            return False
    
    def get_cached_nutrition_data(self, food_name: str) -> Optional[Dict[str, Any]]:
        """Get cached nutrition data for a food item.
        
        Args:
            food_name: Name of the food item
            
        Returns:
            Cached nutrition data or None if not found
        """
        if not self.is_available():
            return None
            
        try:
            cached_data = self.redis_client.get(f"nutrition:{food_name.lower()}")
            if cached_data:
                logger.info(f"Cache hit for nutrition data: {food_name}")
                return json.loads(cached_data)
            return None
        except Exception as e:
            logger.error(f"Error getting cached nutrition data: {e}")
            return None
    
    def cache_nutrition_data(self, food_name: str, nutrition_data: Dict[str, Any], ttl: int = 86400) -> bool:
        """Cache nutrition data for a food item.
        
        Args:
            food_name: Name of the food item
            nutrition_data: Nutrition data to cache
            ttl: Time to live in seconds (default: 24 hours)
            
        Returns:
            True if caching was successful, False otherwise
        """
        if not self.is_available():
            return False
            
        try:
            self.redis_client.setex(
                f"nutrition:{food_name.lower()}",
                ttl,
                json.dumps(nutrition_data)
            )
            logger.info(f"Cached nutrition data: {food_name}")
            return True
        except Exception as e:
            logger.error(f"Error caching nutrition data: {e}")
            return False
    
    def invalidate_cache(self, pattern: str) -> bool:
        """Invalidate cache entries matching a pattern.
        
        Args:
            pattern: Pattern to match (e.g., "meal_analysis:*")
            
        Returns:
            True if invalidation was successful, False otherwise
        """
        if not self.is_available():
            return False
            
        try:
            keys = self.redis_client.keys(pattern)
            if keys:
                self.redis_client.delete(*keys)
                logger.info(f"Invalidated {len(keys)} cache entries matching pattern: {pattern}")
            return True
        except Exception as e:
            logger.error(f"Error invalidating cache: {e}")
            return False

# Create a singleton instance
redis_service = RedisService()
