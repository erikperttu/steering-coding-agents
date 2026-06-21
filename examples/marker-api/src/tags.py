"""Attach and detach tags on bookmarks, enforcing one link per (bookmark, tag) pair."""
from __future__ import annotations

import sqlite3


def _tag_id(conn: sqlite3.Connection, name: str) -> int:
    conn.execute("INSERT OR IGNORE INTO tag (name) VALUES (?)", (name,))
    return int(conn.execute("SELECT id FROM tag WHERE name = ?", (name,)).fetchone()["id"])


def attach(conn: sqlite3.Connection, bookmark_id: int, name: str) -> None:
    # INSERT OR IGNORE leans on the UNIQUE (bookmark_id, tag_id) constraint so a double-attach is a no-op
    # rather than a duplicate link that would double-count the bookmark in tag filters (closed gap C3).
    conn.execute(
        "INSERT OR IGNORE INTO bookmark_tag (bookmark_id, tag_id) VALUES (?, ?)",
        (bookmark_id, _tag_id(conn, name)),
    )
    conn.commit()


def detach(conn: sqlite3.Connection, bookmark_id: int, name: str) -> None:
    conn.execute(
        "DELETE FROM bookmark_tag WHERE bookmark_id = ? AND tag_id = (SELECT id FROM tag WHERE name = ?)",
        (bookmark_id, name),
    )
    conn.commit()
