"""
Meal Time Detection Utility

This module provides functionality to automatically detect meal times based on timestamps
and allows for customizable meal time periods.
"""

from datetime import datetime, time
from typing import Optional, Dict, Any
import pytz


class MealTimeDetector:
    """
    Detects meal times based on timestamp analysis
    """
    
    # Default meal time ranges (24-hour format)
    DEFAULT_MEAL_TIMES = {
        "breakfast": {"start": time(6, 0), "end": time(10, 30)},
        "lunch": {"start": time(11, 0), "end": time(15, 0)},
        "tea_time": {"start": time(15, 30), "end": time(17, 30)},
        "dinner": {"start": time(18, 0), "end": time(22, 0)},
        "late_night": {"start": time(22, 30), "end": time(5, 59)}
    }
    
    def __init__(self, timezone: str = "Asia/Kuala_Lumpur"):
        """
        Initialize the meal time detector
        
        Args:
            timezone: Timezone for meal time detection (default: Malaysia timezone)
        """
        self.timezone = pytz.timezone(timezone)
        self.meal_times = self.DEFAULT_MEAL_TIMES.copy()
    
    def detect_meal_time(self, timestamp: Optional[datetime] = None) -> str:
        """
        Detect meal time based on timestamp
        
        Args:
            timestamp: The timestamp to analyze (defaults to current time)
            
        Returns:
            str: The detected meal time ('breakfast', 'lunch', 'tea_time', 'dinner', 'late_night')
        """
        if timestamp is None:
            timestamp = datetime.now(self.timezone)
        elif timestamp.tzinfo is None:
            # Assume local timezone if no timezone info
            timestamp = self.timezone.localize(timestamp)
        else:
            # Convert to local timezone
            timestamp = timestamp.astimezone(self.timezone)
        
        current_time = timestamp.time()
        
        # Check each meal time range
        for meal_type, time_range in self.meal_times.items():
            if meal_type == "late_night":
                # Special handling for late night (crosses midnight)
                if current_time >= time_range["start"] or current_time <= time_range["end"]:
                    return meal_type
            else:
                if time_range["start"] <= current_time <= time_range["end"]:
                    return meal_type
        
        # Default fallback based on time of day
        hour = current_time.hour
        if 6 <= hour < 11:
            return "breakfast"
        elif 11 <= hour < 15:
            return "lunch"
        elif 15 <= hour < 18:
            return "tea_time"
        elif 18 <= hour < 23:
            return "dinner"
        else:
            return "late_night"
    
    def get_meal_time_info(self, meal_type: str) -> Dict[str, Any]:
        """
        Get information about a specific meal time
        
        Args:
            meal_type: The meal type to get info for
            
        Returns:
            dict: Information about the meal time including display name, emoji, and time range
        """
        meal_info = {
            "breakfast": {
                "display_name": "Breakfast",
                "emoji": "🍳",
                "description": "Morning meal to start your day",
                "typical_time": "7:00 AM - 10:30 AM"
            },
            "lunch": {
                "display_name": "Lunch", 
                "emoji": "🥗",
                "description": "Midday meal for sustained energy",
                "typical_time": "11:00 AM - 3:00 PM"
            },
            "tea_time": {
                "display_name": "Tea Time",
                "emoji": "🫖",
                "description": "Afternoon snack or light meal",
                "typical_time": "3:30 PM - 5:30 PM"
            },
            "dinner": {
                "display_name": "Dinner",
                "emoji": "🍽️", 
                "description": "Evening meal to end your day",
                "typical_time": "6:00 PM - 10:00 PM"
            },
            "late_night": {
                "display_name": "Late Night",
                "emoji": "🌙",
                "description": "Late evening or early morning snack",
                "typical_time": "10:30 PM - 6:00 AM"
            }
        }
        
        return meal_info.get(meal_type, {
            "display_name": meal_type.title(),
            "emoji": "🍴",
            "description": "Meal time",
            "typical_time": "Anytime"
        })
    
    def get_all_meal_types(self) -> list:
        """
        Get all available meal types
        
        Returns:
            list: List of all meal type strings
        """
        return list(self.meal_times.keys())
    
    def customize_meal_times(self, custom_times: Dict[str, Dict[str, time]]):
        """
        Customize meal time ranges
        
        Args:
            custom_times: Dictionary with meal types and their start/end times
        """
        for meal_type, time_range in custom_times.items():
            if meal_type in self.meal_times:
                self.meal_times[meal_type].update(time_range)
    
    def is_valid_meal_type(self, meal_type: str) -> bool:
        """
        Check if a meal type is valid
        
        Args:
            meal_type: The meal type to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        return meal_type in self.meal_times
    
    def get_next_meal_time(self, current_time: Optional[datetime] = None) -> str:
        """
        Get the next expected meal time
        
        Args:
            current_time: Current timestamp (defaults to now)
            
        Returns:
            str: The next meal time
        """
        if current_time is None:
            current_time = datetime.now(self.timezone)
        elif current_time.tzinfo is None:
            current_time = self.timezone.localize(current_time)
        else:
            current_time = current_time.astimezone(self.timezone)
        
        current_hour = current_time.hour
        
        if current_hour < 6:
            return "breakfast"
        elif current_hour < 11:
            return "lunch"
        elif current_hour < 15:
            return "tea_time"
        elif current_hour < 18:
            return "dinner"
        else:
            return "breakfast"  # Next day breakfast


# Global instance for easy access
meal_time_detector = MealTimeDetector()


def detect_meal_time_from_timestamp(timestamp: Optional[datetime] = None) -> str:
    """
    Convenience function to detect meal time from timestamp
    
    Args:
        timestamp: The timestamp to analyze
        
    Returns:
        str: The detected meal time
    """
    return meal_time_detector.detect_meal_time(timestamp)


def get_meal_time_display_info(meal_type: str) -> Dict[str, Any]:
    """
    Convenience function to get meal time display information
    
    Args:
        meal_type: The meal type
        
    Returns:
        dict: Display information for the meal type
    """
    return meal_time_detector.get_meal_time_info(meal_type)