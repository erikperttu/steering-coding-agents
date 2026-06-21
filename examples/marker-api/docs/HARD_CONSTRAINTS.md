# Marker: Hard Constraints

<!-- The deep version of the hard-constraints list in AGENTS.md. Each rule's spine is the failure that birthed
     it. Invented for the Marker fiction; the incidents trace to the example's closed gaps so you can grep the
     ledger and find the same reasoning recorded twice: once as the gap that closed, once as the rule it left
     behind. -->

> Each rule is also stated in one line in `AGENTS.md`. This file is where the *why* lives. Before relaxing any
> rule, read the failure that motivated it.

---

## One job per module, stated in its docstring

**The rule.** Every module's top-of-file docstring states its single purpose. A module with no docstring has
undefined scope and must get one (or be split) before the work on it is done.

**The failure it prevents.** Early on, a `helpers.py` accumulated tag logic, URL parsing, and date formatting
because each addition was "just one more small thing." When tag attach needed changing, the relevant code was
three unrelated concerns deep in a 400-line file the structure map described as "misc helpers." Nobody could
locate it from the map, so the agent read the whole file every time, the exact context drain the narrow-straw
rule exists to stop.

**How it's checked.** `gen_structure.py` generates the map from docstrings, so a module with no docstring shows
up as `- (no description)`, a visible to-do, not a silent gap. `search.py` is currently in that state.

---

## One home per concern; route through it, never re-implement

**The rule.** Any operation that derives a fact (URL normalization, tag-name resolution, the bookmark→tag
lookup) lives in exactly one module. Before writing a resolver, normalizer, or lookup, grep for the concern;
if a home exists, call it; if none does, add it there. A stage-local copy is forbidden even when it looks
slightly different.

**The failure it prevents.** This rule exists specifically to stop the agent reinventing or duplicating
functionality it already has, a failure observed repeatedly, not a hypothetical. The agent reads narrowly,
doesn't spot the existing helper, and writes a second one inline. Concretely: a session needed to normalize a
URL, missed the existing `normalize_url`, and wrote its own. The two drifted (one stripped a trailing slash,
the other didn't) so bookmarks that should have deduplicated didn't. The duplicate is the dangerous half:
two functions with the same job and quietly different behavior each look correct in isolation, so review never
catches them, and they fail silently in production. A single home makes the duplicate impossible to create
without first deleting the original, which forces the conflict into the open.

**How it's checked.** Partly mechanical. The structure map's one-line purposes make an existing home greppable
by concern, and the guard skill's "locate before you read" rule is what surfaces it before the agent writes a
rival. The load-bearing habit is grep-the-concern-before-you-write; there is no lint that catches a
semantically duplicate function yet, which is a known soft spot and an open backlog item.

---

## Tag links go through `tags.attach` only

**The rule.** The only path that inserts into `bookmark_tag` is `tags.attach`, which relies on the schema's
`UNIQUE (bookmark_id, tag_id)` via `INSERT OR IGNORE`. No other code writes that table directly.

**The failure it prevents.** A route once inserted a tag link inline to "save a function call." It didn't go
through the `INSERT OR IGNORE` path, so attaching the same tag twice created two links, and the bookmark
double-counted in every tag filter. The fix and its reasoning are recorded in closed gap C3; grep the closed
ledger for `uniqueness` and you'll land on the same incident this rule encodes.

**How it's checked.** A regression test attaches the same tag twice and asserts one link and one count. The
single-entry-point rule is what keeps that guarantee from being bypassed by a second insert path.

---

## Commits live at the operation boundary, not in routes

**The rule.** The `bookmarks` and `tags` functions own their `commit()`. `api/routes.py` maps requests to those
functions and does nothing transactional.

**The failure it prevents.** When a route held an open transaction across two operations, a partial failure
left a bookmark created but its first tag uncommitted, and the next request saw an inconsistent store. Pushing
commits down to the operation boundary made each operation atomic on its own.

**How it's checked.** Not fully mechanical yet; it's a code-review rule and a known soft spot. The guard
skill's "confirm the write landed" step catches the obvious cases; a lint for `commit` calls in the route
layer is an open backlog item.
