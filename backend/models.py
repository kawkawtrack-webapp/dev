from sqlalchemy import Column, Integer, String, DateTime, Float, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from db.database import Base
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

# SQLAlchemy Models
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    
    # Personal Information
    first_name = Column(String)
    last_name = Column(String)
    date_of_birth = Column(DateTime)
    gender = Column(String)  # male, female, other, prefer_not_to_say
    phone_number = Column(String)
    
    # Health Profile
    height = Column(Float)  # in cm
    weight = Column(Float)  # in kg
    activity_level = Column(String)  # sedentary, lightly_active, moderately_active, very_active, extremely_active
    health_goals = Column(String)  # weight_loss, weight_gain, muscle_gain, maintain_weight, improve_fitness
    dietary_preferences = Column(String)  # vegetarian, vegan, keto, paleo, mediterranean, none
    allergies = Column(Text)  # JSON string of allergies
    medical_conditions = Column(Text)  # JSON string of conditions
    
    # Avatar and Preferences
    avatar_url = Column(String)
    preferred_language = Column(String, default="en")
    timezone = Column(String)
    
    # PDPA Compliance (Malaysia)
    pdpa_consent = Column(Boolean, default=False)
    pdpa_consent_date = Column(DateTime)
    marketing_consent = Column(Boolean, default=False)
    data_processing_consent = Column(Boolean, default=False)
    
    # Account Status
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime)
    
    # Relationships
    meals = relationship("Meal", back_populates="user")
    health_metrics = relationship("UserHealthMetric", back_populates="user")
    nutrition_goals = relationship("NutritionGoal", back_populates="user")
    daily_nutrition_summaries = relationship("DailyNutritionSummary", back_populates="user")
    mood_tracking = relationship("MoodTracking", back_populates="user")
    water_intake = relationship("WaterIntake", back_populates="user")
    exercise_activities = relationship("ExerciseActivity", back_populates="user")
    user_badges = relationship("UserBadge", back_populates="user")
    user_preferences = relationship("UserPreference", back_populates="user", uselist=False)

class UserHealthMetric(Base):
    __tablename__ = "user_health_metrics"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    date = Column(DateTime)
    weight = Column(Float)  # kg
    body_fat_percentage = Column(Float)
    muscle_mass = Column(Float)  # kg
    water_percentage = Column(Float)
    bone_mass = Column(Float)  # kg
    bmr = Column(Float)  # basal metabolic rate
    visceral_fat = Column(Float)
    blood_pressure_systolic = Column(Integer)
    blood_pressure_diastolic = Column(Integer)
    heart_rate = Column(Integer)
    sleep_hours = Column(Float)
    stress_level = Column(Integer)  # 1-10
    energy_level = Column(Integer)  # 1-10
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    user = relationship("User", back_populates="health_metrics")

class NutritionGoal(Base):
    __tablename__ = "nutrition_goals"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    target_calories = Column(Float)
    target_protein = Column(Float)  # g
    target_carbohydrates = Column(Float)  # g
    target_fat = Column(Float)  # g
    target_fiber = Column(Float)  # g
    target_sodium = Column(Float)  # mg
    target_water = Column(Float)  # L
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    user = relationship("User", back_populates="nutrition_goals")

class DailyNutritionSummary(Base):
    __tablename__ = "daily_nutrition_summaries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    date = Column(DateTime)
    total_calories = Column(Float)
    total_protein = Column(Float)  # g
    total_carbohydrates = Column(Float)  # g
    total_fat = Column(Float)  # g
    total_fiber = Column(Float)  # g
    total_sodium = Column(Float)  # mg
    water_intake = Column(Float)  # L
    meal_count = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    user = relationship("User", back_populates="daily_nutrition_summaries")

class MoodTracking(Base):
    __tablename__ = "mood_tracking"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)
    mood_score = Column(Integer)  # 1-10
    energy_level = Column(Integer)  # 1-10
    stress_level = Column(Integer)  # 1-10
    sleep_quality = Column(Integer)  # 1-10
    mood_tags = Column(Text)  # JSON array: happy, sad, anxious, excited, etc.
    trigger_factors = Column(Text)  # JSON array: work, food, exercise, social, etc.
    notes = Column(Text)
    context = Column(String)  # morning, afternoon, evening, night
    
    # Relationship
    user = relationship("User", back_populates="mood_tracking")

class WaterIntake(Base):
    __tablename__ = "water_intake"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)
    amount = Column(Float)  # mL
    source = Column(String)  # water, tea, coffee, juice, etc.
    temperature = Column(String)  # cold, room, warm, hot
    
    # Relationship
    user = relationship("User", back_populates="water_intake")

class ExerciseActivity(Base):
    __tablename__ = "exercise_activities"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    activity_name = Column(String)
    activity_type = Column(String)  # cardio, strength, flexibility, sports
    duration_minutes = Column(Integer)
    calories_burned = Column(Float)
    intensity = Column(String)  # low, moderate, high
    notes = Column(Text)
    date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    user = relationship("User", back_populates="exercise_activities")

class UserPreference(Base):
    __tablename__ = "user_preferences"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    theme = Column(String, default="light")  # light, dark, auto
    notifications_enabled = Column(Boolean, default=True)
    meal_reminders = Column(Boolean, default=True)
    water_reminders = Column(Boolean, default=True)
    weekly_reports = Column(Boolean, default=True)
    data_sharing = Column(Boolean, default=False)
    measurement_units = Column(String, default="metric")  # metric, imperial
    first_day_of_week = Column(String, default="monday")  # monday, sunday
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    user = relationship("User", back_populates="user_preferences")

class Badge(Base):
    __tablename__ = "badges"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    category = Column(String)
    rarity = Column(String)
    icon = Column(String)
    progress = Column(Integer)
    total = Column(Integer)
    unlocked = Column(Integer)
    
    # Relationships
    user_badges = relationship("UserBadge", back_populates="badge")

class UserBadge(Base):
    __tablename__ = "user_badges"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    badge_id = Column(Integer, ForeignKey("badges.id"))
    earned_at = Column(DateTime, default=datetime.utcnow)
    progress = Column(Float, default=0.0)  # 0.0 to 1.0
    is_active = Column(Boolean, default=True)
    
    # Relationships
    user = relationship("User", back_populates="user_badges")
    badge = relationship("Badge", back_populates="user_badges")

class MealImage(Base):
    __tablename__ = "meal_images"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, unique=True, index=True)
    original_filename = Column(String)
    file_path = Column(String)
    file_size = Column(Integer)
    content_type = Column(String)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship to meals
    meals = relationship("Meal", back_populates="image")

class Meal(Base):
    __tablename__ = "meals"

    id = Column(Integer, primary_key=True, index=True)
    image_id = Column(Integer, ForeignKey("meal_images.id"))
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    scan_timestamp = Column(DateTime, default=datetime.utcnow)
    confidence_score = Column(Float)
    total_calories = Column(Float)
    total_weight = Column(Float)
    meal_type = Column(String)  # breakfast, lunch, dinner, snack
    notes = Column(Text)
    
    # Relationships
    image = relationship("MealImage", back_populates="meals")
    user = relationship("User", back_populates="meals")
    food_items = relationship("FoodItem", back_populates="meal")

class FoodItem(Base):
    __tablename__ = "food_items"

    id = Column(Integer, primary_key=True, index=True)
    meal_id = Column(Integer, ForeignKey("meals.id"))
    food_name = Column(String, index=True)
    food_id = Column(String)  # External API food ID
    confidence = Column(Float)
    serving_size = Column(Float)
    serving_unit = Column(String)
    estimated_weight = Column(Float)
    
    # Relationships
    meal = relationship("Meal", back_populates="food_items")
    nutrition = relationship("NutritionData", back_populates="food_item", uselist=False)

class NutritionData(Base):
    __tablename__ = "nutrition_data"

    id = Column(Integer, primary_key=True, index=True)
    food_item_id = Column(Integer, ForeignKey("food_items.id"))
    
    # Macronutrients
    calories = Column(Float)
    protein = Column(Float)
    carbohydrates = Column(Float)
    fat = Column(Float)
    fiber = Column(Float)
    sugar = Column(Float)
    sodium = Column(Float)
    
    # Micronutrients (optional)
    vitamin_a = Column(Float)
    vitamin_c = Column(Float)
    calcium = Column(Float)
    iron = Column(Float)
    
    # Additional info
    serving_size = Column(Float)
    serving_unit = Column(String)
    
    # Relationship
    food_item = relationship("FoodItem", back_populates="nutrition")

# Pydantic Schemas
class BadgeCreate(BaseModel):
    name: str
    description: str
    category: str
    rarity: str
    icon: str
    progress: int
    total: int
    unlocked: int

class BadgeResponse(BaseModel):
    id: int
    name: str
    description: str
    category: str
    rarity: str
    icon: str
    progress: int
    total: int
    unlocked: int

    class Config:
        from_attributes = True

# Meal-related Pydantic Schemas
class NutritionDataResponse(BaseModel):
    calories: Optional[float] = None
    protein: Optional[float] = None
    carbohydrates: Optional[float] = None
    fat: Optional[float] = None
    fiber: Optional[float] = None
    sugar: Optional[float] = None
    sodium: Optional[float] = None
    vitamin_a: Optional[float] = None
    vitamin_c: Optional[float] = None
    calcium: Optional[float] = None
    iron: Optional[float] = None
    serving_size: Optional[float] = None
    serving_unit: Optional[str] = None

    class Config:
        from_attributes = True

class FoodItemResponse(BaseModel):
    id: int
    food_name: str
    food_id: Optional[str] = None
    confidence: Optional[float] = None
    serving_size: Optional[float] = None
    serving_unit: Optional[str] = None
    estimated_weight: Optional[float] = None
    nutrition: Optional[NutritionDataResponse] = None

    class Config:
        from_attributes = True

class MealImageResponse(BaseModel):
    id: int
    filename: str
    original_filename: str
    file_size: int
    content_type: str
    uploaded_at: datetime

    class Config:
        from_attributes = True

class MealResponse(BaseModel):
    id: int
    scan_timestamp: datetime
    confidence_score: Optional[float] = None
    total_calories: Optional[float] = None
    total_weight: Optional[float] = None
    meal_type: Optional[str] = None
    notes: Optional[str] = None
    image: Optional[MealImageResponse] = None
    food_items: List[FoodItemResponse] = []
    # Enhanced analysis fields
    health_analysis: Optional[dict] = None
    health_insights: Optional[dict] = None
    meal_context: Optional[dict] = None
    total_nutrition: Optional[dict] = None
    analysis_notes: Optional[str] = None

    class Config:
        from_attributes = True

class MealScanRequest(BaseModel):
    meal_type: Optional[str] = None
    notes: Optional[str] = None

class MealScanResponse(BaseModel):
    success: bool
    message: str
    meal: Optional[MealResponse] = None
    error: Optional[str] = None
    # Enhanced analysis data
    health_analysis: Optional[dict] = None
    health_insights: Optional[dict] = None
    meal_context: Optional[dict] = None
    enhanced_food_items: Optional[List[dict]] = []
    total_nutrition: Optional[dict] = None
    analysis_notes: Optional[str] = None

# User Profile Pydantic Schemas
class UserProfileCreate(BaseModel):
    username: str
    email: str
    password: str
    first_name: str
    last_name: str
    date_of_birth: Optional[datetime] = None
    gender: Optional[str] = None
    phone_number: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    activity_level: Optional[str] = None
    health_goals: Optional[str] = None
    dietary_preferences: Optional[str] = None
    allergies: Optional[str] = None
    medical_conditions: Optional[str] = None
    avatar_url: Optional[str] = None
    preferred_language: Optional[str] = "en"
    timezone: Optional[str] = None
    pdpa_consent: bool = False
    marketing_consent: bool = False
    data_processing_consent: bool = False

class UserProfileUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    gender: Optional[str] = None
    phone_number: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    activity_level: Optional[str] = None
    health_goals: Optional[str] = None
    dietary_preferences: Optional[str] = None
    allergies: Optional[str] = None
    medical_conditions: Optional[str] = None
    avatar_url: Optional[str] = None
    preferred_language: Optional[str] = None
    timezone: Optional[str] = None

class UserProfileResponse(BaseModel):
    id: int
    username: str
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    gender: Optional[str] = None
    phone_number: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    activity_level: Optional[str] = None
    health_goals: Optional[str] = None
    dietary_preferences: Optional[str] = None
    allergies: Optional[str] = None
    medical_conditions: Optional[str] = None
    avatar_url: Optional[str] = None
    preferred_language: Optional[str] = None
    timezone: Optional[str] = None
    pdpa_consent: bool
    pdpa_consent_date: Optional[datetime] = None
    marketing_consent: bool
    data_processing_consent: bool
    is_active: bool
    is_verified: bool
    created_at: datetime
    updated_at: datetime
    last_login: Optional[datetime] = None

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    username: str
    password: str

class PDPAConsentUpdate(BaseModel):
    pdpa_consent: bool
    marketing_consent: bool = False
    data_processing_consent: bool = False

# New Pydantic Schemas for Enhanced Models

class UserHealthMetricCreate(BaseModel):
    date: datetime
    weight: Optional[float] = None
    body_fat_percentage: Optional[float] = None
    muscle_mass: Optional[float] = None
    water_percentage: Optional[float] = None
    bone_mass: Optional[float] = None
    bmr: Optional[float] = None
    visceral_fat: Optional[float] = None
    blood_pressure_systolic: Optional[int] = None
    blood_pressure_diastolic: Optional[int] = None
    heart_rate: Optional[int] = None
    sleep_hours: Optional[float] = None
    stress_level: Optional[int] = None
    energy_level: Optional[int] = None
    notes: Optional[str] = None

class UserHealthMetricResponse(BaseModel):
    id: int
    user_id: int
    date: datetime
    weight: Optional[float] = None
    body_fat_percentage: Optional[float] = None
    muscle_mass: Optional[float] = None
    water_percentage: Optional[float] = None
    bone_mass: Optional[float] = None
    bmr: Optional[float] = None
    visceral_fat: Optional[float] = None
    blood_pressure_systolic: Optional[int] = None
    blood_pressure_diastolic: Optional[int] = None
    heart_rate: Optional[int] = None
    sleep_hours: Optional[float] = None
    stress_level: Optional[int] = None
    energy_level: Optional[int] = None
    notes: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class NutritionGoalCreate(BaseModel):
    target_calories: float
    target_protein: float
    target_carbohydrates: float
    target_fat: float
    target_fiber: Optional[float] = None
    target_sodium: Optional[float] = None
    target_water: Optional[float] = None

class NutritionGoalResponse(BaseModel):
    id: int
    user_id: int
    target_calories: float
    target_protein: float
    target_carbohydrates: float
    target_fat: float
    target_fiber: Optional[float] = None
    target_sodium: Optional[float] = None
    target_water: Optional[float] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class DailyNutritionSummaryResponse(BaseModel):
    id: int
    user_id: int
    date: datetime
    total_calories: float
    total_protein: float
    total_carbohydrates: float
    total_fat: float
    total_fiber: Optional[float] = None
    total_sodium: Optional[float] = None
    water_intake: Optional[float] = None
    meal_count: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class MoodTrackingCreate(BaseModel):
    mood_score: int
    energy_level: Optional[int] = None
    stress_level: Optional[int] = None
    sleep_quality: Optional[int] = None
    mood_tags: Optional[str] = None
    trigger_factors: Optional[str] = None
    notes: Optional[str] = None
    context: Optional[str] = None

class MoodTrackingResponse(BaseModel):
    id: int
    user_id: int
    timestamp: datetime
    mood_score: int
    energy_level: Optional[int] = None
    stress_level: Optional[int] = None
    sleep_quality: Optional[int] = None
    mood_tags: Optional[str] = None
    trigger_factors: Optional[str] = None
    notes: Optional[str] = None
    context: Optional[str] = None

    class Config:
        from_attributes = True

class WaterIntakeCreate(BaseModel):
    amount: float
    source: Optional[str] = "water"
    temperature: Optional[str] = "room"

class WaterIntakeResponse(BaseModel):
    id: int
    user_id: int
    timestamp: datetime
    amount: float
    source: Optional[str] = None
    temperature: Optional[str] = None

    class Config:
        from_attributes = True

class ExerciseActivityCreate(BaseModel):
    activity_name: str
    activity_type: str
    duration_minutes: int
    calories_burned: Optional[float] = None
    intensity: Optional[str] = None
    notes: Optional[str] = None
    date: datetime

class ExerciseActivityResponse(BaseModel):
    id: int
    user_id: int
    activity_name: str
    activity_type: str
    duration_minutes: int
    calories_burned: Optional[float] = None
    intensity: Optional[str] = None
    notes: Optional[str] = None
    date: datetime
    created_at: datetime

    class Config:
        from_attributes = True

class UserPreferenceUpdate(BaseModel):
    theme: Optional[str] = None
    notifications_enabled: Optional[bool] = None
    meal_reminders: Optional[bool] = None
    water_reminders: Optional[bool] = None
    weekly_reports: Optional[bool] = None
    data_sharing: Optional[bool] = None
    measurement_units: Optional[str] = None
    first_day_of_week: Optional[str] = None

class UserPreferenceResponse(BaseModel):
    id: int
    user_id: int
    theme: str
    notifications_enabled: bool
    meal_reminders: bool
    water_reminders: bool
    weekly_reports: bool
    data_sharing: bool
    measurement_units: str
    first_day_of_week: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class UserBadgeResponse(BaseModel):
    id: int
    user_id: int
    badge_id: int
    earned_at: datetime
    progress: float
    is_active: bool
    badge: BadgeResponse

    class Config:
        from_attributes = True

class DashboardSummary(BaseModel):
    daily_calories: float
    daily_protein: float
    daily_carbs: float
    daily_fat: float
    water_intake: float
    mood_score: Optional[int] = None
    energy_level: Optional[int] = None
    recent_meals: List[dict]  # Will be populated with meal data
    active_badges: List[UserBadgeResponse]
    health_metrics: Optional[UserHealthMetricResponse] = None

    class Config:
        from_attributes = True