import sqlite3

conn = sqlite3.connect("memora.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memories(
id INTEGER PRIMARY KEY AUTOINCREMENT,
memory TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS moods(
id INTEGER PRIMARY KEY AUTOINCREMENT,
mood TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS reminders(
id INTEGER PRIMARY KEY AUTOINCREMENT,
text TEXT
)
""")

conn.commit()