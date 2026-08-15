# Chapter 2 Project Rubric: Design SmileLine's Architecture

This chapter's project is a from-scratch design task (see `README.md`
for why this shape completes the L1 Guided project arc Chapter 1
started). Grade your own completed `starter.py` against the five
criteria below, each worth up to 4 points (20 points total).

## 1. Request path reasoning (0-4)

- **4:** The chosen request path (sync/async/streaming) fits how a
  SmileLine patient actually experiences waiting — actively texting,
  expecting a fast reply, not a background job — and the justification
  explicitly reasons about that, not just names a path.
- **2:** A defensible path is chosen, but the justification is generic
  ("streaming is usually better") without reasoning about SmileLine's
  actual usage pattern.
- **0:** The path doesn't fit the scenario (e.g., async for a patient
  actively waiting on a reply), or no real justification is given.

## 2. Deterministic/nondeterministic split (0-4)

- **4:** All six subtasks are classified correctly and defensibly —
  price lookup, availability check, reschedule execution, and the
  escalation-flag trigger pushed to deterministic code; the urgency
  judgment and reply phrasing left to the model — with each reason
  showing real understanding of *why*, not just a label.
- **2:** Most (4-5) subtasks are classified correctly, or all six are
  classified but reasons are generic restatements rather than real
  justification.
- **0:** Most classifications are wrong (e.g., treating the urgency
  judgment as deterministic, or the price lookup as the model's job),
  or reasons are missing/placeholder.

## 3. Architecture decision quality (0-4)

- **4:** The architecture decision is defensible for SmileLine's actual
  shape (a bounded, three-question-type workflow), and — critically —
  the justification explicitly explains why RAG, fine-tuning, and an
  agent were each considered and rejected, not just why the chosen
  option works.
- **2:** A defensible architecture is chosen, but the justification
  only argues for the chosen option without engaging the other three.
- **0:** The architecture doesn't fit the scenario (e.g., a full agent
  for a bounded three-question-type feature with no real justification
  for the added autonomy), or no justification is given.

## 4. Failure-mode and reliability thinking (0-4)

- **4:** At least four failure modes are named, each genuinely specific
  to SmileLine (not a copy of the lesson's PortfolioPilot list with
  find-and-replace), each paired with a concrete, real control — not a
  vague "add error handling." At least one failure mode addresses the
  reschedule-without-confirmation risk specific to this scenario's
  real-world stakes (a real appointment getting changed incorrectly).
- **2:** Four failure modes are present, but one or more controls are
  vague or the failure modes are generic rather than SmileLine-specific.
- **0:** Fewer than four failure modes, or most lack a real control.

## 5. Six-layer stack completeness (0-4)

- **4:** All six stack layers have a real, specific design answer for
  SmileLine — not a restatement of the layer's definition — and
  collectively they reflect the earlier parts of the design (e.g., the
  Observability answer references the actual failure modes named in
  Part 4, the Deployment answer proposes a real staged-rollout plan
  across the 12 offices rather than "deploy carefully").
- **2:** All six layers have some answer, but several are generic and
  don't connect back to SmileLine's specific design choices.
- **0:** One or more layers are missing or contain only a placeholder.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing design for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (all fields present and well above minimum length, six subtasks
classified, four real failure modes, all six stack layers answered).
On the four judgment criteria: the streaming request-path choice is
justified against SmileLine's actual usage pattern, not asserted
(criterion 1); all six subtasks are classified with mechanism-specific
reasons, correctly separating the urgency judgment and reply phrasing
(nondeterministic) from price lookup, availability, reschedule
execution, and the escalation trigger (deterministic) (criterion 2);
the architecture justification explicitly addresses why RAG (no large
changing document corpus), fine-tuning (no stable-format or high-volume
need), and a full agent (unjustified extra risk for a
healthcare-adjacent, real-appointment-changing feature) were each
rejected (criterion 3); four SmileLine-specific failure modes are
named, each with a concrete first control, including the
reschedule-without-confirmation risk specific to this scenario
(criterion 4); and all six stack layers give SmileLine-specific
answers that reference the earlier parts of the design, including an
Observability monitor directly modeled on this chapter's own
wrong-number incident (criterion 5) — a full 20/20 reference design.
