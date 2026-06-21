# The Constitution: standing rules

_The post behind this half: [The Rules It Can't Drift
From](https://dontcodethisathome.com/steering-a-coding-agent-across-long-sessions-the-rules-it-cant-drift-from)._

[`PHILOSOPHY.md`](PHILOSOPHY.md) covers one half of steering an agent across long work: the **state** half, the documents that
carry what happened and what to do next. This is the other half, the **rules**: the conventions, constraints,
and standard procedures the agent loads at the start of every session and is held to while it works.

The two halves answer different questions. State answers *where are we?* Rules answer *how do we work here, and
what must never happen?* State changes every session and rots if you let it, which is why the worklist needs a
mechanical rule to stay clean. Rules barely change and do not rot the same way, because a rule is not a record
of anything that happened. It is a contract the work runs under. The failure mode is the opposite one: rules
that are never written down, so every session the agent rediscovers them, or violates them.

The agent's working context is fresh at the start of every session, however much or little the setup carries
over otherwise. You onboard it the way you onboard a new engineer, and a new engineer needs two things: the
current state of the work, and the house rules. The state half hands over the first. This half hands over the second.

---

## 1. The always-loaded contract

There is one file the agent reads at the start of every session automatically (`CLAUDE.md`, `AGENTS.md`, or
whatever your agent picks up; [`templates/AGENTS.template.md`](templates/AGENTS.template.md) is the starting point). It holds what is always
true about the project and what is always required of the agent. Because it loads every single session, it pays
a context cost every single session, so it earns its place by being short, holding rules and pointers rather
than prose. Anything that is really about one session's work belongs in the state documents, not here.

The contract holds three kinds of thing:

- **What the project is.** One or two sentences that orient a session starting with fresh context.
- **Hard constraints.** The non-negotiables, each stated so the agent can act on it without judgment. Prefer
  rules that are mechanically checkable: "every module states its one job in a docstring" beats "keep modules
  focused," because the first can be verified and the second invites debate. Keep the list in the contract to
  one line per rule so it stays cheap to load every session; the rationale lives in a deeper doc
  ([`templates/HARD_CONSTRAINTS.template.md`](templates/HARD_CONSTRAINTS.template.md)), read only when the rule is in play.

  Each constraint should record the failure it prevents. If you don't, a later session will read the rule as an
  arbitrary preference and drop it the first time it is inconvenient. Recording the incident is the same move as
  the reasoning column on a closed gap: the cost is already paid, so write down what it bought. Several of
  Marker's constraints trace straight back to its closed gaps, so the failure shows up twice, once as the gap
  that closed and once as the rule it left behind.
- **Standard procedures.** The "how we work here" steps a new hire would need told: how to locate code before
  reading it, when to regenerate a derived artifact, what "done" means.

---

## 2. Generated facts, not maintained ones

Some of what the agent needs every session is a **fact about the codebase**, most commonly a map of what the
modules are and what each is for. The instinct is to keep that map by hand in the contract. Don't. A
hand-maintained fact rots the moment the code moves and the map doesn't, and worse, the agent will trust the
stale map over the code.

So the map is generated, never hand-edited ([`scripts/gen_structure.py`](scripts/gen_structure.py)). The agent edits a module's own
docstring, and the map regenerates from it. It is the same split the rotation script makes on the state side:
code does the exact, mechanical work, and a human writes the judgment. On the state side that protects detailed
history from being paraphrased; here it protects a fact from drifting. A generated map has a second benefit too,
in that a module with no description shows up as a blank in the map, which turns "every module states its one
job" from an aspiration into a visible to-do list.

The broader rule is to derive a fact from the source when the agent needs it, rather than asking the agent to
remember it, because a model restating a fact from memory can get it wrong.

---

## 3. Make the rules enforce themselves

A constraint the agent only reads is one it forgets mid-task, three hours into a session, exactly when it is
moving fast. Reading a rule does not enforce it.

So the procedures that can be checked are wired into a skill the agent runs against its own work
([`.claude/skills/guard/`](.claude/skills/guard/)): locate before you read, confirm the write landed, regenerate derived state after a
structural change, run the tests covering what you changed before you call a task done, and stay inside the
context budget. It is the standing-rules counterpart to the handoff skill: handoff keeps the documents clean at
session close, guard keeps the work honest while it happens. The same move is behind both. Don't rely on the
agent, or yourself, remembering to do the disciplined thing; make the disciplined thing the path of least
resistance, so what can be checked mechanically is checked mechanically and the contract's rules are felt, not
just stated.

Enforcement happens at two cadences, because the failures arrive at two cadences. The guard skill is
per-action: it catches a bad read or an unrun gate in the moment. But convention drift accumulates slowly, in
code nobody touched this session, and a per-action check never looks there. So a second skill
([`.claude/skills/architecture-review/`](.claude/skills/architecture-review/)) audits the **whole codebase** against the constraints every few
sessions. It is explicitly not a review of the current diff, because "pre-existing, out of scope" is exactly how
drift survives. The most common finding, a file that has quietly grown a second responsibility, has its own fix
skill ([`.claude/skills/refactor/`](.claude/skills/refactor/)), which decides splits by a cohesion test rather than by line count. It is the
same rules, checked at the two different rates they get broken.

---

## 4. Where the two halves meet

State and rules are separate documents with separate jobs, but they are one system, and they share one
instinct: keep the judgment in the text a human reads, and push the mechanical, must-be-exact work into
scripts. The rotation script moves history verbatim, the structure generator derives the map, and the
enforcement skill runs the checks. None of those is a judgment call, so none should be left to a model under
context pressure. What remains is the part that is genuinely yours to steer: the rules themselves, the reasoning
behind a gap, the next decision. The whole system exists to make sure that part is the only part you have to
spend attention on.
