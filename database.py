"""SQLite storage."""
import sqlite3
from contextlib import closing

DB_FILE = "maintenance.db"


def save(item, method, db_file=DB_FILE):
    with closing(sqlite3.connect(db_file)) as conn, conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL, category TEXT NOT NULL,
                priority TEXT NOT NULL, method TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"""
        )
        cursor = conn.execute(
            "INSERT INTO complaints (complaint, category, priority, method) VALUES (?, ?, ?, ?)",
            (item.complaint, item.category, item.priority, method),
        )
        return cursor.lastrowid
