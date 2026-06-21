# Archived sessions (3, 2, 1)

## Session 3 (2026-06-09): bookmark read + delete

**Theme.** Rounded out CRUD with `GET /bookmarks/:id` and `DELETE /bookmarks/:id`.

**Built / changed.**
- Read and delete handlers; 404 path on unknown id.

**What it proves / why it matters.** Settled the error-shape convention (`{ error: { code, message } }`) reused
by every endpoint since.

**Carry forward.** Nothing outstanding.

---

## Session 2 (2026-06-06): create + list bookmarks

**Theme.** `POST /bookmarks` and `GET /bookmarks`.

**Built / changed.**
- Create + list handlers against the `bookmarks` table; seed fixture `bm-1`…`bm-12`.

**What it proves / why it matters.** Established the seed fixture every later test reads from.

**Carry forward.** Nothing outstanding.

---

## Session 1 (2026-06-04): project skeleton

**Theme.** Repo, server, schema, and the three handoff documents.

**Built / changed.**
- Express server, SQLite schema, test harness, and the initial `CONTINUE_FROM_HERE` / `SESSION_HISTORY` /
  `ARCHITECTURE_GAPS` trio.

**What it proves / why it matters.** Set up the handoff system before writing any feature, so continuity was in
place from session 2 onward, not retrofitted.

**Carry forward.** Nothing outstanding.
