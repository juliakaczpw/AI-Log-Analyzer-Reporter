import sqlite3
from datetime import datetime

class ReportDatabase:
    #konstruktor laczacy sie z baza, jak plik nie istnieje swlite tworzy i tworzy tabele
    def __init__(self, db_path: str = "output/reports.db"):
        self.conn = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                total_entries INTEGER,
                error_count INTEGER,
                error_rate REAL,
                ai_summary TEXT
            )
        """)
        self.conn.commit()

#zapisuje jeden raport do bazy
    def save_report(self, total_entries: int, error_count: int,
                    error_rate: float, ai_summary: str) -> int:
        cursor = self.conn.execute(
            "INSERT INTO reports (created_at, total_entries, error_count, error_rate, ai_summary) VALUES (?, ?, ?, ?, ?)",
            (datetime.now().isoformat(), total_entries, error_count, error_rate, ai_summary)
        )
        self.conn.commit()
        return cursor.lastrowid

    def close(self):
        self.conn.close()

