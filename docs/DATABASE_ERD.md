# KKT Web Application - Database Entity Relationship Diagram (ERD)

## Overview
This document outlines the comprehensive database structure for the KawKawTrack (KKT) web application, designed to support nutrition tracking, mood analysis, health monitoring, and user profile management.

## Core Entities

### 1. Users Table
**Primary entity for user management and authentication**
- `id` (PK) - Integer, Auto-increment
- `username` - String, Unique, Indexed
- `email` - String, Unique, Indexed
- `hashed_password` - String
- `first_name` - String
- `last_name` - String
- `date_of_birth` - DateTime
- `gender` - String (male, female, other, prefer_not_to_say)
- `phone_number` - String
- `height` - Float (cm)
- `weight` - Float (kg)
- `activity_level` - String (sedentary, lightly_active, moderately_active, very_active, extremely_active)
- `health_goals` - String (weight_loss, weight_gain, muscle_gain, maintain_weight, improve_fitness)
- `dietary_preferences` - String (vegetarian, vegan, keto, paleo, mediterranean, none)
- `allergies` - Text (JSON string)
- `medical_conditions` - Text (JSON string)
- `avatar_url` - String
- `preferred_language` - String (default: "en")
- `timezone` - String
- `pdpa_consent` - Boolean (default: False)
- `pdpa_consent_date` - DateTime
- `marketing_consent` - Boolean (default: False)
- `data_processing_consent` - Boolean (default: False)
- `is_active` - Boolean (default: True)
- `is_verified` - Boolean (default: False)
- `created_at` - DateTime
- `updated_at` - DateTime
- `last_login` - DateTime

### 2. User Health Metrics Table
**Extended health tracking for dashboard analytics**
- `id` (PK) - Integer, Auto-increment
- `user_id` (FK) - Integer → users.id
- `date` - Date
- `weight` - Float (kg)
- `body_fat_percentage` - Float
- `muscle_mass` - Float (kg)
- `water_percentage` - Float
- `bone_mass` - Float (kg)
- `bmr` - Float (basal metabolic rate)
- `visceral_fat` - Float
- `blood_pressure_systolic` - Integer
- `blood_pressure_diastolic` - Integer
- `heart_rate` - Integer
- `sleep_hours` - Float
- `stress_level` - Integer (1-10)
- `energy_level` - Integer (1-10)
- `notes` - Text
- `created_at` - DateTime

### 3. Nutrition Goals Table
**Daily nutrition targets for users**
- `id` (PK) - Integer, Auto-increment
- `user_id` (FK) - Integer → users.id
- `target_calories` - Float
- `target_protein` - Float (g)
- `target_carbohydrates` - Float (g)
- `target_fat` - Float (g)
- `target_fiber` - Float (g)
- `target_sodium` - Float (mg)
- `target_water` - Float (L)
- `is_active` - Boolean (default: True)
- `created_at` - DateTime
- `updated_at` - DateTime

### 4. Daily Nutrition Summary Table
**Aggregated daily nutrition data for dashboard**
- `id` (PK) - Integer, Auto-increment
- `user_id` (FK) - Integer → users.id
- `date` - Date
- `total_calories` - Float
- `total_protein` - Float (g)
- `total_carbohydrates` - Float (g)
- `total_fat` - Float (g)
- `total_fiber` - Float (g)
- `total_sodium` - Float (mg)
- `water_intake` - Float (L)
- `meal_count` - Integer
- `created_at` - DateTime
- `updated_at` - DateTime

### 5. Meal Images Table (Existing)
**Storage for meal photos**
- `id` (PK) - Integer, Auto-increment
- `filename` - String, Unique, Indexed
- `original_filename` - String
- `file_path` - String
- `file_size` - Integer
- `content_type` - String
- `uploaded_at` - DateTime

### 6. Meals Table (Enhanced)
**Individual meal records with enhanced tracking**
- `id` (PK) - Integer, Auto-increment
- `image_id` (FK) - Integer → meal_images.id
- `user_id` (FK) - Integer → users.id
- `scan_timestamp` - DateTime
- `confidence_score` - Float
- `total_calories` - Float
- `total_weight` - Float
- `meal_type` - String (breakfast, lunch, dinner, snack)
- `mood_before` - Integer (1-10)
- `mood_after` - Integer (1-10)
- `hunger_before` - Integer (1-10)
- `hunger_after` - Integer (1-10)
- `satisfaction_rating` - Integer (1-10)
- `notes` - Text
- `location` - String
- `social_context` - String (alone, family, friends, work)
- `created_at` - DateTime
- `updated_at` - DateTime

### 7. Food Items Table (Existing)
**Individual food items within meals**
- `id` (PK) - Integer, Auto-increment
- `meal_id` (FK) - Integer → meals.id
- `food_name` - String, Indexed
- `food_id` - String (External API food ID)
- `confidence` - Float
- `serving_size` - Float
- `serving_unit` - String
- `estimated_weight` - Float

### 8. Nutrition Data Table (Existing)
**Nutritional information for food items**
- `id` (PK) - Integer, Auto-increment
- `food_item_id` (FK) - Integer → food_items.id
- `calories` - Float
- `protein` - Float (g)
- `carbohydrates` - Float (g)
- `fat` - Float (g)
- `fiber` - Float (g)
- `sugar` - Float (g)
- `sodium` - Float (mg)
- `vitamin_a` - Float
- `vitamin_c` - Float
- `calcium` - Float
- `iron` - Float
- `serving_size` - Float
- `serving_unit` - String

### 9. Mood Tracking Table
**Mood and emotional state tracking**
- `id` (PK) - Integer, Auto-increment
- `user_id` (FK) - Integer → users.id
- `timestamp` - DateTime
- `mood_score` - Integer (1-10)
- `energy_level` - Integer (1-10)
- `stress_level` - Integer (1-10)
- `sleep_quality` - Integer (1-10)
- `mood_tags` - Text (JSON array: happy, sad, anxious, excited, etc.)
- `trigger_factors` - Text (JSON array: work, food, exercise, social, etc.)
- `notes` - Text
- `context` - String (morning, afternoon, evening, night)

### 10. Water Intake Table
**Daily water consumption tracking**
- `id` (PK) - Integer, Auto-increment
- `user_id` (FK) - Integer → users.id
- `timestamp` - DateTime
- `amount` - Float (mL)
- `source` - String (water, tea, coffee, juice, etc.)
- `temperature` - String (cold, room, warm, hot)

### 11. Exercise Activities Table
**Physical activity tracking**
- `id` (PK) - Integer, Auto-increment
- `user_id` (FK) - Integer → users.id
- `activity_name` - String
- `activity_type` - String (cardio, strength, flexibility, sports)
- `duration_minutes` - Integer
- `calories_burned` - Float
- `intensity` - String (low, moderate, high)
- `notes` - Text
- `date` - Date
- `created_at` - DateTime

### 12. Badges Table (Enhanced)
**Achievement and gamification system**
- `id` (PK) - Integer, Auto-increment
- `name` - String, Indexed
- `description` - String
- `category` - String (nutrition, exercise, consistency, milestone)
- `rarity` - String (common, rare, epic, legendary)
- `icon` - String
- `criteria` - Text (JSON object defining unlock criteria)
- `points_value` - Integer
- `is_active` - Boolean (default: True)
- `created_at` - DateTime

### 13. User Badges Table
**User achievement tracking**
- `id` (PK) - Integer, Auto-increment
- `user_id` (FK) - Integer → users.id
- `badge_id` (FK) - Integer → badges.id
- `progress` - Integer
- `total_required` - Integer
- `unlocked` - Boolean (default: False)
- `unlocked_at` - DateTime
- `created_at` - DateTime

### 14. User Preferences Table
**User-specific application preferences**
- `id` (PK) - Integer, Auto-increment
- `user_id` (FK) - Integer → users.id
- `theme` - String (light, dark, auto)
- `notifications_enabled` - Boolean (default: True)
- `meal_reminders` - Boolean (default: True)
- `water_reminders` - Boolean (default: True)
- `weekly_reports` - Boolean (default: True)
- `data_sharing` - Boolean (default: False)
- `measurement_units` - String (metric, imperial)
- `first_day_of_week` - String (monday, sunday)
- `created_at` - DateTime
- `updated_at` - DateTime

## Relationships

### One-to-Many Relationships
- Users → User Health Metrics (1:N)
- Users → Nutrition Goals (1:N)
- Users → Daily Nutrition Summary (1:N)
- Users → Meals (1:N)
- Users → Mood Tracking (1:N)
- Users → Water Intake (1:N)
- Users → Exercise Activities (1:N)
- Users → User Badges (1:N)
- Users → User Preferences (1:1)
- Meals → Food Items (1:N)
- Food Items → Nutrition Data (1:1)
- Meal Images → Meals (1:N)
- Badges → User Badges (1:N)

### Indexes for Performance
- `users.username` (unique)
- `users.email` (unique)
- `meals.user_id, meals.scan_timestamp`
- `daily_nutrition_summary.user_id, daily_nutrition_summary.date`
- `mood_tracking.user_id, mood_tracking.timestamp`
- `water_intake.user_id, water_intake.timestamp`
- `user_health_metrics.user_id, user_health_metrics.date`

## Data Flow for Dashboard

### Analytics Dashboard Card
- **Daily View**: Aggregates from `daily_nutrition_summary`, `mood_tracking`
- **Weekly View**: Calculates weekly averages from daily data
- **Monthly View**: Calculates monthly trends from weekly data

### Nutrition Overview Card
- Sources data from `nutrition_goals` and `daily_nutrition_summary`
- Real-time progress tracking against targets

### User Profile Integration
- Primary data from `users` table
- Health metrics from `user_health_metrics`
- Preferences from `user_preferences`

### Mood & Wellness Tracking
- Mood data from `mood_tracking`
- Correlation analysis with nutrition data
- Sleep and stress level trends

This ERD supports comprehensive health and nutrition tracking while maintaining data integrity and performance through proper indexing and relationships.