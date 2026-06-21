#!/usr/bin/env python3
"""Rotate old blocks out of the live handoff files so they stay small enough to load every session.

Why this is a script and not a job handed to the agent: moving an entry has to be verbatim. An LLM asked to
relocate a long, detailed entry will paraphrase it, trim the detail it judges redundant to save tokens, or
mangle it under context pressure, and the detail it drops is usually the reasoning worth keeping. A script
moves the bytes exactly as written. Fidelity is the primary reason; keeping the live files small is the second.

The rule (see PHILOSOPHY.md): a file's length should track what's LIVE, not what's TOTAL. History grows
forever and the closed-gaps ledger accumulates; both are kept loadable by peeling the oldest blocks into
numbered archives and leaving a pointer behind.

Agent-agnostic and dependency-free. Plain markdown in, plain markdown out. Run it as the last step of a
session close (the handoff-update skill calls it for you), or by hand:

    python3 scripts/archive_rotate.py                       # rotate using the production defaults below
    python3 scripts/archive_rotate.py --dry-run             # show what would move, change nothing
    python3 scripts/archive_rotate.py --docs path/to/docs \\
        --history-max-bytes 2500 --keep-recent 4            # override thresholds (used by the demo)
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

# --- production defaults (override on the command line) ------------------------------------------------
DEFAULT_DOCS = Path(__file__).resolve().parent.parent / "examples" / "marker-api" / "docs"
HISTORY_MAX_BYTES = 40_000   # keep the live history under this; trim oldest sessions when over
KEEP_RECENT = 12             # ...but always keep at least this many sessions live
CLOSED_MAX_BYTES = 40_000    # same idea for the closed-gaps ledger
KEEP_CLOSED_ROWS = 50

SESSION_HEADER = re.compile(r"^## Session (\d+)", re.MULTILINE)


def _next_archive_path(base: Path) -> Path:
    """archive/<STEM>_ARCHIVE_<n>.md, picking the next free n."""
    archive_dir = base.parent / "archive"
    archive_dir.mkdir(exist_ok=True)
    n = 1
    while (archive_dir / f"{base.stem}_ARCHIVE_{n}.md").exists():
        n += 1
    return archive_dir / f"{base.stem}_ARCHIVE_{n}.md"


def rotate_history(docs: Path, max_bytes: int, keep_recent: int, dry_run: bool) -> None:
    history_file = docs / "SESSION_HISTORY.md"
    if not history_file.exists() or history_file.stat().st_size <= max_bytes:
        return
    text = history_file.read_text()
    starts = [m.start() for m in SESSION_HEADER.finditer(text)]
    if len(starts) <= keep_recent:
        return  # nothing old enough to move

    header = text[: starts[0]]                       # title + preamble, kept verbatim
    blocks = [text[s:e] for s, e in zip(starts, starts[1:] + [len(text)])]

    # Peel oldest (end of list = oldest, since newest is first) until under budget or at keep_recent.
    kept = list(blocks)
    moved: list[str] = []
    while len(kept) > keep_recent and len((header + "".join(kept)).encode()) > max_bytes:
        moved.insert(0, kept.pop())  # move the last (oldest) block

    if not moved:
        return
    archive = _next_archive_path(history_file)
    moved_sessions = ", ".join(SESSION_HEADER.search(b).group(1) for b in moved if SESSION_HEADER.search(b))
    print(f"history: moving {len(moved)} session(s) [{moved_sessions}] -> archive/{archive.name}")
    if dry_run:
        return

    archive.write_text(f"# Archived sessions ({moved_sessions})\n\n" + "".join(moved))
    pointer = f"_Older sessions archived: see `archive/{archive.name}` (sessions {moved_sessions})._\n\n"
    history_file.write_text(header.rstrip() + "\n\n" + pointer + "".join(kept))


def rotate_closed_gaps(docs: Path, max_bytes: int, keep_rows: int, dry_run: bool) -> None:
    closed_file = docs / "ARCHITECTURE_GAPS_CLOSED.md"
    if not closed_file.exists() or closed_file.stat().st_size <= max_bytes:
        return
    lines = closed_file.read_text().splitlines(keepends=True)
    row_idxs = [i for i, ln in enumerate(lines) if ln.lstrip().startswith("| ") and not _is_table_decor(ln)]
    if len(row_idxs) <= keep_rows:
        return

    move_idxs = set(row_idxs[: len(row_idxs) - keep_rows])  # oldest rows = topmost data rows
    moved = [lines[i] for i in sorted(move_idxs)]
    kept = [ln for i, ln in enumerate(lines) if i not in move_idxs]
    # Carry the table header + separator (the decor lines) into the archive so it renders as a table on its own.
    table_header = [ln for ln in lines if ln.lstrip().startswith("|") and _is_table_decor(ln)]
    archive = _next_archive_path(closed_file)
    print(f"closed gaps: moving {len(moved)} row(s) -> archive/{archive.name}")
    if dry_run:
        return

    archive.write_text(
        f"# Archived closed gaps ({len(moved)} rows)\n\n" + "".join(table_header) + "".join(moved)
    )
    closed_file.write_text("".join(kept))


def _is_table_decor(line: str) -> bool:
    """A header row (`| # | … |`) or the `| :- | … |` separator, not a data row."""
    cells = line.strip().strip("|")
    return bool(re.fullmatch(r"[\s:|-]+", cells)) or cells.strip().startswith("#")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--docs", type=Path, default=DEFAULT_DOCS, help="directory holding the handoff files")
    ap.add_argument("--history-max-bytes", type=int, default=HISTORY_MAX_BYTES)
    ap.add_argument("--keep-recent", type=int, default=KEEP_RECENT)
    ap.add_argument("--closed-max-bytes", type=int, default=CLOSED_MAX_BYTES)
    ap.add_argument("--keep-closed-rows", type=int, default=KEEP_CLOSED_ROWS)
    ap.add_argument("--dry-run", action="store_true", help="show what would move, change nothing")
    args = ap.parse_args()

    rotate_history(args.docs, args.history_max_bytes, args.keep_recent, args.dry_run)
    rotate_closed_gaps(args.docs, args.closed_max_bytes, args.keep_closed_rows, args.dry_run)


if __name__ == "__main__":
    main()
