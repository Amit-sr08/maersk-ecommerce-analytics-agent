"""
Configuration file for the E-commerce GenAI Agent System
"""
import os
from dotenv import load_dotenv

load_dotenv()

# API Keys - strip whitespace to avoid issues
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()

# Model Configuration
DEFAULT_MODEL = "gemini-2.0-flash"  # Stable and fast model
FALLBACK_MODEL = "gpt-3.5-turbo"

# Database Configuration
DATABASE_PATH = "data/ecommerce.db"
DATA_DIR = "data"

# System Configuration
MAX_CONVERSATION_HISTORY = 20
MAX_SQL_RETRIES = 3
ENABLE_EXTERNAL_KNOWLEDGE = True
ENABLE_TRANSLATIONS = True
ENABLE_LOCATION_LOOKUP = True

# UI Configuration
APP_TITLE = "🛒 Maersk E-Commerce Analytics Agent"
APP_SUBTITLE = "Ask questions about your Brazilian e-commerce data in plain English"

