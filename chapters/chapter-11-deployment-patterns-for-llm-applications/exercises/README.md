# Chapter 11 Exercises: Deployment Patterns for LLM Applications

These exercises use a second scenario, deliberately different from the
lesson's Hartwell Sports Media/RecapCast hook: **Cobblestone Grocers**, a
fictional regional grocery chain. Its tool "AisleAssist" drafts weekly
promo shelf-tag copy and short in-app deal descriptions from a
merchandising feed. Engineering is retrofitting AisleAssist's deploy
process with real shadow, canary, rollback, and config-vs-code
discipline after a near-miss where a promo-copy change almost shipped to
every store at once with no observation window at all. Applying the
chapter's deployment discipline to a fresh system, from scratch, is the
point. Recalling the lesson's RecapCast answers by heart won't get you
through these.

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

1. **Deployment-stage judgment** — decide whether four AisleAssist
   scenarios call for shadow, canary, or full rollout next.
2. **Promotion/rollback decision judgment** — decide promote, hold, or
   rollback for four canary scenarios.
3. **Rollback-restorability judgment** — decide whether four scenarios'
   state is cleanly restorable by a revert alone.
4. **(Production-gear) Canary decision arithmetic** — use
   `canary_decision()` against AisleAssist's real canary numbers.
5. **(Production-gear) Rollback trigger via function** — use
   `rollback_should_trigger()` against a real latency-regression signal.
6. **(Production-gear) Config-vs-code classification via function** — use
   `is_config_deployable()` against a real change kind.
7. **(Production-gear) Canary slice-size arithmetic** — use
   `canary_slice_size()` to compute a real traffic count for a
   percentage slice.
8. **(Production-gear) Method ordering** — put four steps of this
   chapter's deployment-pattern method back into the correct order.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run.
