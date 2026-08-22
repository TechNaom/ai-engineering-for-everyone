# Chapter 13 Practice Bank: Capstone: Architecting and Shipping a Production LLM System

Eight short, independent scenarios, each its own fictional system — none of
them Ombervale Freight & Logistics/QueueNote/StatusLine (the lesson) or
Larchgate Payments Network/DisputeNote/FraudReview (the exercises) again.
Each scenario is a few sentences and one composition judgment call. The
point isn't depth on one system — it's speed and accuracy across many
different systems, the way a real architecture-review meeting actually
feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Milbrandt Genomics Labs** — evaluation-depth judgment: an internal,
   single-step, always-human-reviewed lab report summarizer.
2. **Copperlark Home Energy Cooperative (judgment)** — user_facing
   classification: a reply a rep reads verbatim to a customer, unedited.
3. **Vesperfield Talent Recruiting** — reversibility classification: an
   instant, unreviewed auto-rejection.
4. **Thrumley Regional Utilities Commission (judgment)** — multi_step
   classification: a two-step permit clause-extraction-then-drafting tool.
5. **Kestwick Agricultural Exchange (judgment)** — observability-depth
   judgment: an internal, single-step, but high-traffic pricing tool,
   testing the widest-OR rule.
6. **Pellucid Cloud Storage (production-gear)** — full composition
   arithmetic against a real profile.
7. **Nordkeep Fisheries Cooperative (production-gear)** — traffic-tier
   arithmetic against a real daily volume.
8. **Ashenvale Home Warranty (production-gear)** — put four steps of this
   chapter's composition method back into the correct order.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.
