# Chapter 4 Project Rubric: Design and Version a Contract Change for ExpenseGuard

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the
full scenario.

## 1. Field classification accuracy (0-4)

- **4:** The six always-present fields (`employee_id`, `amount`,
  `currency`, `category`, `receipt_id`, `cost_center`) are correctly
  classified `strict_required`; `attendees` is correctly classified
  `business_rule`; every reason explains the actual mechanism (why the
  field either has no conditional logic, or why its requirement depends
  on `category`), not a restatement of the label.
- **2:** Most fields are classified correctly, but one or more reasons
  are generic ("this one is required") rather than mechanism-specific.
- **0:** `attendees` is misclassified as `strict_required` (or any
  always-present field is misclassified as `business_rule`), or reasons
  are missing/placeholder.

## 2. Versioning metadata quality (0-4)

- **4:** The commit message names what changed (new category, new
  conditional field), why (Finance's compliance requirement), and
  signals that both real consumers were updated together — the same
  standard this chapter's lesson set for a real contract change (name
  the mechanism and the motivation, not "update schema").
- **2:** A commit message is present and non-trivial but generic — it
  would apply to almost any schema change, not specifically this one.
- **0:** No real commit message, or a placeholder like "update schema."

## 3. Consumer coverage and validation-plan reasoning (0-4)

- **4:** Consumer coverage correctly lists both
  `expenseguard_tool_schema` and `finance_validator` (the one
  objectively checkable fact in this project). The business-rule
  validation plan correctly flags only `client_entertainment` as
  needing the new attendees check, with a reason that names the actual
  mechanism — a conditional, per-category requirement a strict-mode
  schema's required array can't express — not a generic restatement.
- **2:** Coverage is correct, but the validation plan flags the wrong
  category, flags multiple categories incorrectly, or reasons
  generically rather than tying the check to the conditional-requirement
  mechanism.
- **0:** Coverage is wrong (misses a consumer or adds a fictitious one),
  or the validation plan doesn't distinguish `client_entertainment` from
  the other five categories at all.

## 4. Malformed-output findings (0-4)

- **4:** At least two real findings are present, each explaining a
  concrete, plausible failure mode this exact conditional-field change
  could cause if the two consumers drift out of sync or the business
  rule is implemented carelessly — not a copy of the lesson's
  domestic-partner finding with find-and-replace.
- **2:** Findings are present but vague ("this could cause a bug")
  without naming the specific mechanism.
- **0:** Fewer than two real findings, or findings unrelated to the
  actual conditional-requirement mechanism this change introduces.

## 5. Rollout sequence validity (0-4)

- **4:** A strictly ascending sequence of at least 3 stages, starting at
  10% or less and ending at 100% — a real staged plan, not a single
  jump from 0 to 100.
- **2:** A valid sequence structurally, but with too few stages to
  reflect genuine staged observation.
- **0:** Not ascending, doesn't end at 100%, or fewer than 3 stages.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (all 7 fields classified, versioning metadata present, coverage
matches both real consumers, validation plan covers all 6 categories,
two real findings, valid rollout sequence). On the four judgment
criteria: the field classification correctly separates the six
always-present fields from the one conditionally-required field with
mechanism-specific reasons (criterion 1); the commit message names the
specific change, its motivation, and both updated consumers (criterion
2); the validation plan correctly flags only `client_entertainment` as
needing the new business-rule check, tied directly to the
conditional-requirement mechanism (criterion 3); the malformed-output
findings name two specific, plausible failure modes distinct from but
parallel to Gladstone's incident in the lesson (criterion 4); and the
rollout sequence (5, 25, 50, 100) is a real four-stage staged plan
(criterion 5) — a full 20/20 reference response.
