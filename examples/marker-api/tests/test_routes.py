"""Integration tests for src/api/routes.py — the cross-file edge.

These exercise the package-relative ``from .. import bookmarks, tags`` path:
post_bookmark -> bookmarks.create, get_bookmarks -> bookmarks.list_all,
post_tag -> tags.attach. They are the oracle for a rename of any of those
symbols: a missed reference = a broken call here = RED.
"""
from __future__ import annotations

from src import search
from src.api import routes


def test_post_bookmark_creates_and_is_listed(conn):
    resp = routes.post_bookmark(conn, {"url": "https://r.test", "title": "R"})
    assert isinstance(resp["id"], int)
    listing = routes.get_bookmarks(conn)
    match = [b for b in listing if b["id"] == resp["id"]]
    assert match and match[0]["url"] == "https://r.test"


def test_post_bookmark_without_title(conn):
    routes.post_bookmark(conn, {"url": "https://nt.test"})
    [b] = routes.get_bookmarks(conn)
    assert b["title"] is None


def test_post_tag_makes_bookmark_searchable(conn):
    bid = routes.post_bookmark(conn, {"url": "https://x.test"})["id"]
    assert routes.post_tag(conn, bid, {"name": "python"}) == {"ok": True}
    assert [r["id"] for r in search.by_tag(conn, "python")] == [bid]


def test_get_bookmarks_returns_plain_dicts(conn):
    routes.post_bookmark(conn, {"url": "https://d.test"})
    listing = routes.get_bookmarks(conn)
    assert listing and all(isinstance(b, dict) for b in listing)
