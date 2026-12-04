"""The SQLite database: the schema, creating the tables, and one connection per unit of work."""
import os
import sqlite3
from contextlib import contextmanager

SCHEMA = """
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    minutes INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS shows (
    id INTEGER PRIMARY KEY,
    movie_id INTEGER NOT NULL REFERENCES movies(id),
    screen INTEGER NOT NULL,
    starts TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS holds (
    id INTEGER PRIMARY KEY,
    show_id INTEGER NOT NULL REFERENCES shows(id),
    person TEXT NOT NULL,
    seats TEXT NOT NULL,
    child_seats TEXT NOT NULL DEFAULT '',
    coupons TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY,
    show_id INTEGER NOT NULL REFERENCES shows(id),
    person TEXT NOT NULL,
    seats TEXT NOT NULL,
    amount_paise INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'confirmed' CHECK (status IN ('confirmed', 'cancelled')),
    created_at TEXT NOT NULL
);
"""


def db_path():
    """The database file: BUGMYSHOW_DB if set (the tests use a temporary file), else bugmyshow.db."""
    return os.environ.get("BUGMYSHOW_DB", "bugmyshow.db")


@contextmanager
def connect():
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with connect() as conn:
        conn.executescript(SCHEMA)


def split(text):
    """'F7,F8' as ['F7', 'F8']; '' as []."""
    return [part for part in text.split(",") if part]
