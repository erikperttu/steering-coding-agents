# ARCHITECTURE_GAPS.md: Backlog Ledger

_This is a worked example for a fictional project, **Marker**, a small REST API for saving and tagging
bookmarks (`POST /bookmarks`, `GET /bookmarks?tag=…`, `POST /collections`). It exists to show the texture of a
real gap ledger: how an entry is phrased, what counts as "reasoning," and the kinds of lessons that recur.
Every gap below is invented for Marker to illustrate a pattern. None is scrubbed from a real project._

**Status values:** `open`, `in progress`, `deferred`.

---

## Identified Gaps

| # | Feature / Requirement | Reasoning for Inclusion | Direction | Status |
| :- | :--- | :--- | :--- | :--- |
| 1 | **Tag-slug normalization is a convention, not a gate** | `POST /bookmarks` lowercases the tag slug in the handler, but a comment, not a validator, is what says "slugs are always lowercase." Any new write path (the bulk-import endpoint added later) can skip the lowercasing and silently create a second `TypeScript` tag alongside `typescript`. Nothing fails; the duplicate just accumulates until a `GET ?tag=typescript` returns half the bookmarks. The rule is enforced by operator discipline, which is to say not enforced. | Move normalization behind a single `normalizeSlug()` choke point and add a schema-level validator that rejects a non-normalized slug at the boundary, so a missed call is a loud 400, not a silent duplicate. A convention that fails silently should become a gate that fails loud. | open |
| 2 | **Dedup test passes for the wrong reason (silent false-green)** | `bookmarks.dedup.test.ts` asserts that saving the same URL twice yields one row. It passes, but the seed fixture has no pre-existing bookmark at that URL, so the test exercises insert-then-insert, never insert-against-existing. The real dedup path (matching an incoming URL against a stored one) is never run. A green test here is currently evidence of nothing. | Seed the fixture with the colliding bookmark before the test acts, so the assertion actually exercises the match path. More broadly: a passing test that can't fail for the reason you care about is a false-green, so pin the precondition that makes the failure reachable. | open |
| 3 | **Collection-membership cap is decided by the model, not derived** | When the import flow asks the agent "should this bookmark go in the Reading collection?", the cap (a collection holds at most 200 bookmarks) is described in the prompt and the model is trusted to apply it. The cap is a fact the database already knows, a `COUNT(*)` away. Surfacing it in the prompt and trusting the LLM to do the arithmetic is a hallucination surface one layer up: it will occasionally wave through number 201. | Compute the count and apply the cap in code; the model decides whether the bookmark is topically a fit, never whether there's room. If a decision is mechanically computable from data you already have, compute it rather than asking the model. | open |
| 4 | **Session notes load in full every session, no rotation** | The handoff doc and history are loaded at the start of every session. History has grown past the point where loading it costs more context than the work it informs. There's no rotation, so the cost grows monotonically and will eventually crowd out the actual task. | Add the block-rotation policy: oldest history sessions move to a numbered archive, and the live file keeps pointers plus recent sessions only. A file's length should track what's live, not what's total. | deferred |
| 5 | **No loud check that closed gaps actually left the live ledger** | The close ritual is supposed to migrate `done` rows out of this file, but it's manual. A skipped migration leaves a closed gap sitting in the open backlog, where the next session may re-pick it. Nothing catches the drift. | Wire the migration into the handoff skill and add a check that no row in this file has a closure marker. The discipline shouldn't depend on remembering to perform it. | deferred |
