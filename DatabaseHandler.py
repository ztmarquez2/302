import sqlite3

DB_FILE = "users.db"

def init_db():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(''' 
            CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password BLOB NOT NULL,
            secret TEXT NOT NULL)
        ''')

def insert_user(username, password_hash, encrypted_secret):
    try:
        with sqlite3.connect(DB_FILE) as conn:
            conn.execute("INSERT INTO users (username, password, secret) VALUES (?, ?, ?)",
                            (username, password_hash, encrypted_secret)
            )

        return True
    
    except sqlite3.IntegrityError:
        return False
    
def get_user(username):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.execute("SELECT password, secret FROM users WHERE username =?" (username,))
        return cursor.fetchone()

