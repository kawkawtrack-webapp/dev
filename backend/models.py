"""
SQLAlchemy Models for KawKawTrack Application

This module contains all database model definitions for the KKT web application.
"""

from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime

Base = declarative_base()


class User(Base):
    """User model for authentication and profile management"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    first_name = Column(String(50))
    last_name = Column(String(50))
    date_of_birth = Column(DateTime, index=True)  # Added index for age-based queries
    gender = Column(String(20))  # male, female, other, prefer_not_to_say
    phone_number = Column(String(20))
    height = Column(Float)  # cm
    weight = Column(Float)  # kg
    activity_level = Column(String(30))  # sedentary, lightly_active, moderately_active, very_active, extremely_active
    health_goals = Column(String(100))  # weight_loss, weight_gain, muscle_gain, maintain_weight, improve_fitness
    dietary_preferences = Column(String(50))  # vegetarian, vegan, keto, paleo, mediterranean, none
    allergies = Column(Text)  # JSON string
    medical_conditions = Column(Text)  # JSON string
    avatar_url = Column(String(255))
    preferred_language = Column(String(10), default="en")
    timezone = Column(String(50))
    pdpa_consent = Column(Boolean, default=False)
    pdpa_consent_date = Column(DateTime)
    marketing_consent = Column(Boolean, default=False)
    data_processing_consent = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True, index=True)  # Added index for active user queries
    is_verified = Column(Boolean, default=False)
    is_demo_user = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now(), index=True)  # Added index for time-based queries
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    last_login = Column(DateTime, index=True)  # Added index for login tracking

    # Relationships
    meal_images = relationship("MealImage", back_populates="user")
    health_metrics = relationship("UserHealthMetric", back_populates="user")
    nutrition_goals = relationship("NutritionGoal", back_populates="user")
    daily_summaries = relationship("DailyNutritionSummary", back_populates="user")
    mood_tracking = relationship("MoodTracking", back_populates="user")
    water_intake = relationship("WaterIntake", back_populates="user")
    exercise_logs = relationship("ExerciseLog", back_populates="user")
    user_badges = relationship("UserBadge", back_populates="user")
    meals = relationship("Meal", back_populates="user")
    preferences = relationship("UserPreference", back_populates="user", uselist=False)
    

class UserBadge(Base):
    __tablename__ = "user_badges"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    badge_id = Column(Integer, ForeignKey("badges.id"))
    awarded_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="user_badges")
    badge = relationship("Badge", back_populates="user_badges")


class Badge(Base):
    __tablename__ = "badges"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)

    user_badges = relationship("UserBadge", back_populates="badge")


class Meal(Base):
    """Meal model for individual food entries"""
    __tablename__ = "meals"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)  # Added index for user meal queries
    meal_type = Column(String(20))  # breakfast, lunch, dinner, snack
    food_name = Column(String(100), nullable=False, index=True)  # Added index for food search
    quantity = Column(Float, nullable=False)
    unit = Column(String(20), nullable=False)  # grams, oz, cups, etc.
    calories = Column(Float)
    protein = Column(Float)
    carbs = Column(Float)
    fat = Column(Float)
    fiber = Column(Float)
    sugar = Column(Float)
    sodium = Column(Float)
    created_at = Column(DateTime, default=func.now())
    meal_date = Column(DateTime, nullable=False, index=True)  # Added index for date-based meal queries

    # Relationships
    user = relationship("User", back_populates="meals")


class MealImage(Base):
    """Meal image model for food recognition"""
    __tablename__ = "meal_images"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)  # Added index for user image queries
    image_url = Column(String(255), nullable=False)
    meal_type = Column(String(20))  # breakfast, lunch, dinner, snack
    recognized_foods = Column(Text)  # JSON string
    nutrition_data = Column(Text)  # JSON string
    confidence_score = Column(Float)
    manual_corrections = Column(Text)  # JSON string
    created_at = Column(DateTime, default=func.now())
    meal_date = Column(DateTime, index=True)  # Added index for date-based image queries

    # Relationships
    user = relationship("User", back_populates="meal_images")


class UserHealthMetric(Base):
    """User health metrics tracking"""
    __tablename__ = "user_health_metrics"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    metric_type = Column(String(50), nullable=False)  # weight, body_fat, muscle_mass, etc.
    value = Column(Float, nullable=False)
    unit = Column(String(20))  # kg, %, cm, etc.
    recorded_at = Column(DateTime, default=func.now())
    notes = Column(Text)

    # Relationships
    user = relationship("User", back_populates="health_metrics")


class NutritionGoal(Base):
    """User nutrition goals"""
    __tablename__ = "nutrition_goals"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    goal_type = Column(String(50), nullable=False)  # daily_calories, protein, carbs, fat, etc.
    target_value = Column(Float, nullable=False)
    unit = Column(String(20))  # kcal, g, mg, etc.
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="nutrition_goals")


class DailyNutritionSummary(Base):
    """Daily nutrition summary"""
    __tablename__ = "daily_nutrition_summaries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    date = Column(DateTime, nullable=False)
    total_calories = Column(Float, default=0.0)
    total_protein = Column(Float, default=0.0)
    total_carbs = Column(Float, default=0.0)
    total_fat = Column(Float, default=0.0)
    total_fiber = Column(Float, default=0.0)
    total_sugar = Column(Float, default=0.0)
    total_sodium = Column(Float, default=0.0)
    meal_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="daily_summaries")


class MoodTracking(Base):
    """Mood tracking model"""
    __tablename__ = "mood_tracking"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    mood_score = Column(Integer, nullable=False)  # 1-10 scale
    mood_tags = Column(Text)  # JSON array of mood descriptors
    energy_level = Column(Integer)  # 1-10 scale
    stress_level = Column(Integer)  # 1-10 scale
    sleep_quality = Column(Integer)  # 1-10 scale
    notes = Column(Text)
    recorded_at = Column(DateTime, default=func.now())

    # Relationships
    user = relationship("User", back_populates="mood_tracking")


class WaterIntake(Base):
    """Water intake tracking model"""
    __tablename__ = "water_intake"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    amount = Column(Float, nullable=False)  # in ml
    unit = Column(String(10), default="ml")
    recorded_at = Column(DateTime, default=func.now())

    # Relationships
    user = relationship("User", back_populates="water_intake")


class ExerciseLog(Base):
    """Exercise and workout log"""
    __tablename__ = "exercise_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    exercise_name = Column(String(100), nullable=False)
    exercise_type = Column(String(50))  # cardio, strength, flexibility, etc.
    duration_minutes = Column(Integer)
    distance_km = Column(Float)
    sets = Column(Integer)
    reps = Column(Integer)
    weight_kg = Column(Float)
    calories_burned = Column(Float)
    notes = Column(Text)
    recorded_at = Column(DateTime, default=func.now())

    # Relationships
    user = relationship("User", back_populates="exercise_logs")


class UserPreference(Base):
    """User preferences for application settings"""
    __tablename__ = "user_preferences"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)
    theme = Column(String(20), default="light")
    notifications_enabled = Column(Boolean, default=True)
    meal_reminders = Column(Boolean, default=True)
    water_reminders = Column(Boolean, default=True)
    weekly_reports = Column(Boolean, default=True)
    data_sharing = Column(Boolean, default=False)
    measurement_units = Column(String(10), default="metric")  # metric or imperial
    first_day_of_week = Column(String(10), default="monday")

    # Relationships
    user = relationship("User", back_populates="preferences")


class FoodItem(Base):
    """Food item model for nutrition database"""
    __tablename__ = "food_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    brand = Column(String(100))
    serving_size = Column(String(50))
    serving_unit = Column(String(20))
    calories_per_serving = Column(Float)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    # Relationships
    nutrition_data = relationship("NutritionData", back_populates="food_item", uselist=False)


class NutritionData(Base):
    """Nutrition data for food items"""
    __tablename__ = "nutrition_data"

    id = Column(Integer, primary_key=True, index=True)
    food_item_id = Column(Integer, ForeignKey("food_items.id"), nullable=False)
    protein = Column(Float)
    carbohydrates = Column(Float)
    fat = Column(Float)
    fiber = Column(Float)
    sugar = Column(Float)
    sodium = Column(Float)
    cholesterol = Column(Float)
    potassium = Column(Float)
    calcium = Column(Float)
    iron = Column(Float)
    vitamin_a = Column(Float)
    vitamin_c = Column(Float)
    vitamin_d = Column(Float)

    # Relationships
    food_item = relationship("FoodItem", back_populates="nutrition_data")


class SleepTracking(Base):
    """Sleep tracking model"""
    __tablename__ = "sleep_tracking"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    sleep_date = Column(DateTime, nullable=False)
    bedtime = Column(DateTime)
    wake_time = Column(DateTime)
    duration_hours = Column(Float)
    quality_score = Column(Integer)  # 1-10 scale
    notes = Column(Text)
    recorded_at = Column(DateTime, default=func.now())

    # Relationships
    user = relationship("User", back_populates="sleep_tracking")


# Add the sleep_tracking relationship to User model
User.sleep_tracking = relationship("SleepTracking", back_populates="user")