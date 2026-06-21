---
name: architecture-review
description: A periodic audit of the WHOLE codebase against the project's own conventions and hard constraints, not a review of the current session's diff. Surfaces convention drift that accumulated in code nobody touched recently, and reports it as a table you triage. Run every few sessions as hygiene, not every edit.
---

# Architecture Review

The hard constraints in the agent contract are only as good as your ability to find where they're violated.
This skill audits the whole codebase against them on a cadence and reports the violations as a table. It is
the codebase-level counterpart to the `guard` skill: guard checks each action while you work, this catches what
slipped past, accumulated, or was never caught in the first place.

> **Not Claude-specific.** Packaged as a skill, but it's a checklist run on a schedule. Adapt the invocation;
> keep the discipline. The checks themselves are *your* conventions: seed them from your contract's hard
> constraints, one check per rule.

## This is NOT a diff review: audit the whole codebase

The single most important rule. A violation is a violation regardless of when, or by which session, it was
introduced. **"Pre-existing, out of scope" is never a reason to skip, downgrade, or omit a finding.** It is
the exact failure this skill exists to prevent. The default instinct, for an agent and a tired human alike, is
to scope a review to what was just touched. But convention drift accumulates precisely in the code nobody
touched recently, and only a whole-codebase pass surfaces it. If you find yourself writing "pre-existing,"
stop: report it as a row. The one acceptable carve-out is a finding already tracked as an open backlog item,
and even that is reported as a row noting its tracked status, not silently dropped.

## Two kinds of check

Each convention falls into one of two buckets, and they need different handling:

- **Mechanical checks**: grep-able patterns: banned names (`utils`/`helpers`/`misc`), a forbidden call
  shape, a module missing its docstring, a bare catch-all exception. These can be scripted into a collector
  that emits raw hits, as a per-project accelerator. The collector never *classifies*: its grep nets are
  broad and will match deliberate, sanctioned sites; the triage is this skill's job, not the script's.
- **Judgment checks**: the ones a grep can't do: module cohesion (does a file mix unrelated concerns), the
  same fact derived in two places, a decision that should be computed but is left to the model, a duplicated
  function body. These need reasoning over the code, not a pattern match.

If you script the mechanical passes, the script is an accelerator, not a replacement. When it's missing or
errors, fall back to running the greps by hand. The convention list stays the authoritative definition.

## Protocol

1. Run the mechanical collector if you have one, or the greps by hand, to get the raw hits.
2. Triage every hit: real violation, or a sanctioned site (a deliberate canonical home, a documented
   false positive, an already-tracked item). The judgment is the point; the grep only narrows where to look.
3. Run the judgment-only checks the collector can't: cohesion, duplication, derived-fact-in-two-places.
4. Report everything in one table. Don't skip a check; if it found nothing, note that in the summary line, not
   as a row.

## Output format

| # | Location | Finding | Convention | Fix | Effort |
|---|----------|---------|------------|-----|--------|

Then a summary line: "N findings across C checks. M quick fixes (< 10 min), K need tracking as backlog items."

**Hand-off.** Cohesion findings (a file mixing unrelated concerns, not "a file over N lines") chain straight
to the `refactor` skill. Everything else is user-directed: present the table and let the operator pick what to
act on. The audit's job is to *find and report*, not to silently start fixing.

## When to run

- Every few sessions, as a standing hygiene check.
- After any session that adds new infrastructure: new modules, new data flows, new config.
- After extracting a new shared/canonical helper: confirm nothing else still re-implements the same concern.
- Before a milestone, as a final pass.

Not every session, and not on the working-tree diff. That cadence is the `guard` skill's job; this one is the
periodic whole-codebase sweep.
