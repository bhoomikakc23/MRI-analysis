import sqlite3
import config

def get_conn():
    conn = sqlite3.connect(config.DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_conn() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS evaluations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            technique TEXT NOT NULL, user_input TEXT NOT NULL, response TEXT NOT NULL,
            accuracy INTEGER NOT NULL, clarity INTEGER NOT NULL, completeness INTEGER NOT NULL,
            relevance INTEGER NOT NULL, effectiveness INTEGER NOT NULL, average REAL NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
