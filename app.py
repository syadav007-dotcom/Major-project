"""
app.py
------
Main entry point for the Krishi Sahayak Flask application.
Updated with Scanner module for crop and soil checking.
"""

import os
import json
from flask import Flask, session
from config import Config
from database import init_db, seed_data

# ---- STEP 1: Create Flask Application ----
app = Flask(__name__)
app.config.from_object(Config)

# ---- STEP 2: Ensure Upload Folder Exists ----
os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

# ---- STEP 3: Register ALL Blueprints ----
from routes.auth import auth_bp
from routes.main import main_bp
from routes.crops import crops_bp
from routes.community import community_bp
from routes.ai_assistant import ai_bp
from routes.admin import admin_bp
from routes.scanner import scanner_bp

app.register_blueprint(auth_bp)
app.register_blueprint(main_bp)
app.register_blueprint(crops_bp)
app.register_blueprint(community_bp)
app.register_blueprint(ai_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(scanner_bp)

# ---- STEP 4: Load Translation Files ----
TRANSLATIONS = {}


def load_translations():
    global TRANSLATIONS
    trans_dir = os.path.join(os.path.dirname(__file__), 'translations')
    for lang in ['en', 'hi']:
        filepath = os.path.join(trans_dir, f'{lang}.json')
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                TRANSLATIONS[lang] = json.load(f)
        else:
            TRANSLATIONS[lang] = {}


load_translations()


# ---- STEP 5: Template Context Processor ----
@app.context_processor
def inject_translations():
    lang = session.get('lang', 'en')

    def t(key):
        return TRANSLATIONS.get(lang, {}).get(
            key,
            TRANSLATIONS.get('en', {}).get(key, key)
        )

    return {'t': t, 'current_lang': lang}


# ---- STEP 6: Initialize Database ----
with app.app_context():
    init_db()
    seed_data()

# ---- STEP 7: Run Application ----
if __name__ == '__main__':
    print("\n" + "=" * 50)
    print("🌾 KRISHI SAHAYAK is starting...")
    print("=" * 50)
    print("🔗 Open: http://127.0.0.1:5000")
    print("👤 Admin: admin@krishi.com / admin123")
    print("📷 Crop Checker: http://127.0.0.1:5000/scan/crop")
    print("🌍 Soil Checker: http://127.0.0.1:5000/scan/soil")
    print("=" * 50 + "\n")

    app.run(
        host="0.0.0.0",
        debug=False,
        port=5000,
        use_reloader=False
    )