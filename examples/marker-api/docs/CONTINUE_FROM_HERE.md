# Marker: Handoff Document

_Worked example for the fictional **Marker** bookmark API. Shows a forward worklist filled in mid-project.
Pointers: backlog in `ARCHITECTURE_GAPS.md`, history in `SESSION_HISTORY.md`._

> **⛔ READ FIRST.** Forward worklist only: current state plus what's next. No "what we did"; that lives in
> `SESSION_HISTORY.md`. **Rule:** a bullet with a session marker or a closure verb is a changelog entry, so
> delete it or rewrite it as the present-tense fact.

_Last updated: Session 7 close (2026-06-18). Collections feature is live end-to-end; next is closing the
tag-slug normalization gap (#1) before the bulk-import endpoint can land safely._

---

## Current state

- **Bookmark CRUD and tag filtering work.** `POST /bookmarks`, `GET /bookmarks?tag=…`, and tag attach/detach
  are green against the seed fixture (`bm-1`…`bm-12`, tags lowercase-slugged).
- **Collections are live.** `POST /collections` and add-to-collection work; a collection holds up to 200
  bookmarks. The cap is currently enforced in the import prompt, not in code (see backlog #3).
- **Tag-slug normalization is a convention, not a gate.** The write handler lowercases slugs; nothing
  validates it. A second write path can silently create a duplicate `TypeScript` / `typescript` tag. This is
  the standing risk that blocks the bulk-import endpoint.
- **The dedup test is weak.** `bookmarks.dedup.test.ts` is green but never exercises insert-against-existing
  (the fixture has no colliding URL), so dedup is effectively unverified.

---

## Next-session priority

### 1. START HERE: close the tag-slug gate (#1)
Route all slug writes through one `normalizeSlug()` choke point and add a boundary validator that returns
`400` on a non-normalized slug. This is a prerequisite for the bulk-import endpoint: until a missed
lowercasing is loud, bulk import will quietly fork tags. The handler logic already lowercases, so the work is
making it the only path and making a bypass fail.

### 2. Fix the dedup false-green (#2)
Seed the fixture with a bookmark at the colliding URL before the test acts, so the assertion exercises the
match path. Confirm it can fail by temporarily breaking the dedup check (it should go red).

### 3. Derive the collection cap (#3)
Move the 200-cap from the prompt into a `COUNT(*)`-backed check in code. The model decides topical fit; code
decides whether there's room.

---

## Watch / deferred

- **History/notes rotation (#4):** not actionable until `SESSION_HISTORY.md` crosses the size threshold; wire
  `scripts/archive_rotate.py` then.
- **Closed-gap migration check (#5):** fold into the handoff skill when #1 through #3 start closing and the
  backlog churns enough to drift.
