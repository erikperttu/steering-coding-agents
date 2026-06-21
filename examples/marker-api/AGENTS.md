# Marker: Agent Contract

<!-- The standing-rules file an agent loads at the start of every session. Constitution, not logbook: what is
     always true and always required. Session state lives in docs/CONTINUE_FROM_HERE.md / docs/SESSION_HISTORY.md /
     docs/ARCHITECTURE_GAPS.md. Invented for the Marker fiction to show the texture; adapt, don't copy. -->

## What this project is
Marker is a small bookmark API: store URLs, tag them, and filter by tag. SQLite-backed, one module per
concern. The whole point of the project is to be small enough that the system around it (the handoff
documents and these rules) is the actual subject.

## Project structure
> Module map: `docs/PROJECT_STRUCTURE.md`. **GENERATED** by `scripts/gen_structure.py` from `src/`. Never hand-edit
> it; to change a description, edit the module's own docstring and regenerate. A `- (no description)` row
> (today: `search.py`) is a module whose single purpose nobody has written down yet. Fill it in at the source,
> don't paper over it in the map.

## Hard constraints
> The failure that birthed each rule: `docs/HARD_CONSTRAINTS.md`. The list here is one line per rule; the why lives
> there. Several trace to closed gaps; grep the closed ledger and you'll find the same reasoning recorded twice.

- **One job per module, stated in its docstring.** The top-of-file docstring is what the structure map
  generates from, so a module with no docstring is a module with undefined scope. `search.py` currently
  violates this; closing that is a standing chore, not a feature.
- **One home per concern; route through it, never re-implement.** Any derived operation (URL normalization,
  tag-name resolution, the bookmark→tag lookup) lives in exactly one module. Before writing a
  resolver/normalizer/lookup, grep for the concern; if a home exists, call it; if none does, add it there. A
  stage-local copy is forbidden even when it looks slightly different. This rule exists specifically because
  agents reinvent functionality they don't immediately find. See `docs/HARD_CONSTRAINTS.md` for the failure mode.
- **Tag links go through `tags.attach` only.** The `(bookmark_id, tag_id)` uniqueness rule lives in the
  schema and is leaned on by `attach`'s `INSERT OR IGNORE`. Never write a second path that inserts into
  `bookmark_tag` directly; a double-attach must stay a no-op, or bookmarks double-count in tag filters (the
  reasoning is recorded in closed gap C3; grep the closed ledger for it before touching tag attach).
- **Commit at the operation boundary, not in routes.** The `bookmarks`/`tags` functions own their commits;
  `api/routes.py` maps requests and nothing else. Don't push SQL or commits up into the route layer.
- **A change ships with its test.** New module → new test in the same change. Fixed bug → regression test in
  the same change. Green tests on the changed modules is what "done" means.

## Tool / workflow protocol
> These checks are wired into the `guard` skill so they're enforced during the work, not just read here.

1. Locate before reading: find the function and its line range in `docs/PROJECT_STRUCTURE.md` / the index, then
   read only that range, don't pull whole files blind.
2. After editing `src/`, regenerate the map (`python3 ../../scripts/gen_structure.py --root src --out
   docs/PROJECT_STRUCTURE.md`) so it never drifts from the code.
3. Before declaring a task done, run the tests covering the changed modules and confirm green.

## Where the standing rules stop
This file holds rules, not state. What to do next lives in `docs/CONTINUE_FROM_HERE.md`; what happened lives in
`docs/SESSION_HISTORY.md`; open work lives in `docs/ARCHITECTURE_GAPS.md`. If a line here is about a specific session,
it is in the wrong file.
