import hashlib
import sqlite3

def init_db():
    conn = sqlite3.connect("passwords.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS password_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            password_hash TEXT
        )
    """)
    conn.commit()
    conn.close()

def hash_password(password: str) -> str:
    """Returns SHA-256 hash of the input."""
    return hashlib.sha256(password.encode()).hexdigest()

def is_password_reused(user_id: str, password: str) -> bool:
    target_hash = hash_password(password)
    conn = sqlite3.connect("passwords.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT 1 FROM password_history WHERE user_id = ? AND password_hash = ?",
        (user_id, target_hash)
    )
    result = cursor.fetchone()
    conn.close()
    return result is not None