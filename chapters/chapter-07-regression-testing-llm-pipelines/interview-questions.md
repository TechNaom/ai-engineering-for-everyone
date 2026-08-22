# Chapter 7 Interview Questions: Regression Testing LLM Pipelines

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) Harrowgate's ReleaseNote gate reported PASS because the summary field's judge score (71/100) cleared its 60/100 floor. Was that the right call?

**Strong answer:** No — the floor check was doing exactly what it was
built to do, and it still missed a real problem. The field's true
baseline, from the week before, was 88/100. A drop to 71 is a
17-point regression from that baseline, even though it comfortably
clears an old, fixed floor. "Passes the floor" and "didn't get worse"
are two different, both-true-or-false facts, and a floor-only check can
only ever answer the first one.

**Red flag:** Treats "it passed the threshold" as proof nothing
regressed, without asking what the threshold was actually measuring
against.

**Follow-up:** "What's the smallest change to this gate that would have
caught the regression?"

**What this proves:** Understands the precise definition of a
regression (a drop from the last known-good baseline) as distinct from
an absolute quality floor.

---

### 2. (Beginner) Why shouldn't a regression gate use the same single threshold for every field a pipeline produces?

**Strong answer:** Because the fields aren't alike. A deterministic
field (exact match, enum membership) has zero acceptable ambiguity —
any drop from baseline is a real defect. A judge-scored free-text field
has real, expected case-to-case noise even when nothing is actually
wrong. One shared number either lets real regressions in the strict
field slip through, or makes the noisy field trigger false alarms
constantly. Each field needs its own threshold, sized to what that
field actually is.

**Red flag:** Proposes "just pick a stricter global number" instead of
recognizing that the fields need fundamentally different threshold
types, not just different values of the same type.

**Follow-up:** "How would you decide what the tolerance band should be
for a judge-scored field specifically?"

**What this proves:** Grasps that threshold design is a per-field
engineering decision, not a single tunable constant.

---

### 3. (Intermediate) What's the difference between an absolute threshold and a relative regression threshold, and when is each the right tool?

**Strong answer:** An absolute threshold blocks when a metric falls
below a fixed floor, regardless of prior performance — right for hard,
non-negotiable minimums like safety or compliance fields, or an
exact-match field where any score below a fixed line is unacceptable.
A relative regression threshold blocks when a metric drops too far
compared to its own baseline — right for catching "this got
meaningfully worse" even while the score stays comfortably above any
fixed floor. A mature gate uses both, for different fields, for
different reasons — not one or the other everywhere.

**Red flag:** Treats the two as interchangeable, or picks only one and
applies it universally.

**Follow-up:** "Harrowgate had only the absolute kind. What's the
minimum addition needed to also catch relative regressions?"

**What this proves:** Can name and correctly apply two distinct
threshold types rather than treating "set a threshold" as one
undifferentiated design choice.

---

### 4. (Intermediate) A candidate change improves the harness's aggregate score. Should it automatically pass the gate?

**Strong answer:** Not necessarily — an aggregate score can improve
while one release-critical field or cohort underneath it regresses
badly. A candidate can genuinely get better overall and still deserve
to be blocked if a specific field that matters crosses its own
threshold. The gate decision should be made per-field (or per-cohort),
with any one release-critical regression capable of blocking the merge
regardless of what the aggregate shows.

**Red flag:** Treats "the average went up" as sufficient justification
to merge without checking individual fields or cohorts.

**Follow-up:** "How would you decide which fields or cohorts are
'release-critical' enough to block on individually?"

**What this proves:** Understands that an aggregate metric can mask a
real, meaningful regression in a specific slice of the system.

---

### 5. (Senior) Design the decision logic for a gate that has to handle both deterministic and judge-scored fields. Walk through your approach.

**Strong answer:** Start from the fact that a deterministic score and a
judge score carry different certainty. A deterministic field's
regression is unambiguous — exact match either held or it didn't — so
any drop can block the merge automatically with no further check
needed. A judge field's regression is real signal but not proof on its
own; factor in the judge's own reported confidence. High-confidence
judge regression: treat like a deterministic one, block. Low-confidence
judge regression: too uncertain to auto-decide either direction, so
route it to a human-review policy instead of guessing. The gate needs
three outcomes — block, pass, and escalate — not just two.

**Red flag:** Designs a binary pass/fail gate that forces every judge
regression into an automatic block or an automatic pass, with no
uncertainty-aware middle path.

**Follow-up:** "What happens to your gate's throughput if judge
confidence is low on a large fraction of changes? What would you
change?"

**What this proves:** Can design confidence-aware decision logic rather
than flattening every score type into the same binary treatment.

---

### 6. (Senior) How should a regression gate's stored baseline be maintained over time?

**Strong answer:** The baseline updates only when a candidate is
actually accepted — either by passing the gate outright, or by a human
explicitly approving it after an escalation. It should never update
automatically just because a new run happened, and a blocked or
rejected candidate must never become the new baseline no matter how
many times it's re-run. Otherwise a regression could effectively "fix
itself" by becoming the new normal purely through repetition, which
defeats the entire purpose of comparing against a known-good reference.

**Red flag:** Suggests the baseline should simply be "the most recent
run" or refresh on a fixed schedule regardless of whether that run was
actually accepted.

**Follow-up:** "A candidate gets blocked, is fixed, and then passes on
the second attempt. Walk through exactly what happens to the baseline
at each step."

**What this proves:** Understands that a baseline is only meaningful if
it's a deliberately curated reference, not just whatever ran last.

---

### 7. (Architect) You're rolling out this regression-gate pattern across an organization where several teams already have Chapter 5-style harnesses and Chapter 6-style judges. What do you require?

**Strong answer:** Require every team to store an immutable, versioned
baseline per golden set, updated only on acceptance. Require per-field
thresholds — zero tolerance for deterministic fields, a tolerance band
sized to each judge field's own measured variance, not one shared
number. Require the gate to be a required check that blocks the merge
itself, not an advisory dashboard someone might check later. Require
judge-scored regressions to carry the judge's confidence signal into
the gate decision, with low-confidence regressions routed to the
existing Chapter 6 human-review policy rather than a new, separate
escalation path. Require the gate to evaluate release-critical fields
individually, not just an aggregate score. This turns "we added
CI for our prompts" from a slogan into an auditable, enforced practice.

**Red flag:** Treats "run the eval suite in CI" as sufficient on its
own, without requiring baseline versioning, per-field thresholds, or a
defined path for uncertain cases.

**Follow-up:** "How would you audit, org-wide, whether a team's gate is
actually blocking merges, versus just reporting scores nobody reads?"

**What this proves:** Architect-level judgment — converts a regression
gate from a nice-to-have script into required, governed infrastructure
consistent across teams.

---

### 8. (Architect) A team argues that since their regression gate has never blocked a merge in six months, it's providing no value and should be removed. How do you respond?

**Strong answer:** A gate that never fires isn't necessarily useless —
it could mean the team's changes have genuinely been regression-free,
which is itself a meaningful signal if the gate is correctly wired
(real per-field thresholds, a real baseline, actually blocking rather
than just logging). Before concluding the gate adds nothing, verify it
would actually catch a real regression: deliberately introduce a known
regression in a test branch and confirm the gate fires. If it does fire
correctly, its silence in production is a track record, not evidence of
uselessness — removing it removes the only mechanism standing between
the next Harrowgate-style incident and production. If it doesn't fire
on a deliberately introduced regression, that's a real finding, but the
fix is repairing the gate's thresholds or baseline hygiene, not
deleting the check entirely.

**Red flag:** Agrees to remove the gate based on its historical silence
alone, without first verifying it actually works by testing it against
a known regression.

**Follow-up:** "What would you check first if the gate had blocked
zero merges in six months — the gate's logic, or the team's actual
change history?"

**What this proves:** Distinguishes between "this control has never
fired" and "this control doesn't work," and knows how to test the
difference rather than assuming either conclusion.

---

## Strategy Tips

- Ground every answer in the specific mechanism this chapter teaches
  (baseline versus floor, per-field thresholds, confidence-aware gate
  decisions, baseline-update hygiene), not just the phrase "we use CI
  for our prompts" — interviewers probe past that phrase to "what
  exactly does the gate compare, and what happens when it's unsure?"
- For senior/architect questions, always name a concrete mechanism (an
  immutable baseline, a specific threshold type, a confidence-routed
  escalation) rather than an abstract claim that "regression testing is
  important."
- If you're new to engineering interviews: it's fine to think out loud
  by naming which of this chapter's eight method steps a question is
  really asking about first, then reasoning from there.
