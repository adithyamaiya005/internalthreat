import sqlite3, os

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect("database/insider.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS activity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    login_time INTEGER,
    files INTEGER,
    device TEXT,
    risk TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    reason TEXT,
    severity TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()
print("Database created successfully")
