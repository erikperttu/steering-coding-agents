# Marker: Session History

_Worked example for the fictional **Marker** bookmark API. Most recent first. Older sessions rotate into
`archive/SESSION_HISTORY_ARCHIVE_1.md` once this file crosses the size threshold (see `../../PHILOSOPHY.md`,
rotation section, run via `scripts/archive_rotate.py`). For current priorities, see `CONTINUE_FROM_HERE.md`._

---

_Older sessions archived: see `archive/SESSION_HISTORY_ARCHIVE_1.md` (sessions 3, 2, 1)._

## Session 7 (2026-06-18): collections feature, end to end

**Theme.** Shipped collections (`POST /collections`, add-to-collection) and surfaced the tag-slug duplication
risk while wiring the import path.

**Built / changed.**
- Added the `collections` table and `POST /collections` with a 200-bookmark cap enforced in the import
  prompt.
- Wired add-to-collection into the bulk-import draft and discovered the slug-normalization hole: the import
  path doesn't go through the handler's lowercasing, so it can fork a tag.

**What it proves / why it matters.** The cap-in-the-prompt and the slug-as-convention are the same class of
mistake: a rule the model or the operator is trusted to apply, rather than one the code enforces. Both became
backlog entries (#3, #1) instead of being patched in place, because the durable fix is structural.

**Carry forward.** Don't land bulk-import until the slug gate (#1) is loud. A silent duplicate tag is the worst
outcome here: it doesn't error, it just slowly splits a tag's bookmarks in half.

---

## Session 6 (2026-06-16): dedup, and a test that lied

**Theme.** Added URL dedup on `POST /bookmarks`; later realized the test for it proves nothing.

**Built / changed.**
- `POST /bookmarks` now matches an incoming URL against stored bookmarks and returns the existing row instead
  of inserting a duplicate.
- Added `bookmarks.dedup.test.ts`.

**What it proves / why it matters.** The test is green but the seed fixture has no colliding URL, so it
exercises insert-then-insert, never insert-against-existing. A green test that can't fail for the reason you
care about is a false-green, logged as #2 to fix by seeding the precondition.

**Carry forward.** When a test goes green on the first try for something subtle, check that it can actually go
red. Cheap to verify, expensive to assume.

---

## Session 5 (2026-06-13): tag filtering on the list endpoint

**Theme.** `GET /bookmarks?tag=…` now filters by tag.

**Built / changed.**
- Added the `?tag=` query param and the join through `bookmark_tags`.
- Backfilled `bookmarks.filter.test.ts` covering present-tag, absent-tag, and no-param cases.

**What it proves / why it matters.** First endpoint that crosses two tables; established the convention that a
filter param always gets an explicit "absent" test, so an empty result is distinguishable from a broken join.

**Carry forward.** Tag matching assumes lowercase slugs, the first hint of what became gap #1.

---

## Session 4 (2026-06-11): tags, attach and detach

**Theme.** Bookmarks can be tagged and untagged.

**Built / changed.**
- `tags` and `bookmark_tags` tables; attach/detach endpoints.
- The handler lowercases the incoming slug inline (with a comment noting "slugs are always lowercase").

**What it proves / why it matters.** The lowercasing-by-comment is the origin of the convention-not-a-gate
problem; at the time it was the simplest thing that worked.

**Carry forward.** One write path today, so the convention holds. It only breaks when a second write path
appears.
