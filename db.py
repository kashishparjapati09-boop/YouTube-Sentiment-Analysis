import sqlite3

def get_connection():
    return sqlite3.connect("users.db", check_same_thread=False)

# ---------------- USERS TABLE ----------------
def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()

# ---------------- HISTORY TABLE ----------------
def create_history_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_email TEXT,
        video_url TEXT,
        positive INTEGER,
        negative INTEGER,
        neutral INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

# ---------------- SAVE HISTORY ----------------
def save_history(user_email, video_url, pos, neg, neu):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO history (user_email, video_url, positive, negative, neutral)
    VALUES (?, ?, ?, ?, ?)
    """, (user_email, video_url, pos, neg, neu))

    conn.commit()
    conn.close()