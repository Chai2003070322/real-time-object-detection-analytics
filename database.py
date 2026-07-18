import sqlite3
from datetime import datetime

DB_NAME = "object_detection.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            object_name TEXT NOT NULL,
            object_count INTEGER NOT NULL,
            detected_at DATETIME NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_detection(object_name, object_count):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO detections (
            object_name,
            object_count,
            detected_at
        )
        VALUES (?, ?, ?)
    """, (
        object_name,
        object_count,
        datetime.now()
    ))

    conn.commit()
    conn.close()