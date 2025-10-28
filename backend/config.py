import os
from typing import Optional

# JWT Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-this-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./kawkaw_track.db")

# PDPA Configuration (Malaysia)
PDPA_PRIVACY_POLICY_URL = "https://your-domain.com/privacy-policy"
PDPA_TERMS_OF_SERVICE_URL = "https://your-domain.com/terms-of-service"

# Application Settings
APP_NAME = "KawKaw Track"
APP_VERSION = "1.0.0"
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# File Upload Settings
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
UPLOAD_DIR = "uploads"
AVATAR_UPLOAD_DIR = os.path.join(UPLOAD_DIR, "avatars")

# Health Data Validation
VALID_GENDERS = ["male", "female", "other", "prefer_not_to_say"]
VALID_ACTIVITY_LEVELS = [
    "sedentary",
    "lightly_active", 
    "moderately_active",
    "very_active",
    "extremely_active"
]
VALID_HEALTH_GOALS = [
    "weight_loss",
    "weight_gain", 
    "muscle_gain",
    "maintain_weight",
    "improve_fitness"
]
VALID_DIETARY_PREFERENCES = [
    "none",
    "vegetarian",
    "vegan", 
    "keto",
    "paleo",
    "mediterranean",
    "halal",
    "kosher"
]

# PDPA Compliance Messages
PDPA_CONSENT_TEXT = """
By creating an account, you consent to the collection, use, and processing of your personal data 
in accordance with Malaysia's Personal Data Protection Act 2010 (PDPA). We collect your health 
and lifestyle information to provide personalized nutrition recommendations and track your wellness journey.

Your data will be:
- Used to provide personalized health and nutrition recommendations
- Stored securely with industry-standard encryption
- Never shared with third parties without your explicit consent
- Retained only as long as necessary for service provision

You have the right to:
- Access your personal data
- Correct inaccurate data
- Request data deletion
- Withdraw consent at any time
- Lodge complaints with the Personal Data Protection Department
"""

MARKETING_CONSENT_TEXT = """
I consent to receive marketing communications, promotional offers, and wellness tips via email, 
SMS, or push notifications. You can withdraw this consent at any time.
"""

DATA_PROCESSING_CONSENT_TEXT = """
I consent to the processing of my health data for research and analytics purposes to improve 
the app's recommendations and features. All data will be anonymized and aggregated.
"""