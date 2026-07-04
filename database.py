import sqlite3

DATABASE = "data/notifications.db"


def create_database():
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


def notification_exists(link):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM notifications WHERE link = ?",
        (link,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


def save_notification(title, link):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notifications(title, link) VALUES(?, ?)",
        (title, link)
    )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_database()
    print("✅ Database Ready")