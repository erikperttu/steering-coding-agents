# ARCHITECTURE_GAPS.md: Backlog Ledger

_Tracks known gaps between the current implementation and where the project is heading. Update status as
items are started or completed._

_Closed gaps move to `ARCHITECTURE_GAPS_CLOSED.md` at closure time, and older closures rotate further into
`archive/ARCHITECTURE_GAPS_ARCHIVE_{1..N}.md`. The live file below only ever lists open work._

> ⚠️ **Markdown-table gotcha:** a literal `|` inside a `` `code span` `` breaks the table. GFM reads it as a
> cell separator and every row below it renders wrong. The usual offender is a type union like
> `` `int | None` ``; write `` `Optional[int]` `` instead. Scan code spans for `|` before saving.

**Status values:** `open`, `in progress`, `deferred`.

_`deferred` means the gap is real and the design is known, but it shouldn't be worked on until a specific
trigger condition is met._

**Gap IDs are unique handles, not sequence numbers.** The only rule is uniqueness: never reuse or renumber an
ID. A closed gap's row and every `Gap #NNN` cross-reference get grepped long after closure, so a renumber
silently breaks every reference. The numbers do tend to increase over time, which gives a reader or an agent a
loose sense of age, but nothing should depend on the ordering being strict or contiguous.

---

## Identified Gaps

| # | Feature / Requirement | Reasoning for Inclusion | Direction | Status |
| :- | :--- | :--- | :--- | :--- |
| 1 | **<Short bold name for the gap>** | <Why this is a gap: what's missing or wrong today, what it currently does instead, and what breaks because of it. Be concrete; name the file or behavior.> | <The intended fix or end state, in a sentence.> | open |
| 2 | **<Short bold name>** | <Reasoning.> | <Direction.> | deferred |
