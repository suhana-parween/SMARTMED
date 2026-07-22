import sqlite3
import os

DB_PATH = "users.db"

def init_db():
    """Initializes the SQLite database and creates the users table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def create_user(username: str, password: str) -> bool:
    """
    Registers a new user in the SQLite database.
    Returns:
        bool: True if registration is successful, False if the username already exists.
    """
    init_db()
    username = username.strip().lower()
    if not username or not password:
        return False

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False  # Username already exists
    finally:
        conn.close()
    return success

def verify_user(username: str, password: str) -> bool:
    """
    Verifies user credentials.
    Returns:
        bool: True if credentials are correct, False otherwise.
    """
    init_db()
    username = username.strip().lower()
    if not username or not password:
        return False

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return False

    return row[0] == password
