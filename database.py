"""
database.py
-----------
Handles all database operations:
- Creating connection to SQLite
- Creating all tables on first run
- Seeding initial data (admin user + sample crops)

SQLite is a file-based database - no installation needed!
The database file 'krishi_sahayak.db' is created automatically.
"""

import sqlite3
from config import Config
from werkzeug.security import generate_password_hash


def get_db():
    """
    Create and return a database connection.
    sqlite3.Row allows us to access columns by name (like a dictionary)
    instead of just by index number.

    Usage:
        db = get_db()
        user = db.execute("SELECT * FROM users WHERE id=?", (1,)).fetchone()
        print(user['fullname'])  # Access by column name
    """
    db = sqlite3.connect(Config.DATABASE)
    db.row_factory = sqlite3.Row  # This makes rows act like dictionaries
    db.execute("PRAGMA foreign_keys = ON")  # Enable foreign key support
    return db


def init_db():
    """
    Initialize the database by creating all required tables.
    This function runs once when the app starts for the first time.
    IF NOT EXISTS ensures tables aren't recreated if they already exist.
    """
    db = get_db()

    # ---- CREATE USERS TABLE ----
    db.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # ---- CREATE CROPS TABLE ----
    db.execute('''
        CREATE TABLE IF NOT EXISTS crops (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            name_hi TEXT,
            soil_type TEXT NOT NULL,
            season TEXT NOT NULL,
            water_requirement TEXT NOT NULL,
            fertilizer TEXT NOT NULL,
            pesticide TEXT NOT NULL,
            diseases TEXT NOT NULL,
            remedies TEXT NOT NULL,
            image TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # ---- CREATE POSTS TABLE ----
    db.execute('''
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            image TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    # ---- CREATE COMMENTS TABLE ----
    db.execute('''
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    # ---- CREATE LIKES TABLE ----
    db.execute('''
        CREATE TABLE IF NOT EXISTS likes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(post_id, user_id),
            FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    db.commit()
    db.close()
    print("✅ All tables created successfully!")


def seed_data():
    """
    Insert initial/sample data into the database.
    This includes:
    1. An admin account (so you can login to admin panel immediately)
    2. Sample crop data (so the app has content on first load)

    The function checks if data already exists to avoid duplicates.
    """
    db = get_db()

    # ---- SEED ADMIN USER ----
    # Check if admin already exists
    admin = db.execute("SELECT * FROM users WHERE email=?",
                       ('admin@krishi.com',)).fetchone()

    if not admin:
        # generate_password_hash creates a secure hash of the password
        # Never store plain text passwords!
        hashed_password = generate_password_hash('admin123')
        db.execute(
            "INSERT INTO users (fullname, email, password, role) VALUES (?,?,?,?)",
            ('Admin', 'admin@krishi.com', hashed_password, 'admin')
        )
        print("✅ Admin user created: admin@krishi.com / admin123")

    # ---- SEED SAMPLE CROPS ----
    crop_count = db.execute("SELECT COUNT(*) FROM crops").fetchone()[0]

    if crop_count == 0:
        # Sample crops with complete agricultural information
        sample_crops = [
            (
                'Rice', 'चावल', 'Clay or Loamy soil',
                'Kharif (June-November)',
                'High - requires standing water in fields',
                'Urea, DAP (Di-ammonium Phosphate), Potash',
                'Chlorpyrifos, Carbofuran for stem borer',
                'Blast, Brown spot, Bacterial leaf blight, Sheath rot',
                'Use resistant varieties, apply Tricyclazole fungicide, '
                'maintain proper water management, remove infected plants'
            ),
            (
                'Wheat', 'गेहूं', 'Loamy or Clay-loam soil',
                'Rabi (November-April)',
                'Moderate - 4 to 5 irrigations needed',
                'Urea, SSP (Single Super Phosphate), MOP',
                'Chlorpyrifos for termite, Imidacloprid for aphids',
                'Rust (yellow, brown, black), Powdery mildew, Loose smut, Karnal bunt',
                'Use certified seeds, apply Propiconazole fungicide, '
                'timely sowing, crop rotation with mustard'
            ),
            (
                'Tomato', 'टमाटर', 'Well-drained sandy loam soil',
                'All seasons (primarily Rabi)',
                'Regular watering, drip irrigation recommended',
                'FYM (Farm Yard Manure), NPK 10:26:26, Calcium Nitrate',
                'Imidacloprid for whitefly, Spinosad for fruit borer',
                'Early blight, Late blight, Leaf curl virus, Fusarium wilt',
                'Use disease-free seedlings, apply Mancozeb, '
                'install yellow sticky traps, practice mulching'
            ),
            (
                'Cotton', 'कपास', 'Black cotton soil (Regur)',
                'Kharif (April-October)',
                'Moderate - critical at flowering and boll formation',
                'Urea, DAP, Sulphur, Zinc Sulphate',
                'Acephate for bollworm, Neem oil for sucking pests',
                'Bollworm, Whitefly, Pink bollworm, Bacterial blight',
                'Use Bt cotton varieties, install pheromone traps, '
                'apply recommended pesticides at correct stage'
            ),
            (
                'Sugarcane', 'गन्ना', 'Deep rich loamy soil',
                'Planted Feb-March, Harvested Nov-Feb',
                'High - needs frequent irrigation especially in summer',
                'Urea in split doses, DAP at planting, Potash',
                'Chlorpyrifos for early shoot borer, Fipronil for termite',
                'Red rot, Smut, Wilt, Grassy shoot disease',
                'Use disease-free setts, hot water treatment of setts, '
                'remove affected clumps, use resistant varieties'
            ),
        ]

        for crop in sample_crops:
            db.execute('''
                INSERT INTO crops
                (name, name_hi, soil_type, season, water_requirement,
                 fertilizer, pesticide, diseases, remedies)
                VALUES (?,?,?,?,?,?,?,?,?)
            ''', crop)

        print("✅ 5 sample crops added to database!")

    db.commit()
    db.close()