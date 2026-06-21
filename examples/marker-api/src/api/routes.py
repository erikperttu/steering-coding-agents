"""HTTP routes mapping requests to the bookmark and tag operations."""
from __future__ import annotations

import sqlite3

from .. import bookmarks, tags


def post_bookmark(conn: sqlite3.Connection, body: dict) -> dict:
    bookmark_id = bookmarks.create(conn, body["url"], body.get("title"))
    return {"id": bookmark_id}


def post_tag(conn: sqlite3.Connection, bookmark_id: int, body: dict) -> dict:
    tags.attach(conn, bookmark_id, body["name"])
    return {"ok": True}


def get_bookmarks(conn: sqlite3.Connection) -> list[dict]:
    return [dict(row) for row in bookmarks.list_all(conn)]
