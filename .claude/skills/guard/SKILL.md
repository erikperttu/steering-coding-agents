---
name: guard
description: The in-session self-check the agent runs against its own work, so the standing rules are enforced and not just read. Locate before reading, confirm writes landed, keep derived state fresh, gate "done" on tests, and stay inside the context budget. Invoke continuously during work, not at session close.
---

# Guard

The enforcement layer for the standing rules. The agent contract (`AGENTS.md` / `CLAUDE.md`) states what's
required; this skill is how those requirements get *checked* during the work instead of forgotten three hours
into a session. It is the standing-rules counterpart to the `handoff-update` skill: handoff keeps the
documents clean at session close, guard keeps the work honest while it happens.

> **Not Claude-specific.** Packaged as a skill, but every rule below is a plain discipline. In another setup
> it's a checklist, a pre-commit hook, or a habit. Adapt the invocation; keep the rules. The specifics (which
> index, which test command) are yours to fill in from the project's contract.

## Why a skill and not a paragraph in the contract

A rule the agent only *reads* is one it forgets the moment it's moving fast. Wiring the checks into a skill the
agent runs against its own work is what turns a rule from words on a page into something enforced, and it makes
the disciplined path the path of least resistance, the same move as making the handoff a command instead of a
ritual. What can be mechanically checked should be mechanically checked.

## Rules

### 1. Locate before you read
Never read a whole file to find one function. Use the project's index, structure map, or search to get the
exact symbol and its line range, then read only that range. Reading blind is the failure this prevents: it
pulls hundreds of unneeded lines into context and bypasses the facts the index already has. This is the
"narrow straw", the habit that does the most to keep context clean.

### 2. Confirm the write landed
After an edit, verify the change is where you think it is before building on it, by re-reading the just-changed
symbol or checking the tool reported success rather than a silent partial write. Don't stack a second edit on an
assumption about the first.

### 3. Keep derived state fresh
If the project has anything generated from the code, such as a structure map, an index, or a symbol database,
and you made a structural change (moved, renamed, added, deleted), regenerate it before you rely on it again. A
stale derived artifact is worse than none: the agent trusts it. (For Marker: re-run `gen_structure.py` after moving
or adding a module.)

### 4. Gate "done" on tests
A task is not done because the code looks right. It is done when the tests covering the changed modules pass.
Run the targeted tests for what you touched during red/green cycling; for a high-blast-radius change (a widely
imported module), run the full suite as a safety check. Never declare done on an unrun gate.

### 5. Stay inside the context budget
Long command output and re-reads are the top context drains. Tail noisy commands rather than dumping them.
Delegate broad searches and multi-file audits to a sub-agent so its output burns on its side and you get back
a summary. Never re-read a file you just edited; the edit already confirmed it landed.

## Done when

- Every read this session went through locate-first, not a blind whole-file read.
- Structural edits were followed by a regenerate of any derived artifact before it was next used.
- The tests covering the changed modules pass.
- No avoidable raw dumps or re-reads bloated the context.
