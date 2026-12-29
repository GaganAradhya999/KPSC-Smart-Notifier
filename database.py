import os
import sqlite3

# ==========================================================
# DATABASE PATH
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FOLDER = os.path.join(BASE_DIR, "data")

DATABASE = os.path.join(DATA_FOLDER, "notifications.db")


# ==========================================================
# CREATE DATABASE
# ==========================================================

def create_database():

    # Create data folder if it doesn't exist
    os.makedirs(DATA_FOLDER, exist_ok=True)

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notifications(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        link TEXT NOT NULL UNIQUE,
        date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


# ==========================================================
# CHECK IF NOTIFICATION EXISTS
# ==========================================================

def notification_exists(link):

    create_database()

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM notifications WHERE link=?",
        (link,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


# ==========================================================
# SAVE NOTIFICATION
# ==========================================================

def save_notification(title, link):

    create_database()

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT OR IGNORE INTO notifications(title, link)
        VALUES(?, ?)
        """,
        (title, link)
    )

    conn.commit()
    conn.close()


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    create_database()

    print("✅ Database Ready")
    print(DATABASE)