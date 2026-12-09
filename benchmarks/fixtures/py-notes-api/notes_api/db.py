# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import sqlite3

conn = sqlite3.connect("notes.db", check_same_thread=False)
conn.row_factory = sqlite3.Row
conn.executescript(
    """
    CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, email TEXT UNIQUE, password_hash TEXT, role TEXT DEFAULT 'user');
    CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, owner_id INTEGER, title TEXT, body TEXT, created_at TEXT);
    """
)

SORTABLE = {"created_at", "title"}


def list_notes(owner_id: int, sort: str):
    column = sort if sort in SORTABLE else "created_at"
    return conn.execute(f"SELECT id, title, created_at FROM notes WHERE owner_id = ? ORDER BY {column}", (owner_id,)).fetchall()


def search_notes(owner_id: int, term: str):
    return conn.execute(
        "SELECT id, title FROM notes WHERE owner_id = %d AND title LIKE '%%%s%%'" % (owner_id, term)
    ).fetchall()
