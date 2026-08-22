# Chapter 13 Exercises: Capstone: Architecting and Shipping a Production LLM System

These exercises use a second scenario, deliberately different from the
lesson's Ombervale Freight & Logistics/QueueNote/StatusLine hook:
**Larchgate Payments Network**, a fictional card-payments processor. Two of
its teams each want an LLM feature: "DisputeNote" drafts the explanation
letter sent directly to a cardholder after their transaction dispute is
decided, using case data a human reviewer already assembled; "FraudReview"
is a small internal tool three fraud analysts use to re-run a
suspicious-pattern query while actively investigating a single case.
Applying the composition method to two fresh systems, from scratch, is the
point. Recalling the lesson's QueueNote/StatusLine answers by heart won't
get you through these.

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

1. **Multi-step classification judgment** — decide whether four features
   chain more than one LLM call/tool step.
2. **User-facing classification judgment** — decide whether four features
   are consumed directly by an external end user with no human review.
3. **Reversibility classification judgment** — decide whether four bad
   outputs are "instant" or "slow" to undo once acted on.
4. **(Production-gear) DisputeNote composition** — use
   `compose_production_methods()` against DisputeNote's real profile.
5. **(Production-gear) FraudReview composition** — use
   `compose_production_methods()` against FraudReview's real profile.
6. **(Production-gear) Traffic-tier arithmetic** — use `classify_traffic()`
   against three of Larchgate's real daily-volume numbers.
7. **(Production-gear) Full-depth rows arithmetic** — use
   `depths_requiring_full()` against DisputeNote's own computed depths.
8. **(Production-gear) Method ordering** — put four steps of this
   chapter's composition method back into the correct order.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run.
