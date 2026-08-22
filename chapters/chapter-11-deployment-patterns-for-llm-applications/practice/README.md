# Chapter 11 Practice Bank: Deployment Patterns for LLM Applications

Eight short, independent scenarios, each its own fictional system — none of
them Hartwell Sports Media/RecapCast (the lesson) or Cobblestone
Grocers/AisleAssist (the exercises) again. Each scenario is a few
sentences and one judgment call about this chapter's deployment-pattern
discipline. The point isn't depth on one system (that's what the
exercises did) — it's speed and accuracy across many different systems,
the way triaging a real deployment decision actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Widmore Freight Exchange** — shadow-vs-canary classification: a
   brand-new prompt with no real-traffic history at all.
2. **Applecross Dental Group (judgment)** — a canary's error rate sits
   exactly at, not over, the rollback ceiling: promote, hold, or
   rollback?
3. **Fintry Credit Union** — rollback-restorability classification: an
   isolated model-version pointer change.
4. **Duskgrove Regional Airport Authority** — config-vs-code
   classification: a brand-new dispatcher method.
5. **Rutherglen Water Authority (judgment)** — is skipping the canary
   stage ever defensible for a genuinely urgent, narrowly-scoped fix?
6. **Kellbrook Public Library (production-gear)** — canary-decision
   arithmetic at a clean, in-bounds sample.
7. **Winterholt Senior Living (production-gear)** — rollback-trigger
   arithmetic at exactly the threshold.
8. **Norwynn Auto Auction (production-gear)** — put four steps of this
   chapter's deployment-pattern method back into the correct order.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
