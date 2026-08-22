"""
Chapter 12 Practice Bank: Observability for LLM Systems

Eight short, independent scenarios, each its own fictional system -- none
of them Thorncastle Digital Commerce/TicketFlow (the lesson) or Galewood
Freight Solutions/DispatchNote (the exercises) again. Each scenario is a
few sentences and one judgment call about this chapter's observability
discipline. The point isn't depth on one system -- it's speed and
accuracy across many different systems, the way triaging a real
observability gap actually feels.

Fill in each TODO below, then run:

    python3 starter.py
"""

# ---------------------------------------------------------------------------
# Scenario 1 -- Foxhaven Municipal Court System. "DocketBrief" logs a call
# with every field populated except request_id, which is missing entirely.
# Is this log entry "complete" or "incomplete" against the 8-field schema?
# ---------------------------------------------------------------------------
scenario_1_answer = "incomplete"

# ---------------------------------------------------------------------------
# Scenario 2 (judgment) -- Wrensdale Retail Analytics. "MetricNote"'s trace
# has two sibling spans, both documented as sequential pipeline steps, that
# overlap in time by 200ms. Is this trace "valid" or "invalid"?
# ---------------------------------------------------------------------------
scenario_2_answer = "invalid"

# ---------------------------------------------------------------------------
# Scenario 3 -- Calderleigh Home Insurance. "PolicyDraft" has a monitor that
# fires only once its error rate has already reached a fixed 4% ceiling,
# with no earlier warning of any kind. Is this monitor "predictive" or
# "reactive"?
# ---------------------------------------------------------------------------
scenario_3_answer = "reactive"

# ---------------------------------------------------------------------------
# Scenario 4 (judgment) -- Marlowfield Manufacturing. "PartsBrief" drafts
# parts-compatibility notes; a schema change upstream caused it to quietly
# draft notes from incomplete spec data without ever throwing an error, the
# same shape as this chapter's own TicketFlow hook. Is the aggregate error
# rate alone sufficient to catch this specific failure mode? Answer "yes"
# or "no".
# ---------------------------------------------------------------------------
scenario_4_answer = "no"

# ---------------------------------------------------------------------------
# Scenario 5 (judgment) -- Sorrelfield Grain Traders. "TradeNote" makes a
# single, standalone LLM call per request with no downstream steps at all
# (no pipeline). Is skipping span-based distributed tracing defensible for
# this specific system (while still keeping structured logging)? Answer
# "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = "yes"

# ---------------------------------------------------------------------------
# Scenario 6 (production-gear) -- Nettlebrook Community Bank.
# "TransferAssist" needs a log-completeness check on this real entry (missing
# latency_ms and an empty status). Use log_entry_completeness_check() below
# (already implemented).
# ---------------------------------------------------------------------------
REQUIRED_LOG_FIELDS = {"request_id", "timestamp", "prompt_version", "model_version",
                        "latency_ms", "cost_usd", "status", "output_excerpt"}

def log_entry_completeness_check(entry):
    return sorted(f for f in REQUIRED_LOG_FIELDS if entry.get(f) in (None, ""))


TRANSFERASSIST_LOG_ENTRY = {
    "request_id": "ta-9081", "timestamp": 1787400500.0,
    "prompt_version": "v6", "model_version": "gpt-x-2026-06",
    "latency_ms": None, "cost_usd": 0.0021, "status": "",
    "output_excerpt": "Transfer of $500 scheduled for next business day.",
}

scenario_6_answer = log_entry_completeness_check(TRANSFERASSIST_LOG_ENTRY)

# ---------------------------------------------------------------------------
# Scenario 7 (production-gear) -- Amberglass Optical Retailers.
# "LensAdvisor" needs a trace-ordering check on this real trace, where a
# child span's end timestamp (4.6) falls after its parent's own end
# timestamp (4.0). Use validate_trace_span_ordering() below (already
# implemented).
# ---------------------------------------------------------------------------
def validate_trace_span_ordering(trace):
    violations = []
    by_id = {s["span_id"]: s for s in trace}
    for s in trace:
        parent = by_id.get(s["parent_span_id"]) if s["parent_span_id"] else None
        if parent:
            if s["start_ts"] < parent["start_ts"]:
                violations.append(f"{s['step_name']} starts before its parent span")
            if s["end_ts"] > parent["end_ts"]:
                violations.append(f"{s['step_name']} ends after its parent span")
    children_by_parent = {}
    for s in trace:
        if s["parent_span_id"]:
            children_by_parent.setdefault(s["parent_span_id"], []).append(s)
    for _, children in children_by_parent.items():
        ordered = sorted(children, key=lambda s: s["start_ts"])
        for a, b in zip(ordered, ordered[1:]):
            if b["start_ts"] < a["end_ts"]:
                violations.append(f"{a['step_name']} and {b['step_name']} overlap")
    return violations


LENSADVISOR_TRACE = [
    {"span_id": "root", "step_name": "handle_request", "start_ts": 0.0, "end_ts": 4.0, "parent_span_id": None},
    {"span_id": "s1", "step_name": "draft_recommendation", "start_ts": 0.5, "end_ts": 4.6, "parent_span_id": "root"},
]

scenario_7_answer = validate_trace_span_ordering(LENSADVISOR_TRACE)

# ---------------------------------------------------------------------------
# Scenario 8 (production-gear) -- Hollowmere Legal Partners. Put these four
# steps of this chapter's observability method back into the correct order
# (write the letters as a list, e.g. ["p", "q", "r", "s"]):
#   p. Build at least one monitor on a real trend, not just a
#      point-in-time threshold.
#   q. Log every LLM call with a real, defined schema.
#   r. Trace, don't just time -- record per-step spans, not just one
#      end-to-end latency number.
#   s. Correlate every step of a multi-step pipeline with one shared
#      request ID.
# ---------------------------------------------------------------------------
scenario_8_order = ["q", "s", "r", "p"]


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Foxhaven Municipal Court System)", scenario_1_answer.strip().lower() == "incomplete", 1))
    results.append(("Scenario 2 (Wrensdale Retail Analytics, judgment)", scenario_2_answer.strip().lower() == "invalid", 1))
    results.append(("Scenario 3 (Calderleigh Home Insurance)", scenario_3_answer.strip().lower() == "reactive", 1))
    results.append(("Scenario 4 (Marlowfield Manufacturing, judgment)", scenario_4_answer.strip().lower() == "no", 1))
    results.append(("Scenario 5 (Sorrelfield Grain Traders, judgment)", scenario_5_answer.strip().lower() == "yes", 1))
    expected_6 = log_entry_completeness_check(TRANSFERASSIST_LOG_ENTRY)
    results.append(("Scenario 6 (Nettlebrook Community Bank)", scenario_6_answer == expected_6, 1))
    expected_7 = validate_trace_span_ordering(LENSADVISOR_TRACE)
    results.append(("Scenario 7 (Amberglass Optical Retailers)", scenario_7_answer == expected_7, 1))
    results.append(("Scenario 8 (Hollowmere Legal Partners)", [x.strip().lower() for x in scenario_8_order] == ["q", "s", "r", "p"], 1))
    return results


def main():
    print("Chapter 12 Practice Bank -- Score Report")
    print("=" * 60)
    results = score()
    total_correct = 0
    total_possible = 0
    for label, correct, possible in results:
        total_correct += int(correct) * possible
        total_possible += possible
        mark = "PASS" if correct else "FAIL"
        print(f"{label}: {mark}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every scenario correctly diagnosed.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
