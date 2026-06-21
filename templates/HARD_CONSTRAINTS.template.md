# <PROJECT>: Hard Constraints

<!-- The deep version of the hard-constraints list in the agent contract (AGENTS.md / CLAUDE.md). The contract
     states each rule in one line so it's cheap to load every session; this file carries the rationale that
     doesn't need to load every session but must exist somewhere. The agent reads a rule here only when it's
     about to do the thing the rule governs, or when it's tempted to "simplify" the rule away.

     The spine of each entry is the FAILURE that birthed the rule. A constraint with no recorded failure is a
     preference, and preferences get optimized away by the next session that finds them inconvenient. Recording
     the incident is what makes the rule stick. It's the same move as the reasoning column on a closed gap:
     the cost is already paid, so write down what it bought. -->

> Each rule below is also stated in one line in the agent contract. This file is where the *why* lives. Before
> relaxing or removing any rule, read the failure that motivated it; if you can't, the rule may indeed be a
> preference, but find that out on purpose, not by accident.

---

## <Rule 1: short imperative name>

**The rule.** <State it so the agent can act on it without judgment. Mechanically checkable beats aspirational.>

**The failure it prevents.** <What went wrong that made this a rule. The concrete incident, not a hypothetical.
This is the load-bearing part: it's what stops a future session from deciding the rule is needless ceremony.>

**How it's checked.** <The mechanical check, if there is one: a test, a generated artifact that surfaces
violations, a step in the guard skill. If it can't be checked mechanically, say so; that's a known soft spot.>

---

## <Rule 2: ...>

**The rule.** <...>

**The failure it prevents.** <...>

**How it's checked.** <...>

---

<!-- Add a rule the day a failure teaches you one, with the incident written down while it's fresh. Don't seed
     this file with hypothetical rules; an unmotivated constraint is noise the agent has to load forever. -->
