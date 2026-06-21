# Archived closed gaps (3 rows)

| # | Feature / Requirement | Reasoning for Inclusion | Resolution | Closed in |
| :- | :--- | :--- | :--- | :--- |
| C1 | **No `404` shape on unknown bookmark id** | Read/delete returned a bare 500 on a missing id, leaking a stack trace. | Added the `{ error: { code, message } }` 404 path, now the shared error convention. | S3 |
| C2 | **Seed fixture ids were random per run** | Tests couldn't assert on a stable id, so assertions were vague. | Pinned the fixture to `bm-1`…`bm-12`. | S3 |
| C3 | **Tag attach had no uniqueness guard** | The same tag could attach to a bookmark twice, double-counting in filters. | Added a unique constraint on `(bookmark_id, tag_id)`. | S4 |
