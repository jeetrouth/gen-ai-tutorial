import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration settings for the Flask application."""
    SECRET_KEY = os.getenv('SECRET_KEY', 'your_default_secret_key')
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    DEBUG = os.getenv('DEBUG', 'False') == 'True'