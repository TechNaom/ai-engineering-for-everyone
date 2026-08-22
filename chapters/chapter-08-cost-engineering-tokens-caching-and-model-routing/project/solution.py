"""
Chapter 8 Project: Diagnose and Fix PanelBrief's Cost Problem
-- REFERENCE SOLUTION

See README.md for the full scenario. Fill in every TODO below, then run:

    python3 starter.py

to see a structural self-check. This checks completeness and the facts
about PanelBrief's fixture data and incident history that have one
objectively correct answer (the same way Chapter 7's project checked its
regression arithmetic and incident classifications) -- it does not grade
the open-ended reasoning prose in Parts 1 and 4. Compare your full response
against solution.py, then self-grade against RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Part 1 -- Caching-plan design. PanelBrief's request has three components.
# For each, choose a caching_type ("exact_match" or "no_cache") and give a
# real reason (20+ characters) naming what makes that component the kind
# of component it is.
# ---------------------------------------------------------------------------
PANELBRIEF_COMPONENTS = {
    "clinical_glossary_prefix": "A 900-token block of marker definitions and safety disclaimers, byte-for-byte identical on every single request.",
    "patient_lab_values": "A roughly 250-token block of this specific patient's actual lab results -- genuinely unique to this patient and this request.",
    "result_explanation_text": "The free-text explanation of what the patient's results mean -- medically sensitive, where a wrong-but-confident cached answer for a similar-sounding-but-different result could be genuinely harmful.",
}

# TODO 1: fill in caching_type and reasoning for each component.
caching_plan = {
    "clinical_glossary_prefix": {
        "caching_type": "exact_match",
        "reasoning": "Byte-for-byte identical on every request -- there is no ambiguity or per-patient variation, so exact-match caching is safe and captures the full discount every time.",
    },
    "patient_lab_values": {
        "caching_type": "no_cache",
        "reasoning": "This block is genuinely unique to each patient and each request -- caching it would mean serving one patient's lab values inside another patient's response, which is not a cost trade-off, it's a correctness and privacy defect.",
    },
    "result_explanation_text": {
        "caching_type": "no_cache",
        "reasoning": "Semantically similar-sounding explanations can describe medically different situations, and a wrong-but-confident cached answer here is genuinely harmful, not just occasionally inaccurate -- the exact domain risk this chapter's own semantic-caching section warns about.",
    },
}

# ---------------------------------------------------------------------------
# Part 2 -- Cost computation. Use request_cost() and
# request_cost_with_cache() (both already implemented) to compute
# PanelBrief's real per-request cost on GPT-4o rates ($2.50/MTok input,
# $10.00/MTok output, live-fetched this chapter's lesson session), with and
# without caching the 900-token glossary prefix (cached input billed at
# $0.25/MTok -- the 0.1x cache-read multiplier applied to GPT-4o's $2.50
# base rate). The patient-values block (250 tokens) is never cached, and
# output is 180 tokens either way.
# ---------------------------------------------------------------------------
GLOSSARY_TOKENS = 900
PATIENT_VALUES_TOKENS = 250
OUTPUT_TOKENS = 180
INPUT_RATE = 2.50
CACHED_INPUT_RATE = 0.25
OUTPUT_RATE = 10.00


def request_cost(input_tokens, output_tokens, input_rate_per_mtok, output_rate_per_mtok):
    return (
        (input_tokens / 1_000_000) * input_rate_per_mtok
        + (output_tokens / 1_000_000) * output_rate_per_mtok
    )


def request_cost_with_cache(cached_tokens, uncached_tokens, output_tokens,
                             uncached_rate, cached_rate, output_rate):
    return (
        (cached_tokens / 1_000_000) * cached_rate
        + (uncached_tokens / 1_000_000) * uncached_rate
        + (output_tokens / 1_000_000) * output_rate
    )


# TODO 2a: call request_cost() with GLOSSARY_TOKENS + PATIENT_VALUES_TOKENS
# as input, OUTPUT_TOKENS as output, at INPUT_RATE/OUTPUT_RATE. Assign the
# result (the no-caching baseline cost).
_cost_no_cache = request_cost(GLOSSARY_TOKENS + PATIENT_VALUES_TOKENS, OUTPUT_TOKENS, INPUT_RATE, OUTPUT_RATE)
cost_no_cache = _cost_no_cache

# TODO 2b: call request_cost_with_cache() with GLOSSARY_TOKENS as the
# cached portion, PATIENT_VALUES_TOKENS as the uncached portion, at
# CACHED_INPUT_RATE / INPUT_RATE / OUTPUT_RATE. Assign the result.
_cost_with_cache = request_cost_with_cache(GLOSSARY_TOKENS, PATIENT_VALUES_TOKENS, OUTPUT_TOKENS, INPUT_RATE, CACHED_INPUT_RATE, OUTPUT_RATE)
cost_with_cache = _cost_with_cache

# TODO 2c: a real, descriptive finding (20+ characters) explaining what the
# two numbers show and why (which portion got cached, and what it saved).
cost_finding = (
    "Caching the 900-token glossary prefix drops the per-request cost from "
    "$0.004675 to $0.00265 -- about a 43% reduction -- entirely from the "
    "glossary portion moving from the $2.50/MTok base rate to the $0.25/MTok "
    "cache-read rate. The 250-token patient-values block stays uncached "
    "either way, since it is never repeated."
)

# ---------------------------------------------------------------------------
# Part 3 -- Routing decision. Use route_request() (already implemented,
# same logic as the lesson) against this incoming request's task features
# to determine the correct routing outcome.
# ---------------------------------------------------------------------------
INCOMING_REQUEST_FEATURES = {"category": "legal_or_medical", "confidence": 0.91}


def route_request(task_features, cheap_model="small-model", expensive_model="large-model"):
    NEEDS_ESCALATION_CATEGORIES = {"multi_step_reasoning", "code_generation", "legal_or_medical"}
    if task_features["category"] in NEEDS_ESCALATION_CATEGORIES:
        return expensive_model
    if task_features["confidence"] < 0.6:
        return expensive_model
    return cheap_model


# TODO 3: assign the routing outcome string (just the string, e.g.
# "small-model" or "large-model") for INCOMING_REQUEST_FEATURES.
routing_decision = route_request(INCOMING_REQUEST_FEATURES)

# ---------------------------------------------------------------------------
# Part 4 -- Routing-investment judgment. PanelBrief's traffic is
# effectively 100% "legal_or_medical" category requests -- every single
# one of them correctly needs the expensive model under this chapter's own
# escalation policy, regardless of how simple any individual question
# looks. Given that, is building a classifier-based router (Section 7 of
# the lesson) actually a good investment of engineering time for
# PanelBrief specifically, versus focusing on caching and token discipline
# instead? Answer True (yes, build the router) or False (no, it wouldn't
# help this traffic mix), and give a real reason (20+ characters).
# ---------------------------------------------------------------------------
should_build_router = False
router_investment_reasoning = (
    "PanelBrief's traffic is effectively 100% legal_or_medical-category "
    "requests, and this chapter's own escalation policy always routes that "
    "category to the expensive model regardless of classifier confidence -- "
    "a router would classify every request the same way a fixed rule already "
    "does, at the cost of building and maintaining a classifier for zero "
    "additional savings. The real fix for this workload is caching and "
    "token discipline, not routing."
)

# ---------------------------------------------------------------------------
# Part 5 -- Incident classification. Classify each of PanelBrief's real
# historical incidents below as one of: "cache_correctly_applied",
# "routing_correctly_skipped", "semantic_cache_misuse", or
# "token_waste_unaddressed" (the Kettleford-style mistake: real, fixable
# token waste that went unmeasured and unaddressed for months).
# ---------------------------------------------------------------------------
INCIDENTS = {
    "incident_1": "The glossary prefix was cached via exact-match caching, and the cost per request dropped by roughly half with no change in answer accuracy.",
    "incident_2": "An engineer proposed routing 'simple-looking' medical questions to a cheaper model. The team correctly kept every clinical-explanation request on the frontier-tier model, since the domain is safety-sensitive regardless of apparent simplicity.",
    "incident_3": "A different team enabled semantic caching with a loose 0.75 similarity threshold on result explanations to save cost. It served one patient's cached explanation of a mildly elevated marker to a different patient whose result was actually critically high, because the two questions embedded as similar.",
    "incident_4": "Six months after finance flagged the bill, the 900-token glossary prefix was still being resent in full, uncached, on every single request, because nobody had built a per-request cost measurement to notice it.",
}

# TODO 5: classify each incident above.
incident_classifications = {
    "incident_1": "cache_correctly_applied",
    "incident_2": "routing_correctly_skipped",
    "incident_3": "semantic_cache_misuse",
    "incident_4": "token_waste_unaddressed",
}


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# ===========================================================================

VALID_CACHING_TYPES = {"exact_match", "no_cache"}
CORRECT_CACHING_TYPES = {
    "clinical_glossary_prefix": "exact_match",
    "patient_lab_values": "no_cache",
    "result_explanation_text": "no_cache",
}

VALID_INCIDENT_TYPES = {
    "cache_correctly_applied", "routing_correctly_skipped",
    "semantic_cache_misuse", "token_waste_unaddressed",
}
CORRECT_INCIDENT_ANSWERS = {
    "incident_1": "cache_correctly_applied",
    "incident_2": "routing_correctly_skipped",
    "incident_3": "semantic_cache_misuse",
    "incident_4": "token_waste_unaddressed",
}


def check():
    checks = []

    plan_complete = all(
        caching_plan.get(c, {}).get("caching_type") in VALID_CACHING_TYPES
        and len(str(caching_plan.get(c, {}).get("reasoning", "")).strip()) >= 20
        for c in PANELBRIEF_COMPONENTS
    )
    checks.append((
        "All 3 components have a valid caching_type and real reasoning (20+ chars)",
        plan_complete,
    ))
    plan_correct = all(
        caching_plan.get(c, {}).get("caching_type") == v
        for c, v in CORRECT_CACHING_TYPES.items()
    )
    checks.append((
        "All 3 caching types correctly assigned (architecture check)",
        plan_correct,
    ))

    expected_no_cache = request_cost(
        GLOSSARY_TOKENS + PATIENT_VALUES_TOKENS, OUTPUT_TOKENS, INPUT_RATE, OUTPUT_RATE
    )
    checks.append((
        "cost_no_cache correctly computed",
        cost_no_cache is not None and abs(cost_no_cache - expected_no_cache) < 1e-9,
    ))
    expected_with_cache = request_cost_with_cache(
        GLOSSARY_TOKENS, PATIENT_VALUES_TOKENS, OUTPUT_TOKENS,
        INPUT_RATE, CACHED_INPUT_RATE, OUTPUT_RATE,
    )
    checks.append((
        "cost_with_cache correctly computed",
        cost_with_cache is not None and abs(cost_with_cache - expected_with_cache) < 1e-9,
    ))
    checks.append((
        "cost_finding is a real, descriptive note (20+ chars), not a placeholder",
        len(cost_finding.strip()) >= 20,
    ))

    expected_routing = route_request(INCOMING_REQUEST_FEATURES)
    checks.append((
        "routing_decision correctly computed",
        routing_decision == expected_routing,
    ))

    checks.append((
        "should_build_router is correctly False for this 100%-medical traffic mix",
        should_build_router is False,
    ))
    checks.append((
        "router_investment_reasoning is a real, descriptive note (20+ chars), not a placeholder",
        len(router_investment_reasoning.strip()) >= 20,
    ))

    incidents_all_classified = all(
        incident_classifications.get(k, "").strip().lower() in VALID_INCIDENT_TYPES
        for k in INCIDENTS
    )
    checks.append((
        "All 4 incidents classified with a valid category",
        incidents_all_classified,
    ))
    incidents_correct = all(
        incident_classifications.get(k, "").strip().lower() == v
        for k, v in CORRECT_INCIDENT_ANSWERS.items()
    )
    checks.append((
        "All 4 incidents correctly classified (architecture check)",
        incidents_correct,
    ))

    return checks


def main():
    print("PanelBrief Cost-Engineering Diagnosis -- Structural Self-Check (REFERENCE SOLUTION)")
    print("=" * 60)
    checks = check()
    passed = 0
    for label, ok in checks:
        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] {label}")
        passed += int(ok)
    print("=" * 60)
    print(f"{passed}/{len(checks)} structural checks passed.")
    if passed == len(checks):
        print("Structure is complete. Compare against RUBRIC.md's closing section for the full grading argument.")
    else:
        print("Fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
