---
name: handoff-update
description: Close out a work session cleanly. Fold "what we did" into the history, prune the forward worklist against the mechanical rule, migrate any closed backlog items, and run the rotation check. Invoke at the end of a session before context is lost.
---

# Handoff Update

The session-close routine that keeps the three handoff documents from rotting. Run it at the end of a session.
The point is to make a good handoff the path of least resistance: you do the thinking, the skill does the
mechanical bookkeeping.

> **Not Claude-specific.** This is packaged as a Claude Code skill, but the routine is just four steps. In any
> other setup it's a slash command, a `make handoff`, or a script you run by hand. Nothing below depends on
> Claude, so adapt the invocation and keep the steps.

## Run it as the last thing before you shut down

This is the session-close checkpoint, the last thing you do before closing the terminal or editor. It is the
natural place to hang the rest of your closing ritual: run the full test suite, the linter, a type check,
regenerate any derived docs, whatever your project gates on before a session counts as done. The four steps
below are the documentation side of the close; pair them with your own checks so you leave the project green
and the handoff clean in one pass. If you skip it, the next session starts blind.

## What this skill does NOT touch

It does not change project code. It only edits the three handoff documents and their archives.

## Steps

### 1. Fold "what we did" into the history
Write a new `## Session <N> (<date>): <theme>` block at the top of `SESSION_HISTORY.md`, following the
template: theme, built/changed, what-it-proves, carry-forward. This is where all past-tense narrative goes.
Everything you were tempted to write into the worklist during the session belongs here.

### 2. Prune the forward worklist against the rule
Open `CONTINUE_FROM_HERE.md` and apply the mechanical rule to every bullet under *Current state*: if a bullet
contains a session marker (a session number, a date, a run id) or a closure verb (closed, done, landed, fixed,
added, re-proven), it is a changelog entry, not a worklist entry.

For each offending bullet, either delete it (the narrative is now in the history) or rewrite it as the
present-tense fact (keep only the live consequence, drop how it got there). Then update the *Next-session
priority* list to reflect what's actually next, and refresh the `_Last updated_` line.

### 3. Migrate closed backlog items
For each row in `ARCHITECTURE_GAPS.md` whose status reached done this session, move the row out to
`ARCHITECTURE_GAPS_CLOSED.md` (with a one-line note on how it closed). The live backlog must only ever contain
open, in-progress, or deferred work. Check that no row left in `ARCHITECTURE_GAPS.md` carries a closure marker.

### 4. Run the rotation check
Run `scripts/archive_rotate.py`. If `SESSION_HISTORY.md` or `ARCHITECTURE_GAPS_CLOSED.md` crossed its size
threshold, it peels the oldest block into a numbered archive and leaves a pointer behind. This keeps the files
the next session loads small; their length should track what's live, not what's total.

## Done when

- A new history block exists for this session.
- The worklist passes the rule (no changelog bullets) and its next-priority list is current.
- No closed items remain in the live backlog.
- The rotation check has run.
