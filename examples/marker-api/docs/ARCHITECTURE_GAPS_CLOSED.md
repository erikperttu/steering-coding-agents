# ARCHITECTURE_GAPS_CLOSED.md: Closed Backlog (Marker example)

_Gaps that are done, invalidated, or deprecated, moved here from `ARCHITECTURE_GAPS.md` at closure. Oldest
closures rotate further into `archive/ARCHITECTURE_GAPS_CLOSED_ARCHIVE_{1..N}.md` when this file crosses its
size threshold (run `scripts/archive_rotate.py`). Rows are appended at the bottom (newest last), so the
topmost rows are the oldest._

| # | Feature / Requirement | Reasoning for Inclusion | Resolution | Closed in |
| :- | :--- | :--- | :--- | :--- |
| C4 | **`GET /bookmarks` returned soft-deleted rows** | Deleted bookmarks reappeared in the list. | List query now filters `deleted_at IS NULL`. | S5 |
| C5 | **No "absent tag" test on the filter endpoint** | An empty result couldn't be distinguished from a broken join. | Filter tests now always include the absent-tag case. | S5 |
| C6 | **Create accepted an empty URL** | `POST /bookmarks` stored blank-URL rows. | Boundary validator rejects empty or malformed URLs with a 400. | S6 |
