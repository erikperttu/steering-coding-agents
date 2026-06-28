"""Shared fixtures for the Marker bookmark-API tests.

Puts the example root on ``sys.path`` so the ``src`` package imports
(the route handlers use ``from .. import bookmarks, tags``), and yields a
fresh in-memory SQLite connection with the schema already applied.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

# tests/ lives directly under the marker-api example root; add that root
# so ``import src.api.routes`` and its package-relative imports resolve.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src import db  # noqa: E402  — path is configured immediately above


@pytest.fixture
def conn():
    c = db.connect(":memory:")
    db.init_schema(c)
    try:
        yield c
    finally:
        c.close()
