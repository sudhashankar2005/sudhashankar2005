
import sqlite3

def init_db():
    conn = sqlite3.connect("students.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            age INTEGER,
            branch TEXT,
            email TEXT,
            phone TEXT
        )
    """)

    conn.commit()
    conn.close()

    print("Database created successfully!")
