# Marker: worked example

Both halves of the system filled in for a fictional bookmark API: the handoff documents with a real,
already-rotated set of archives, and the standing-rules contract with a real generated structure map. So you
can see the whole thing in steady state.

The layout mirrors a real project. The `AGENTS.md` contract and the `src/` source tree sit at the example root,
because the contract is the file an agent auto-loads, and everything else lives under `docs/`, with rotated
history and closed gaps in `docs/archive/`.

**State, the handoff documents (`docs/`):**

| File | Role |
| :-- | :-- |
| `docs/CONTINUE_FROM_HERE.md` | Forward worklist, mid-project (points at open gaps #1 through #3) |
| `docs/SESSION_HISTORY.md` | Narrative record. The live file keeps recent sessions, with a pointer to the archive |
| `docs/ARCHITECTURE_GAPS.md` | Open backlog. 5 gaps illustrating the recurring lesson categories |
| `docs/ARCHITECTURE_GAPS_CLOSED.md` | Closed backlog. The live file keeps recent closures, older ones archived |
| `docs/archive/` | What rotation peeled off: older sessions, older closed rows, and a header per file |

**Standing rules, the contract:**

| File | Role |
| :-- | :-- |
| `AGENTS.md` | The always-loaded contract for Marker: what it is, the hard constraints, the standard procedures. At the root, where an agent auto-loads it |
| `docs/HARD_CONSTRAINTS.md` | The deep version of the contract's rule list: each rule plus the failure that birthed it. The incidents trace back to the closed gaps, so the same reasoning shows up twice |
| `src/` | A small but runnable bookmark API (mostly Python, one TypeScript client). It gives the structure map real code to generate from, and the test suite something real to exercise |
| `tests/` | A real pytest suite over `src/` — bookmark CRUD, tag attach/detach idempotency, search-by-tag, and the route handlers. `python3 -m pytest tests/` is green |
| `docs/PROJECT_STRUCTURE.md` | Real `gen_structure.py` output. Note `search.py` shows as `- (no description)`: its docstring is missing, which the map surfaces as a to-do |

> Everything here is invented for Marker to show the texture of the system. None of it is scrubbed from a real
> project; the gaps, sessions, rules, and code were authored fresh for this fiction.

## The map is real generator output

`docs/PROJECT_STRUCTURE.md` was produced by running the structure generator against `src/`, not written by hand:

```sh
python3 ../../scripts/gen_structure.py --root src --out docs/PROJECT_STRUCTURE.md
```

That's the whole point of generating it: edit a module's docstring in `src/`, re-run, and the map tracks the
code automatically. The one undescribed module (`src/search.py`) shows up as a blank in the map on purpose:
a generated map turns "every module states its one job" from a rule you have to remember into a visible gap.

## The src/ tree is a real, tested package

`src/` isn't a stub: it's a small but working bookmark API, and `tests/` is a pytest suite that asserts real
behavior — bookmark CRUD, the `(bookmark_id, tag_id)` uniqueness invariant from closed row C3 (a double-attach
must not double-count the bookmark in tag filters), search-by-tag filtering, and the route handlers that wire
requests to the bookmark and tag operations:

```sh
python3 -m pytest tests/
```

So the same code that feeds the structure map also runs green — the example is exercisable, not just
scaffolding for the docs.

## The docs/archive/ dir is real rotation output

`docs/archive/SESSION_HISTORY_ARCHIVE_1.md` (sessions 1 through 3) and
`docs/archive/ARCHITECTURE_GAPS_CLOSED_ARCHIVE_1.md` (rows C1 through C3), and the pointer line near the top of
each live file, were produced by running the rotation script, not written by hand. To reproduce from a single
combined history and ledger, restore the older blocks into the live files and run:

```sh
python3 ../../scripts/archive_rotate.py --docs docs \
    --history-max-bytes 2500 --keep-recent 4 \
    --closed-max-bytes 1200 --keep-closed-rows 3
```

(The small thresholds are so the demo fires on tiny example files. The script's production defaults are 40 KB,
12 recent sessions, and 50 closed rows; see `scripts/archive_rotate.py`.)

The result is the point of the whole system: the files the next session loads (`docs/SESSION_HISTORY.md`,
`docs/ARCHITECTURE_GAPS_CLOSED.md`) stay short and track live work, while nothing historical is lost. It's one
pointer away in `docs/archive/`.

Because nothing is lost, the closed ledger and its archive stay greppable as a decision log. Say you come back
months later and can't remember why tag attach has a `(bookmark_id, tag_id)` constraint. Running
`grep -ri uniqueness docs/ARCHITECTURE_GAPS_CLOSED.md docs/archive/` lands on row C3 in the archive, whose
reasoning column records the original cause (the same tag could attach twice and double-count in filters). The
intent is recoverable straight from the row, even though that gap closed long ago and was rotated out of the
live files.
