# Chapter 11 Project: Design Vellcross Pharmacy Network's Deployment Plan for RefillNote

This project applies this chapter's deployment-pattern method end to end,
on one concrete system you haven't seen before: real stage-selection
design across three genuinely different components, a real canary
decision computed from real numbers, a real rollback-restorability
check, an honest judgment call about when full staging is *not* worth
the engineering time, and incident classification.

## The scenario

Vellcross Pharmacy Network is a fictional regional pharmacy chain. Its
tool "RefillNote" drafts real-time chat responses for patients asking
about refill status and drug-interaction questions, and separately
summarizes drug-interaction flags for a pharmacist to review before
acting. RefillNote has three components with genuinely different
deployment needs: a real-time patient-facing chat widget serving a
brand-new phrasing approach that has never run against real traffic; a
pharmacist-facing flag summary reusing an already-proven phrasing
pattern, reviewed by a licensed pharmacist before any patient is
affected; and a single-character, already-reviewed, non-behavioral typo
fix in a static disclaimer footer.

## The task

Using `starter.py`, produce:

1. **Deployment-stage design plan** — choose a stage
   (`shadow_then_canary`, `canary_only`, or `full_rollout_direct`) for
   each of RefillNote's three components, with real reasoning naming
   what makes each component the kind of component it is.
2. **Canary computation** — use the chapter's `canary_decision()` to
   compute the real promote/hold/rollback outcome for the patient chat
   widget's canary, and write a finding explaining which real signal(s)
   drove that outcome.
3. **Rollback-restorability check** — use `rollback_restorability()`
   against the patient chat widget's real fixture (structural routing
   state bundled into the same config surface as a simple value, with no
   versioned history to revert to) to determine whether its deploy state
   is cleanly restorable.
4. **Staging-investment judgment** — decide whether running the trivial
   disclaimer-footer typo fix through the same shadow-then-canary
   staging as the patient chat widget is actually a good use of
   engineering time, with real reasoning.
5. **Incident classification** — classify four of RefillNote's real
   incidents as a shadow run correctly catching a break, a canary
   correctly limiting exposure, a rollback gap from bundled config (this
   chapter's central failure shape, from the lesson's own RecapCast
   hook), or output that had already reached a patient and couldn't be
   corrected after the fact.

## Why this project, not something more open-ended

This is the Chapter 11-specific version of the same shape Chapters
5-10's projects used: not "build a full deployment pipeline" (that's
the kind of system a real platform team assembles with real tooling),
but "apply this chapter's stage-selection, canary-decision, rollback-
restorability, and honest-scoping disciplines, correctly, to a system
the lesson never showed you the answer for" — including the harder
judgment call of recognizing when full staging's core value (observing
a real behavior change before full exposure) genuinely doesn't apply,
because a specific change has no new behavior at all.

## How to run it

```bash
python3 starter.py
```

Part 1's reasoning fields and Part 4's judgment are open-ended (there's
more than one defensible way to phrase them), so the script runs a
**structural self-check**: are all 3 stage types present with real
reasoning, are they the objectively correct type for each component, is
the canary outcome correctly computed, is the finding a real note and
not a placeholder, is the rollback-restorability check correctly
computed, is the staging-investment judgment the objectively correct
call for this specific component, and are all 4 incidents correctly
classified. It does not grade whether your reasoning prose matches the
reference solution's exact wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — not to match its
   exact wording, but to check whether your stage-selection reasoning
   names the actual mechanism (never-tested-behavior-plus-direct-
   exposure versus already-proven-pattern-plus-human-review versus
   zero-new-behavior), and whether your staging-investment judgment
   correctly connects `False` to the fact that this component genuinely
   has no new behavior for staging to observe.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the structural
  self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file, for
  browser reading).
