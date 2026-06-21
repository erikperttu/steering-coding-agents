"""Create, fetch, and list bookmarks."""
from __future__ import annotations

import sqlite3


def create(conn: sqlite3.Connection, url: str, title: str | None = None) -> int:
    cur = conn.execute("INSERT INTO bookmark (url, title) VALUES (?, ?)", (url, title))
    conn.commit()
    return int(cur.lastrowid)


def get(conn: sqlite3.Connection, bookmark_id: int) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM bookmark WHERE id = ?", (bookmark_id,)).fetchone()


def list_all(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    return conn.execute("SELECT * FROM bookmark ORDER BY id").fetchall()
