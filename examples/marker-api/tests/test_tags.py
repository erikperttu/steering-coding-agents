"""Behavioral tests for src/tags.py — attach / detach, observed via search."""
from __future__ import annotations

from src import bookmarks, search, tags


def test_attach_makes_bookmark_findable_by_tag(conn):
    bid = bookmarks.create(conn, "https://t.test", "Tagged")
    tags.attach(conn, bid, "python")
    assert [r["id"] for r in search.by_tag(conn, "python")] == [bid]


def test_double_attach_is_idempotent(conn):
    # The C3 invariant: attaching the same tag twice must not double-count
    # the bookmark in tag filters (UNIQUE(bookmark_id, tag_id) + OR IGNORE).
    bid = bookmarks.create(conn, "https://t.test")
    tags.attach(conn, bid, "python")
    tags.attach(conn, bid, "python")
    assert len(search.by_tag(conn, "python")) == 1


def test_detach_removes_from_tag_filter(conn):
    bid = bookmarks.create(conn, "https://t.test")
    tags.attach(conn, bid, "python")
    tags.detach(conn, bid, "python")
    assert search.by_tag(conn, "python") == []
