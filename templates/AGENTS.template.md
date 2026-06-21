# <PROJECT>: Agent Contract

<!-- This is the standing-rules file the agent loads at the START OF EVERY SESSION (name it CLAUDE.md,
     AGENTS.md, or whatever your agent reads automatically). It is the constitution, not the logbook: it holds
     what is ALWAYS true and ALWAYS required, never what happened in a given session. Session state lives in
     CONTINUE_FROM_HERE.md / SESSION_HISTORY.md / ARCHITECTURE_GAPS.md. Keep this file short enough that loading
     it every session is cheap: rules and pointers, not prose. -->

## What this project is
<One or two sentences. What the project does and the single idea a new session needs to orient. The agent
starts each session with fresh context; this is the first thing that orients it.>

## Project structure
> Module map: `<PATH/TO/PROJECT_STRUCTURE.md>`. **GENERATED** by `scripts/gen_structure.py`. Never hand-edit
> it; to change a description, edit the module's own docstring/header comment and regenerate. The code owns the
> structure; this file is a cheap human- and agent-readable view of it.

## Hard constraints
> Extended rationale and the failure that birthed each rule: `<PATH/TO/HARD_CONSTRAINTS.md>`. Keep this list to
> one line per rule so it's cheap to load every session; the *why* lives in that doc.

<!-- The non-negotiables. Each is a rule the agent must never violate, stated so it can act on it without
     judgment. Keep the rationale one clause; the long version lives in HARD_CONSTRAINTS.md. Prefer rules that
     are mechanically checkable. Delete the examples below and write your project's real ones. -->

- **<Single-purpose modules>:** every module states its one job in its top-of-file docstring; names like
  `utils`/`helpers`/`misc` signal undefined scope: split or rename.
- **<One home per concern>:** any operation that derives a fact from canonical data lives in ONE module per
  concern. Before adding a resolver/normalizer/matcher anywhere, grep for the concern; route through the
  existing home or add it there. Stage-local copies are forbidden even when they look slightly different.
- **<No silent failure>:** catch specific exceptions, never a bare catch-all that swallows the error. If a
  broad catch is genuinely needed, log the type and message, never silently continue.
- **<Tests gate done>:** a task is not done until the tests covering the changed modules pass. A new module
  ships with its test file in the same change; a fixed bug ships with a regression test in the same change.
- **<No compatibility shims>:** when a replacement lands, delete the thing it replaces in the same change. No
  `_v1`/`_legacy` shims or "kept for revertability" dead code carried across sessions.
- **<...your project's real constraints...>**

## Tool / workflow protocol
> The mechanical checks for these are wired into the `guard` skill, so they're enforced during the work, not
> just read here.

<!-- The standard procedures the agent should follow every time, in order. These are the "how we work here"
     rules that a new hire would need told. Examples: how to locate code before reading it, when to re-sync a
     derived index, how to run the targeted vs. full test suite, what "done" means. -->

1. <Locate before you read: use the project's index/search to get the exact range, don't read whole files blind.>
2. <After a write, re-verify the change landed where you think it did before moving on.>
3. <After a structural change, regenerate any derived map/index before relying on it.>
4. <Before declaring a task done, run the gate in `scripts/<...>` and confirm green.>

## Where the standing rules stop
<!-- Optional but honest: name what this file deliberately does NOT cover, so the agent doesn't invent rules.
     E.g. "session state and what to do next live in CONTINUE_FROM_HERE.md, not here." -->
