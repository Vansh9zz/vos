import sqlite3

conn = sqlite3.connect('data/vos.db')
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    memory_date TEXT NOT NULL,
    created_at TEXT NOT NULL
)
""")

conn.commit()
conn.close()
