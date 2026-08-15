# Chapter 4 Exercises: Structured Output and Tool-Calling Contracts

These exercises use a second scenario, deliberately different from the
lesson's Gladstone Benefits/BenefitsBot hook: **Thornbury Travel**, a
fictional corporate travel-booking company. Its "TripCraft" assistant
books flights by calling a `book_flight` tool against Thornbury's
booking API — employee_id, origin, destination, departure_date, and a
cabin_class enum. Applying the chapter's discipline to a fresh contract,
from scratch, is the point. Recalling the lesson's Gladstone answers by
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

1. **Strict-mode audit** — classify four proposed schema field
   definitions as strict-mode compliant or not.
2. **Validation-layer classification** — classify four checks as schema
   validation or business-rule validation.
3. **Malformed-response classification** — classify four failure
   examples into parse error, schema violation, semantic error, or
   refusal/empty.
4. **(Production-gear) Retry-budget arithmetic** — compute the maximum
   retry attempts that fit a hard latency budget.
5. **(Production-gear) Contract-versioning decision** — decide which of
   four actions require a new, named schema version.
6. **(Production-gear) Validate-before-use judgment** — decide which
   dispatcher steps must happen before tool execution versus after.
7. **(Production-gear) Method ordering** — put four steps of Chapter 4's
   contract-design workflow back into the chapter's correct order.
8. **(Production-gear) Safeguard completeness check** — confirm every
   required safeguard was completed before a TripCraft contract change
   is considered safe to ship.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total (28/28) when run.
