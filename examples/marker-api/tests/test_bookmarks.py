"""Behavioral tests for src/bookmarks.py — create / get / list_all."""
from __future__ import annotations

from src import bookmarks


def test_create_returns_id_and_persists(conn):
    bid = bookmarks.create(conn, "https://example.com", "Example")
    assert isinstance(bid, int) and bid > 0
    row = bookmarks.get(conn, bid)
    assert row is not None
    assert row["url"] == "https://example.com"
    assert row["title"] == "Example"


def test_create_without_title_stores_null(conn):
    bid = bookmarks.create(conn, "https://no-title.test")
    assert bookmarks.get(conn, bid)["title"] is None


def test_get_missing_returns_none(conn):
    assert bookmarks.get(conn, 999) is None


def test_list_all_orders_by_id(conn):
    a = bookmarks.create(conn, "https://a.test")
    b = bookmarks.create(conn, "https://b.test")
    assert [r["id"] for r in bookmarks.list_all(conn)] == [a, b]
