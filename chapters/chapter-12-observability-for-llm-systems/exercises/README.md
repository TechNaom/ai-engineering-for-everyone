# Chapter 12 Exercises: Observability for LLM Systems

These exercises use a second scenario, deliberately different from the
lesson's Thorncastle Digital Commerce/TicketFlow hook: **Galewood Freight
Solutions**, a fictional regional freight brokerage. Its tool
"DispatchNote" drafts load-assignment notes for dispatchers from a
carrier's real-time capacity feed, and engineering is retrofitting its
observability after a near-miss where a degraded output went unnoticed
for hours because nothing about the pipeline was structured, traced, or
trend-monitored. Applying the chapter's discipline to a fresh system,
from scratch, is the point. Recalling the lesson's TicketFlow answers by
heart won't get you through these.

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

1. **Log schema completeness judgment** — decide whether four DispatchNote
   log entries are complete or incomplete against this chapter's 8-field
   required schema.
2. **Trace-step ordering validity judgment** — decide whether four trace
   scenarios have valid or invalid span ordering.
3. **Predictive vs. reactive monitoring judgment** — classify four
   monitors as predictive (trend-based) or reactive (threshold-only).
4. **(Production-gear) Log completeness arithmetic** — use
   `log_entry_completeness_check()` against a real DispatchNote log entry.
5. **(Production-gear) Trace-ordering arithmetic** — use
   `validate_trace_span_ordering()` against a real DispatchNote trace.
6. **(Production-gear) Predictive alert decision** — use
   `predictive_alert_decision()` against DispatchNote's real error-rate
   window.
7. **(Production-gear) Alert-threshold arithmetic** — use
   `is_cost_anomaly()` against DispatchNote's real hourly cost and
   baseline.
8. **(Production-gear) Method ordering** — put four steps of this
   chapter's observability method back into the correct order.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run.
