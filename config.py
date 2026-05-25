"""
config.py
---------
Central configuration for Krishi Sahayak application.
All settings like secret key, database path, upload folder are defined here.
"""

import os

# Get the absolute path of the current directory
# This ensures file paths work correctly regardless of where we run the app
BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """
    Configuration class for Flask application.
    SECRET_KEY: Used for session encryption and CSRF protection
    DATABASE: Path to SQLite database file
    UPLOAD_FOLDER: Where uploaded images will be stored
    MAX_CONTENT_LENGTH: Maximum file upload size (16 MB)
    ALLOWED_EXTENSIONS: Only these image formats are accepted
    """
    SECRET_KEY = 'krishi-sahayak-secret-key-2024'
    DATABASE = os.path.join(BASE_DIR, 'krishi_sahayak.db')
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}