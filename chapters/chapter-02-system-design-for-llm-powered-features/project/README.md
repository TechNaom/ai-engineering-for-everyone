# Chapter 2 Project (L1 Guided, part 2 of 2): Design SmileLine's Architecture

This project completes the course's **L1 Guided** project (per the
curriculum map's project ladder: "Diagnose a given LLM feature's stack
gaps and design a fix plan," ships after Chapter 2). Chapter 1's
project had you **diagnose** an existing system, BillBuddy, fact by
fact, using the six-layer stack. This project has you **design a fix
plan** for a brand-new feature from a one-sentence business
requirement — the second half of the same skill arc, and the piece that
was genuinely deferred to here rather than duplicated.

## The task

Amberlea Dental Group, a fictional 12-office dental practice, wants a
texting assistant ("SmileLine") patients can message about a symptom's
urgency, a procedure's approximate cost, or a reschedule request, all
in one running conversation, with fast replies, launching across all 12
offices within the quarter. Nobody has designed it yet. Using Chapter
2's method end to end, `starter.py` has you produce:

1. **Request path decision** — sync, async, or streaming, with
   justification.
2. **Deterministic vs. nondeterministic classification** for six named
   subtasks, each with a real reason.
3. **Architecture decision** — prompt, RAG, fine-tune, or agent — with a
   justification that explicitly explains why the other three don't
   fit, not just why the chosen one does.
4. **At least four failure modes**, each with a specific first control.
5. **A real, specific design answer for all six of Chapter 1's stack
   layers**, applied to SmileLine.

## Why this project, not something more open-ended

This mirrors exactly what Chapter 2's own lesson did for Thornwell
Brokerage's PortfolioPilot — you're now doing the same design method
yourself, on a fresh requirement, in a different domain (healthcare-
adjacent scheduling and triage instead of financial Q&A), without the
lesson doing it for you first. Design, not just diagnosis, is the
skill this project adds — Chapter 1's project proved you could name
what's missing in an existing system; this one proves you can build a
sound design from a blank page.

## How to run it

```bash
python3 starter.py
```

This project is intentionally open-ended (there's more than one
defensible design for several of these questions), so the script runs
a **structural self-check**: is every required field present, is every
subtask classified with a real reason, is the architecture
justification substantive and does it address the rejected options,
are there at least four real failure modes with real controls, and are
all six stack layers answered with something specific. It does not
grade whether your specific design choices match the reference
solution's.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full design against `solution.py` — not to match its
   exact wording, but to check whether your reasoning is comparably
   concrete, whether your architecture justification actually engages
   with why the other three options don't fit, and whether your
   failure modes are genuinely specific to SmileLine (not generic
   "the API could fail" restatements).
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the requirement, your design template, and the
  self-check.
- `solution.py` — one complete, valid reference design.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file,
  for browser reading).
