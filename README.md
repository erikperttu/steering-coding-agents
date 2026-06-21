# steering-coding-agents

A small system for **steering a coding agent across long, multi-session work** without drowning in context or
losing the thread between sessions, used over hundreds of sessions on one long-running project.

The full writeup is two companion posts: **[Three Documents and One
Rule](https://dontcodethisathome.com/steering-a-coding-agent-across-long-sessions-three-documents-and-one-rule)** (the state half) and **[The
Rules It Can't Drift From](https://dontcodethisathome.com/steering-a-coding-agent-across-long-sessions-the-rules-it-cant-drift-from)** (the
standing-rules half). This repo is the templates, worked example, and scripts that go with them.

This is not a framework and it's not a prompt pack. It's the set of plain-markdown documents, discipline
rules, and helper scripts I actually use to keep an agent coherent over hundreds of sessions on a hard,
long-running project. Everything here is the operating practice, meaning how a human keeps a hand on the
wheel. None of it is specific to any one codebase.

The system has two halves, and they answer different questions:

- **State**, the *where are we?* half. The handoff documents that carry what happened, what's open, and what to
  do next. This half changes every session and rots if you let it. Read [`PHILOSOPHY.md`](PHILOSOPHY.md).
- **Standing rules**, the *how do we work here, and what must never happen?* half. The contract the agent loads
  every session: the conventions, the hard constraints, the generated map of the codebase. This half barely
  changes and is the part most people skip. Read [`CONSTITUTION.md`](CONSTITUTION.md).

Both lean on the same split: a human writes the judgment, and scripts do the exact, mechanical work.

> **Hands on the wheel, not hands off.** This describes a steered workflow: me driving the agent
> interactively, correcting course, deciding what's next. It is deliberately not a fully autonomous loop. The
> point of the system is to make my steering cheap and durable across sessions.

## The problem it solves

A single agent session has a finite context window. Real work doesn't fit in one. So every long project hits
the same three failure modes:

1. **Lost working state between sessions.** Conventions and rules can persist in a file, but the moving state of the work does not, so the next session re-derives what the last one had worked out.
2. **Context bloat within a session.** History, dead ends, and stale notes crowd out the actual work.
3. **Decay of the notes themselves.** Handoff documents rot into unreadable changelogs within a week.

This repo is the system that addresses all three, plus the standing-rules layer that keeps the agent acting
correctly once it has its bearings.

## The pieces

**State, the handoff documents:**

| File | Role | One-line job |
| :-- | :-- | :-- |
| [`templates/CONTINUE_FROM_HERE.template.md`](templates/CONTINUE_FROM_HERE.template.md) | **Forward worklist** | The only thing the next session reads first: current state plus what to do next. Present tense, no history. |
| [`templates/SESSION_HISTORY.template.md`](templates/SESSION_HISTORY.template.md) | **Narrative record** | What happened, session by session. The story. Grows forever, then rotates. |
| [`templates/ARCHITECTURE_GAPS.template.md`](templates/ARCHITECTURE_GAPS.template.md) | **Backlog ledger** | Known gaps between where the project is and where it's going. A structured table, not prose. |
| [`PHILOSOPHY.md`](PHILOSOPHY.md) | **The why** | The three-document split, the mechanical rule that keeps them clean, and the rotation policy. |
| [`scripts/archive_rotate.py`](scripts/archive_rotate.py) | **Lossless rotation** | Moves old history and closed gaps to archives verbatim (a script, never the agent, so detail is never rewritten), keeping the live files loadable. |

**Standing rules, the contract the agent works under:**

| File | Role | One-line job |
| :-- | :-- | :-- |
| [`templates/AGENTS.template.md`](templates/AGENTS.template.md) | **The agent contract** | The always-loaded rules file (`CLAUDE.md`/`AGENTS.md`): what's true, what's required, how we work. Short, because it loads every session. |
| [`templates/HARD_CONSTRAINTS.template.md`](templates/HARD_CONSTRAINTS.template.md) | **The non-negotiables** | The deep version of the contract's rule list: each rule plus the failure that motivated it, so nobody optimizes it away later. |
| [`CONSTITUTION.md`](CONSTITUTION.md) | **The why** | The standing-rules half: the always-loaded contract, generated facts, and making the rules enforce themselves. |
| [`scripts/gen_structure.py`](scripts/gen_structure.py) | **Generated map** | Builds the project structure map from the code's own docstrings, so the map can never drift or be hallucinated. |

**Shared:**

| File | Role | One-line job |
| :-- | :-- | :-- |
| [`examples/marker-api/`](examples/marker-api/) | **A worked example** | Both halves filled in for a small fictional bookmark API, with real rotation output and a real generated map, so you can see the texture before adapting it. |
| [`.claude/skills/handoff-update/`](.claude/skills/handoff-update/) | **Close-session skill** | The handoff as one command, so closing a session is a routine rather than a ritual you forget (state half). |
| [`.claude/skills/guard/`](.claude/skills/guard/) | **Per-action skill** | The self-check the agent runs against its own work, so the standing rules are enforced while it works, not just read (rules half). |
| [`.claude/skills/architecture-review/`](.claude/skills/architecture-review/) | **Periodic-audit skill** | A whole-codebase sweep against your conventions (not a diff review) that surfaces convention drift the per-action checks missed. |
| [`.claude/skills/refactor/`](.claude/skills/refactor/) | **Fix skill** | Splits a file that holds more than one responsibility, decided by a cohesion test, never by line count. The natural fix for an audit's cohesion findings. |

## How to use it

1. Read [`PHILOSOPHY.md`](PHILOSOPHY.md) (state) and [`CONSTITUTION.md`](CONSTITUTION.md) (rules). They're short and they're the actual idea.
2. Copy the templates into your project's `docs/` (or wherever), and the agent contract to wherever your agent
   auto-loads it.
3. Adapt the example in [`examples/marker-api/`](examples/marker-api/) to your own project for the first few entries.
4. Wire the rotation script, the structure generator, and the handoff skill once, then run the loop.

## What this is not

- Not tied to any language, framework, or agent. The documents are plain markdown.
- Not the internals of the project I built it on. The example here is a fictional bookmark API, and every
  illustrative gap is written fresh for that fiction, not scrubbed from real work.
- Not a substitute for thinking. It doesn't do the thinking for you; it carries the thinking across sessions.
