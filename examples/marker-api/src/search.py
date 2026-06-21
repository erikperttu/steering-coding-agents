from __future__ import annotations

import sqlite3


def by_tag(conn: sqlite3.Connection, name: str) -> list[sqlite3.Row]:
    return conn.execute(
        """
        SELECT b.* FROM bookmark b
        JOIN bookmark_tag bt ON bt.bookmark_id = b.id
        JOIN tag t ON t.id = bt.tag_id
        WHERE t.name = ?
        ORDER BY b.id
        """,
        (name,),
    ).fetchall()
