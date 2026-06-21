"""SQLite connection and schema for the Marker bookmark store."""
from __future__ import annotations

import sqlite3


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS bookmark (id INTEGER PRIMARY KEY, url TEXT NOT NULL, title TEXT);
        CREATE TABLE IF NOT EXISTS tag (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
        CREATE TABLE IF NOT EXISTS bookmark_tag (
            bookmark_id INTEGER NOT NULL REFERENCES bookmark(id),
            tag_id      INTEGER NOT NULL REFERENCES tag(id),
            UNIQUE (bookmark_id, tag_id)        -- one link per (bookmark, tag); see closed gap C3
        );
        """
    )
