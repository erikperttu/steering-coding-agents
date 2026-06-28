"""Behavioral tests for src/search.py — by_tag filtering and ordering."""
from __future__ import annotations

from src import bookmarks, search, tags


def test_by_tag_returns_only_matching_ordered(conn):
    b1 = bookmarks.create(conn, "https://1.test")
    b2 = bookmarks.create(conn, "https://2.test")
    b3 = bookmarks.create(conn, "https://3.test")
    for b in (b1, b3):
        tags.attach(conn, b, "fav")
    tags.attach(conn, b2, "other")
    assert [r["id"] for r in search.by_tag(conn, "fav")] == [b1, b3]


def test_by_tag_unknown_returns_empty(conn):
    bookmarks.create(conn, "https://1.test")
    assert search.by_tag(conn, "nope") == []
