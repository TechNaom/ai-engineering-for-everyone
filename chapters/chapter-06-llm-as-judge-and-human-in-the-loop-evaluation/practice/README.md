# Chapter 6 Practice Bank: LLM-as-Judge and Human-in-the-Loop Evaluation

Eight short, independent scenarios, each its own fictional system —
none of them Cascadeworks Software/TicketRecap (the lesson) or
Alderbrook Restaurant Group/ReviewSense (the exercises) again. Each
scenario is a few sentences and one judgment call about this chapter's
discipline. The point isn't depth on one system (that's what the
exercises did) — it's speed and accuracy across many different systems,
the way a real judge-and-human-loop review actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Millbrook Public Library** — scoring-method classification: should
   a free-text chat-summary "reads naturally" check be scored
   deterministically or with a judge?
2. **Sunderland Youth Soccer League** — bias identification: a judge
   built on the same model family as the generator rates the
   generator's own drafts higher.
3. **Foxglove Botanical Gardens** — bias identification: a judge's
   pairwise verdict depends on which candidate it saw first.
4. **Emberton Radio Network** — bias identification: a judge favors a
   longer, ramblier reply over a shorter, equally good one.
5. **Woodmere Senior Living** — bias identification: a judge's
   agreement with human reviewers has fallen over time with no code
   changes.
6. **Quarrytown Auto Auction (judgment)** — is a 90%-agreement
   calibration from six months ago sufficient reason to remove all
   human review permanently?
7. **Gantry Freight Brokers (production-gear)** — human-review sampling
   arithmetic across a 1,200-case weekly volume.
8. **Blythedale Museum of Natural History (production-gear)** — put
   four steps of this chapter's judge-and-human-loop method back into
   the correct order.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
