# Chapter 5 Project Rubric: Build the ReturnScout Golden-Set Evaluation Harness

Grade your own completed `starter.py` against the five criteria below,
each worth up to 4 points (20 points total). See `README.md` for the
full scenario.

## 1. Golden-set curation accuracy (0-4)

- **4:** All three known-failure cases (`c4`, `c7`, `c9`) are included
  with reasons that name the actual failure mechanism (not a
  restatement of "this is a failure case"); both redundant cases (`c2`,
  `c10`) are excluded with reasons that correctly identify them as
  duplicating an already-covered scenario shape; every other case is
  included as real category coverage.
- **2:** The include/exclude set is correct, but one or more reasons are
  generic ("this one is important") rather than naming the coverage or
  redundancy mechanism.
- **0:** A known-failure case is excluded, a redundant case is included,
  or reasons are missing/placeholder.

## 2. Scoring-method classification accuracy (0-4)

- **4:** All four checks are correctly classified —
  `check_return_reason_exact_match`, `check_refund_eligibility_exact_match`,
  and `check_case_id_regex` as `deterministic`;
  `check_explanation_reads_naturally` as `non_deterministic` — matching
  this chapter's rule that deterministic scoring is used wherever the
  case structure allows it.
- **2:** Three of the four checks are classified correctly.
- **0:** Two or more checks are misclassified, most notably scoring the
  free-text explanation check as `deterministic`.

## 3. Smoke-test design and versioning judgment (0-4)

- **4:** The smoke-test set is a small (3-6 case), fast subset of the
  golden set that includes all three known-failure cases per this
  chapter's "at least one from every previously-found failure mode"
  guidance; the `gift_return` change is correctly judged to require a
  new golden-set version, with a commit message naming the actual
  mechanism (a new enum value changes the space of correct answers, so
  comparing scores across the change without a version bump would
  conflate the golden-set change with any concurrent model change).
- **2:** The smoke set and/or versioning decision is structurally valid,
  but the reasoning is generic rather than naming the specific
  mechanism (e.g., "this is an important case" instead of "this is a
  previously-found failure mode").
- **0:** The smoke set omits a known-failure case, or the versioning
  decision is wrong (judging `gift_return` as not requiring a new
  version), or the commit message is a placeholder like "update golden
  set."

## 4. Swappable interface design (0-4)

- **4:** `model_fn_interface` is correctly marked `True` (it's the one
  component that changes with the model under test); all four other
  components (`golden_set_cases`, `scoring_function`,
  `history_log_format`, `smoke_case_selection`) are correctly marked
  `False` as fixed, shared infrastructure — matching this chapter's
  Section 7 design (the harness scores a fixture, a transcript, or a
  live call through the same interface, without the golden set, scoring
  logic, history format, or smoke-case selection changing underneath
  it).
- **2:** Four of the five components are classified correctly.
- **0:** `model_fn_interface` is marked `False`, or two or more
  components are misclassified.

## 5. Run-history persistence sketch (0-4)

- **4:** The run-history record has a real, descriptive version label
  (naming both the model/prompt version and the golden-set version it
  ran against, not a placeholder), a numeric timestamp, and an overall
  score between 0.0 and 1.0 — matching this chapter's append-only,
  versioned, timestamped record format (Section 8), the seed Chapter
  7's regression gate reads.
- **2:** The record is structurally valid but the version label doesn't
  name enough to disambiguate what was actually run (e.g., just "v1").
- **0:** A required field is missing, or the score is outside the valid
  0.0-1.0 range.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (all 10 candidate cases decided, golden set correctly includes
all 3 known failures and excludes both redundant cases, all 4 scoring
checks classified, a valid 4-case smoke set covering all known
failures, a versioning decision plus real version name and commit
message, all 5 harness components classified, and a valid run-history
record). On the five judgment criteria: the golden-set decisions name
the actual coverage or redundancy mechanism for each of the 10
candidates (criterion 1); the scoring-method classification correctly
separates the three deterministic checks from the one non-deterministic
free-text check (criterion 2); the smoke set includes all three
known-failure cases plus one ordinary case, and the versioning decision
correctly judges `gift_return` as requiring a new golden-set version
with a commit message naming the score-comparison ambiguity a version
bump prevents (criterion 3); the swappable-interface answers correctly
mark only `model_fn_interface` as changing with the model under test
(criterion 4); and the run-history record names both the model/prompt
version and the golden-set version it ran against, with a valid
timestamp and score (criterion 5) — a full 20/20 reference response.
