# Chapter 6 Exercises: LLM-as-Judge and Human-in-the-Loop Evaluation

These exercises use a second scenario, deliberately different from the
lesson's Cascadeworks Software/TicketRecap hook: **Alderbrook Restaurant
Group**, a fictional multi-location restaurant company. Its internal
tool "ReviewSense" reads a public online review and drafts a response
for a manager to approve and post. Applying the chapter's discipline to
a fresh system, from scratch, is the point. Recalling the lesson's
TicketRecap answers by heart won't get you through these.

## How to run

You'll need Python 3 installed. Check with:

```bash
python3 --version
```

Then run the starter file:

```bash
python3 starter.py
```

It prints a score report. Fill in each `# TODO`, re-run, and watch your
score climb toward the total.

## The eight tasks

1. **Scoring-method classification** — classify four checks as
   deterministic or non-deterministic per this chapter's scoring rule.
2. **Bias identification** — classify four judge behaviors as
   self-preference, position, verbosity, or drift.
3. **Rubric quality audit** — classify four rubric descriptions as
   anchored (named, concrete levels) or vague (no fixed reference).
4. **(Production-gear) Judge calibration arithmetic** — compute the
   agreement rate between a judge's scores and real human labels.
5. **(Production-gear) Trust-bar decision** — decide whether a
   calibrated judge clears the stated trust bar for unsupervised
   production use.
6. **(Production-gear) Human-review sampling arithmetic** — compute the
   total number of cases a human reviews in a typical week, combining
   priority sampling and a baseline random sample.
7. **(Production-gear) Escalation trigger classification** — decide
   which of five case attributes should, on their own, trigger
   mandatory human review.
8. **(Production-gear) Method ordering** — put four steps of this
   chapter's judge-and-human-loop build method back into the correct
   order.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total (21/21) when run.
