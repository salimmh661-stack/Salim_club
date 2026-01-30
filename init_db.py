
import sqlite3
db = sqlite3.connect("database.db")
db.execute("""
CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    major TEXT,
    certificate TEXT
)
""")
db.commit()
db.close()
print("Database ready")
