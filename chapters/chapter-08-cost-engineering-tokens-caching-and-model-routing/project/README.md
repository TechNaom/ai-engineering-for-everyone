# Chapter 8 Project: Diagnose and Fix PanelBrief's Cost Problem

This project applies this chapter's cost-engineering method end to end, on
one concrete system you haven't seen before: real token-waste diagnosis,
real cost arithmetic against live-fetched pricing, a routing decision, an
honest judgment call about when routing actually helps, and incident
classification.

## The scenario

Quorum Health Diagnostics Network is a fictional diagnostics-lab operator.
Its patient-facing tool "PanelBrief" reads a completed lab panel and drafts
a plain-language explanation of the results, then answers follow-up
questions in a chat thread. Every request includes a 900-token clinical
glossary (marker definitions, plain-language safety disclaimers) that
never changes and is currently resent, uncached, on every single message,
plus a roughly 250-token block of this specific patient's actual lab
values, which is genuinely unique to that patient and that request. Output
runs about 180 tokens per turn. Finance has flagged a cost increase; the
team has never measured a per-request cost before now.

## The task

Using `starter.py`, produce:

1. **Caching-plan design** — choose a caching approach (`exact_match` or
   `no_cache`) for each of PanelBrief's three request components, with real
   reasoning naming what makes each component the kind of component it is.
2. **Cost computation** — use the chapter's `request_cost()` and
   `request_cost_with_cache()` to compute PanelBrief's real per-request
   cost with and without caching the glossary prefix, and write a finding
   explaining what the numbers show.
3. **Routing decision** — use the chapter's `route_request()` against a
   real incoming request's task features to determine the correct routing
   outcome.
4. **Routing-investment judgment** — decide whether building a
   classifier-based router is actually a good use of engineering time for
   PanelBrief's specific traffic mix, with real reasoning.
5. **Incident classification** — classify four of PanelBrief's real
   incidents as correctly-cached, correctly-skipped-routing, a semantic-
   cache misuse, or unaddressed token waste (this chapter's central
   failure shape, from the lesson's own Kettleford hook).

## Why this project, not something more open-ended

This is the Chapter 8-specific version of the same shape Chapters 5-7's
projects used: not "build a production cost-monitoring pipeline" (that's
the kind of system a real engineering team assembles with real tooling),
but "apply this chapter's token-waste diagnosis, caching-plan design,
cost-computation, and routing disciplines, correctly, to a system the
lesson never showed you the answer for" — including the harder judgment
call of recognizing when routing *doesn't* actually help, because a
workload's traffic genuinely all needs the stronger model.

## How to run it

```bash
python3 starter.py
```

Part 1's reasoning fields and Part 4's judgment are open-ended (there's
more than one defensible way to phrase them), so the script runs a
**structural self-check**: are all 3 caching types present with real
reasoning, are they the objectively correct type for each component, is
the cost computation correct, is the finding a real note and not a
placeholder, is the routing decision correctly computed, is the
routing-investment judgment the objectively correct call for this specific
traffic mix, and are all 4 incidents correctly classified. It does not
grade whether your reasoning prose matches the reference solution's exact
wording.

## How to check your work for real

1. Run the structural self-check above until it passes.
2. Compare your full response against `solution.py` — not to match its
   exact wording, but to check whether your caching reasoning names the
   actual mechanism (identical-every-time versus unique-per-request versus
   dangerous-if-wrong), and whether your cost finding correctly connects
   the numbers to the caching discount that produced them.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, your response template, and the structural
  self-check.
- `solution.py` — one complete, valid reference response.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file, for
  browser reading).
