# The Philosophy

_The post behind this half: [Three Documents and One
Rule](https://dontcodethisathome.com/steering-a-coding-agent-across-long-sessions-three-documents-and-one-rule)._

Everything in this repo exists to answer one question. When the agent's context window is smaller than the
work, how do you keep going without starting over every time?

The answer is three documents with strictly separated jobs, one rule that keeps them from rotting, and a
rotation policy that keeps them loadable. That's the whole system, and the discipline is what makes it work,
not the documents themselves.

This doc is the **state** half of steering an agent, the documents that carry where the work stands. The
**rules** half, the contract the agent works under every session, is its companion: see [`CONSTITUTION.md`](CONSTITUTION.md).

---

## 1. Three documents, three jobs, no overlap

Most people keep one notes or progress file. It always becomes the same thing: an undifferentiated pile that's
part todo list, part diary, part backlog. Within a couple of weeks it's too long to load, too noisy to read,
and the agent skims it and misses the one line that mattered.

The fix is to split by tense and audience.

| Document | Tense | Audience | Contains | Never contains |
| :-- | :-- | :-- | :-- | :-- |
| **CONTINUE_FROM_HERE** | Present / future | Next session, first thing it reads | Where things stand now plus what to do next | Any record of what was done |
| **SESSION_HISTORY** | Past | You or the agent, looking back | The narrative: what happened each session, why | Forward plans or current state |
| **ARCHITECTURE_GAPS** | Conditional | The planner, when choosing work | Known gaps as a structured backlog | Narrative; closed items |

The point of the split is that each document has exactly one reason to be read, so each can be optimised for
that one reason. The forward worklist can be short because it never has to also be a record. The history can
be as long as it likes because nobody loads it to decide what to do next.

### CONTINUE_FROM_HERE, the forward worklist

This is the most important file, the one that does the most work. It is the only thing the next session is
required to read in full, so it must be the terse current state plus the next actions, and nothing else.

The temptation, every session, is to write "what we did this session" here, and that is the thing to resist.
The moment this file accumulates a changelog, it stops being a worklist and becomes a diary that the next
session has to wade through to find the two live bullets that matter.

### SESSION_HISTORY, the narrative

This is where "what we did" goes. It's append-only and it can be as detailed as you like, because nothing
loads it by default. You read it on demand when looking back, and so does the agent: ask it what changed a few
sessions ago and it reads the history to answer. What it is never used for is deciding what to do next. At each
session close, the "what we did" that you were tempted to put in the worklist goes here instead.

### ARCHITECTURE_GAPS, the backlog

A table, not prose. Each row is a known gap between where the project is and where it's heading, with a status
(`open`, `in progress`, or `deferred`). It's a backlog the planner reads when choosing what to build. Closed
gaps leave this file at closure (see rotation, below), so the live file only ever shows open work.

The closed half is more than an archive of finished work. The reasoning column on each row records why a thing
was built or fixed the way it was, at the time the decision was made. Months later, when you've forgotten that
reasoning, you grep the closed-gaps file (and its archives) for the gap and recover the intent directly. Both
the operator and the agent use it this way, and it's often faster than reading the code or the git log,
because the row states the intent that the code only implies. Treat the closed ledger as a searchable decision
log, not as dead weight. This is also why a gap's ID is a permanent unique handle rather than a sequence
position: `Gap #123` has to mean the same thing forever for the reference to survive, so IDs are never reused
or renumbered. The roughly increasing numbers are a loose age cue, nothing more.

---

## 2. The mechanical rule that keeps it clean

A split is only as good as your discipline in maintaining it, and discipline that relies on judgment fails the
day you're tired. So the rule that keeps the forward worklist clean is mechanical, meaning you can apply it
without thinking.

Before saving any bullet to CONTINUE_FROM_HERE, check it for two things:

1. **A session marker:** a session number, a date, a run id (`S214`, `2026-06-20`, `run-4471`).
2. **A closure verb:** closed, done, landed, fixed, added, re-proven.

If a bullet contains either, it is a changelog entry, not a worklist entry. Delete it, or rewrite it as the
present-tense fact.

"We closed the validation gap in S214 by adding a pre-commit check" becomes either nothing, or the live
consequence stated plainly: "the pre-commit validation check is now mandatory." A bullet that only makes sense
as a record of what changed does not belong in a forward document at all. It belongs in the history.

This rule is what keeps the worklist usable past the first few weeks. It matters more than the three-document
split itself, because the split without the rule just gives you three files that all decay into changelogs.

---

## 3. Context budget: rotate, don't accumulate

Every file the next session loads costs context. History grows forever, and the backlog accumulates closed
items. Left alone, the files you load at session start grow without bound until they crowd out the actual
work, which is the exact failure the system was meant to prevent, now caused by the system itself.

So the live files are kept small by rotation:

- **History rotates in blocks.** When `SESSION_HISTORY` crosses a size threshold, the oldest block of sessions
  moves to a numbered archive (`SESSION_HISTORY_ARCHIVE_1.md`, `_2.md`, and so on). The live file keeps a
  one-line pointer to each archive and the recent sessions. The archives are there if you ever need them, but
  nothing loads them by default.
- **Closed gaps leave the backlog at closure.** A gap that's done moves from `ARCHITECTURE_GAPS` to an
  `ARCHITECTURE_GAPS_CLOSED` file, and old closures rotate further into numbered archives. The live backlog
  only ever shows open work, so its length tracks remaining work, not total work.

The principle: a file's length should track what's live, not what's total. Anything historical is one pointer
away, never in the hot path. [`scripts/archive_rotate.py`](scripts/archive_rotate.py) automates the threshold check and the move.

Rotation is a script, not a job for the agent, and that ordering is the important part. Before the script
existed, the agent did the archiving by hand, and that is where the knowledge loss happened. An LLM asked to
move a long, detailed entry does not move it verbatim: it paraphrases, it trims the detail it judges
redundant to save tokens, or it mangles the entry under context pressure, and the detail it drops is often the
reasoning that made the entry worth keeping. A
script relocates the bytes exactly as written. Saving tokens by keeping the live files small is the second
benefit. The first is fidelity: the most detailed entries are exactly the ones you cannot afford to have
quietly rewritten, and a deterministic move never rewrites them. When text has to survive unchanged, a script
is the right tool, not the agent.

Archiving is not deletion. The archived sessions and closed gaps stay in the repo and stay greppable; rotation
only moves them out of the files that load by default. So the searchable decision record keeps growing while
the per-session context cost stays flat, which is exactly the property that makes the closed ledger usable as
a long-term history rather than a place where finished work goes to be forgotten.

### Where the files live

Commit these files in the project's own git repository, alongside the code (a `docs/` directory works well).
That gives you three things: they version with the code, so a gap row and the commit that closed it share one
history; the agent already has them checked out, so they load with no extra wiring; and one grep covers code
and notes together. The cost is that your session notes become part of the repo's history. That's fine for a
solo project or a team that wants them, and wrong for a shared repo where colleagues would rather not carry
your worklog, in which case keep them in a separate repository or a gitignored local directory and accept the
loss of the shared history and the single grep. None of this is a hard rule. The only real requirement is that
the files persist across sessions and stay reachable by you and the agent. Past that, keep them wherever you
are comfortable.

This requirement bites hardest in ephemeral or containerized environments, where the agent's own memory files
do not survive a fresh container. There, persisting the files somewhere that outlives the run stops being a
preference, and version control is one of the few options that does it well.

---

## 4. Make the handoff a command, not a ritual

A discipline you have to remember to perform is one you will eventually skip, usually at the end of a long
session when you're out of energy, which is exactly when the handoff matters most.

So the session-close handoff is wired as a runnable skill ([`.claude/skills/handoff-update/`](.claude/skills/handoff-update/)): one command that
folds "what we did" into the history, prunes the worklist against the rule, migrates any closed gaps, and runs
the rotation check. The agent does the mechanical parts, and you confirm. Closing a session well becomes the
path of least resistance instead of a chore you talk yourself out of.

---

## 5. Why steered, not autonomous

This system assumes a human in the loop, steering. The documents are the shared memory between you and the
agent across sessions. They're where your steering decisions get recorded so they survive a context reset, and
the next session inherits them instead of relitigating them.

A fully autonomous loop needs different machinery, because it can't ask you what's next. This is deliberately
the hands-on version. It is cheap to steer and durable across sessions, and it keeps the interesting decisions
where they belong, with you. The system's job is to make sure you only have to make each decision once.
