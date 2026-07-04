import sqlite3

conn = sqlite3.connect("data/notifications.db")
cursor = conn.cursor()

cursor.execute("""
DELETE FROM notifications
WHERE id = (
    SELECT MAX(id) FROM notifications
)
""")

conn.commit()

print("✅ One notification deleted successfully.")

conn.close()