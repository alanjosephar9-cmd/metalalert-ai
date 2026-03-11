import sqlite3
import os

# We store the SQLite database in the backend directory by default, 
# but allow overrides for persistent storage on platforms like Render (/data/metalalert.db)
DB_PATH = os.getenv("DATABASE_PATH", os.path.join(os.path.dirname(__file__), "metalalert.db"))

def get_db_connection():
    """Returns a new SQLite connection with dict-like row access."""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create tables based on schema.sql requirements
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS PriceData (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        gold_price REAL,
        silver_price REAL,
        dxy_index REAL,
        oil_price REAL,
        interest_rate REAL,
        inflation_cpi REAL,
        news_sentiment_score REAL
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        predicted_gold_price REAL,
        predicted_silver_price REAL,
        trend_prediction TEXT,
        confidence_score REAL
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        alert_type TEXT,
        message TEXT,
        is_read BOOLEAN DEFAULT FALSE
    )
    ''')
    
    conn.commit()
    conn.close()

# Initialize the database file when this module is imported
init_db()
