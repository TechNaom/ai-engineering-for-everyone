# Chapter 8 Project Rubric: Diagnose and Fix PanelBrief's Cost Problem

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the
full scenario.

## 1. Caching-plan design quality (0-4)

- **4:** All 3 components have the correct `caching_type`
  (`clinical_glossary_prefix` `exact_match`; `patient_lab_values` and
  `result_explanation_text` both `no_cache`), and each `reasoning` names
  the actual mechanism (identical-every-time versus unique-per-request
  versus dangerous-if-a-wrong-cached-answer-is-served) rather than a
  restatement of the label ("this one needs no_cache because it's
  unique").
- **2:** All 3 caching types are correct, but one or more reasoning
  fields are generic rather than naming the specific mechanism.
- **0:** A caching type is incorrect, or a reasoning field is
  missing/placeholder.

## 2. Cost computation and finding (0-4)

- **4:** `cost_no_cache` and `cost_with_cache` are both correctly computed
  ($0.004675 and $0.00265 respectively); `cost_finding` correctly states
  both numbers, names the roughly 43% reduction, and correctly attributes
  it to the glossary portion moving to the cache-read rate while the
  patient-values portion stays uncached.
- **2:** Both numbers are computed correctly, but the finding doesn't name
  the specific figures or the mechanism behind the savings.
- **0:** Either cost figure is computed incorrectly, or the finding is a
  placeholder.

## 3. Routing decision accuracy (0-4)

- **4:** `routing_decision` is correctly `"large-model"` — the request's
  `legal_or_medical` category triggers escalation under this chapter's
  policy regardless of the classifier's 0.91 confidence.
- **2:** A decision is provided but doesn't correctly apply the
  category-based escalation rule (e.g., routes to the cheap model based on
  confidence alone, ignoring the category).
- **0:** `routing_decision` is missing or clearly wrong.

## 4. Routing-investment judgment (0-4)

- **4:** `should_build_router` is correctly `False`, and
  `router_investment_reasoning` correctly explains that PanelBrief's
  traffic is effectively 100% `legal_or_medical`, so a classifier would
  reproduce a decision a fixed rule already makes for free — the real fix
  for this workload is caching and token discipline, not routing.
- **2:** The `False` value is correct, but the reasoning doesn't connect
  it to the actual traffic-mix argument (e.g., a generic "routing is
  risky" statement instead of naming that this specific workload has no
  simple-task volume to route away from the expensive model).
- **0:** `should_build_router` is `True`, missing the central honest point
  of this chapter's routing section: routing only helps when a workload
  actually has a mix of easy and hard tasks.

## 5. Incident classification accuracy (0-4)

- **4:** All 4 incidents are correctly classified — incident_1 as
  `cache_correctly_applied` (exact-match caching cut cost safely),
  incident_2 as `routing_correctly_skipped` (the team correctly resisted
  routing a safety-sensitive category to a cheaper model), incident_3 as
  `semantic_cache_misuse` (a loose threshold served a dangerously wrong
  cached answer), and incident_4 as `token_waste_unaddressed` (unmeasured,
  unfixed waste going on for months — this chapter's central failure
  shape, from the lesson's own Kettleford hook).
- **2:** Three of four incidents are correctly classified.
- **0:** Two or more incidents are misclassified.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (10/10 — all 3 caching types correct with real reasoning, both
cost figures correct, the routing decision correctly `"large-model"`, the
routing-investment judgment correctly `False`, and all 4 incidents
correctly classified). On the five judgment criteria: the caching
reasoning for each component names the actual identical-versus-unique-
versus-dangerous mechanism rather than restating the label (criterion 1);
the cost finding states both exact dollar figures, the percentage
reduction, and correctly attributes the savings to the cached glossary
portion (criterion 2); the routing decision correctly applies the
category-based escalation rule ahead of the confidence check (criterion
3); the routing-investment reasoning correctly ties `False` to
PanelBrief's specific 100%-medical traffic mix rather than a generic
routing-is-risky claim (criterion 4); and all 4 incidents are classified
against the objective facts in their descriptions, including correctly
naming incident_4 as the same unaddressed-token-waste shape the lesson's
own Kettleford hook demonstrated (criterion 5) — a full 20/20 reference
response.
