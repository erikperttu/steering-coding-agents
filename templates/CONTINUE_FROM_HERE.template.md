# <PROJECT>: Handoff Document

_Pointers: build/run commands in `README.md`. Full session-by-session history in `SESSION_HISTORY.md`.
Backlog in `ARCHITECTURE_GAPS.md`._

> **⛔ READ FIRST: what this file is for.** This is a forward-looking worklist: the terse current state plus
> what to do next. It is NOT a historical record, so do not write "what we did this session" here. Narrative
> of past work lives in `SESSION_HISTORY.md`, and closed-backlog detail lives in
> `ARCHITECTURE_GAPS_CLOSED.md`. At session close, fold the "what we did" into those and leave here only what
> the next session must act on.
>
> **Mechanical rule, apply to EVERY current-state bullet before saving:** if a bullet contains a session
> marker (`S###`, a date, a run id) or a closure verb (closed, done, landed, fixed, added), it is a changelog
> entry. Delete it, or rewrite it as the present-tense fact. A bullet that only makes sense as "what changed"
> does not belong here at all.

_Last updated: Session <N> close (<DATE>). <One-line headline of where things stand and what's next.>_

---

## Current state

<!-- Present-tense facts about where the project stands NOW. Each bullet describes a live condition, never
     a change. If you can't phrase it without a past-tense verb or a session number, it belongs in
     SESSION_HISTORY.md instead. -->

- **<Subsystem>:** <present-tense statement of how it currently works or what's currently true>.
- **<Subsystem>:** <present-tense statement>.
- **<Known live constraint>:** <a fact the next session must keep in mind, stated as a standing condition>.

---

## Next-session priority

<!-- The actual worklist. Ordered. Each item is an action the next session can pick up cold. -->

### 1. START HERE: <the single most important next thing>
<What to do, enough context to start cold, and where the relevant design or notes live.>

### 2. <next item>
<...>

### 3. <next item>
<...>

---

## Watch / deferred

<!-- Things that are real but not actionable yet, each with the trigger that makes it actionable. -->

- **<item>:** not actionable until <trigger condition>.
