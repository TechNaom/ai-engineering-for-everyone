# Emberlyn Regional Transit Authority — Production LLM System Design Document

*Fill in every section below for **both** components (CommuteNote and
MaintainNote). Do not delete a section — if a section genuinely doesn't
apply to a component, say so explicitly and name why, rather than leaving
it blank. Keep the two fenced `python` blocks per component (`profile`
and `depths`) exactly as structured below — `self_check.py` parses them
directly to grade the objectively-checkable parts of this document. See
`README.md` for the full business problem this document is answering.*

---

## Component 1: CommuteNote

### 1.1 Job-to-be-done

*(One real sentence: the actual job a user is trying to get done, and who's
waiting on the answer — per Chapter 2's Design-Review Method, step 1.)*

### 1.2 Request path

*(Sync/async/streaming, and why — per Chapter 2's Design-Review Method,
step 2.)*

### 1.3 Deterministic vs. nondeterministic split

*(What gets pushed into deterministic code vs. left to the model, and
why — per Chapter 2's Design-Review Method, step 3.)*

### 1.4 Architecture decision

*(Plain prompt, RAG, fine-tune, or agent — the explicit decision and its
justification — per Chapter 2's Design-Review Method, step 4.)*

### 1.5 System profile

```python
profile = {
    "user_facing": None,      # TODO: bool
    "traffic": None,          # TODO: "low" or "high"
    "real_time": None,        # TODO: bool
    "reversibility": None,    # TODO: "instant" or "slow"
    "multi_step": None,       # TODO: bool
}
```

### 1.6 Composition depths

*(Computed by hand from 1.5's profile, using this chapter's
`compose_production_methods()` logic. `self_check.py` verifies this
matches what the profile above actually implies.)*

```python
depths = {
    "evaluation": None,               # TODO: "full" or "light"
    "cost_engineering": None,         # TODO: "full" or "light"
    "latency_engineering": None,      # TODO: "full" or "light"
    "reliability_engineering": None,  # TODO: "full" or "light"
    "deployment_pattern": None,       # TODO: "full" or "light"
    "observability": None,            # TODO: "full" or "light"
}
```

### 1.7 Evaluation plan (Chapter 5)

*(At the depth 1.6 assigned: what does the golden set need to cover, how
is it scored, smoke test vs. real eval — or, if "light," what the
lightweight version looks like and why that's sufficient here.)*

### 1.8 Cost engineering plan (Chapter 8)

*(At the depth 1.6 assigned: token/caching/routing decisions — or why a
light-tier system doesn't need them.)*

### 1.9 Latency engineering plan (Chapter 9)

*(At the depth 1.6 assigned: streaming/batching/parallelism decisions —
or why a light-tier system doesn't need them.)*

### 1.10 Reliability engineering plan (Chapter 10)

*(At the depth 1.6 assigned: retry/fallback/circuit-breaker decisions —
or what the light-tier baseline still includes.)*

### 1.11 Deployment plan (Chapter 11)

*(At the depth 1.6 assigned: shadow/canary/rollback specifics — or what
a light-tier staged rollout looks like.)*

### 1.12 Observability plan (Chapter 12)

*(At the depth 1.6 assigned: logging/tracing/predictive-monitor
specifics — or what a light-tier logging-only baseline includes.)*

---

## Component 2: MaintainNote

### 2.1 Job-to-be-done

### 2.2 Request path

### 2.3 Deterministic vs. nondeterministic split

### 2.4 Architecture decision

### 2.5 System profile

```python
profile = {
    "user_facing": None,      # TODO: bool
    "traffic": None,          # TODO: "low" or "high"
    "real_time": None,        # TODO: bool
    "reversibility": None,    # TODO: "instant" or "slow"
    "multi_step": None,       # TODO: bool
}
```

### 2.6 Composition depths

```python
depths = {
    "evaluation": None,               # TODO: "full" or "light"
    "cost_engineering": None,         # TODO: "full" or "light"
    "latency_engineering": None,      # TODO: "full" or "light"
    "reliability_engineering": None,  # TODO: "full" or "light"
    "deployment_pattern": None,       # TODO: "full" or "light"
    "observability": None,            # TODO: "full" or "light"
}
```

### 2.7 Evaluation plan (Chapter 5)

### 2.8 Cost engineering plan (Chapter 8)

### 2.9 Latency engineering plan (Chapter 9)

### 2.10 Reliability engineering plan (Chapter 10)

### 2.11 Deployment plan (Chapter 11)

### 2.12 Observability plan (Chapter 12)

---

## Part 3: Cross-component synthesis

### 3.1 Why these two components land on different depths

*(Name the specific profile facts, not labels, that drive each
divergence between CommuteNote's and MaintainNote's depth decisions — per
this chapter's own "the label is not the decision input" warning.)*

### 3.2 What would change each component's profile

*(One concrete, realistic future change for each component that would
flip at least one profile fact — and which depth decisions would change
as a result. This tests whether you understand the composition pass is
meant to be re-run, not a one-time classification.)*

### 3.3 Shared infrastructure risk

*(Both components are built and operated by the same small platform
team. Name one real risk of that shared ownership — e.g., where a
change made for one component's sake could accidentally affect the
other's — and how you'd guard against it.)*
