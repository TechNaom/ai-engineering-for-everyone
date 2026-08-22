"""
Chapter 13 Project: Structural self-check for a filled-in
DESIGN_DOCUMENT_TEMPLATE.md.

This is NOT a scored exercise in the way Chapters 5-12's own projects
were. The L4 "Architecture Challenge" project tier gives a business
problem only, with no scaffold -- most of what you produce (the
job-to-be-done sentences, the architecture-decision reasoning, the six
Chapter 5/8/9/10/11/12 plans per component, the cross-component synthesis)
is a real written design document that has to be graded qualitatively,
against RUBRIC.md, the same way a real architecture-review document would
be -- not by a script.

What THIS script checks, mechanically, because it genuinely can:
  1. Every required section header is present in your filled-in document
     (nothing silently deleted).
  2. Every `profile` and `depths` code block is present and parses as a
     real Python dict (not left as a TODO placeholder).
  3. The `depths` you declared for each component are ARITHMETICALLY
     CORRECT given the `profile` you declared for that same component --
     computed with this chapter's own compose_production_methods(),
     reused directly, not reimplemented.

It does NOT grade whether your job-to-be-done sentence is well-written,
whether your architecture decision is well-reasoned, or whether your
Chapter 5/8/9/10/11/12 plans are any good -- that's RUBRIC.md's job, and
a human reader's (including your own, comparing against
solution/SOLUTION_DESIGN_DOCUMENT.md).

Usage:
    python3 self_check.py                                   # checks solution/SOLUTION_DESIGN_DOCUMENT.md
    python3 self_check.py path/to/your_filled_document.md    # checks your own file
"""

import ast
import re
import sys

REQUIRED_SECTIONS = [
    "1.1 Job-to-be-done", "1.2 Request path", "1.3 Deterministic vs. nondeterministic split",
    "1.4 Architecture decision", "1.5 System profile", "1.6 Composition depths",
    "1.7 Evaluation plan", "1.8 Cost engineering plan", "1.9 Latency engineering plan",
    "1.10 Reliability engineering plan", "1.11 Deployment plan", "1.12 Observability plan",
    "2.1 Job-to-be-done", "2.2 Request path", "2.3 Deterministic vs. nondeterministic split",
    "2.4 Architecture decision", "2.5 System profile", "2.6 Composition depths",
    "2.7 Evaluation plan", "2.8 Cost engineering plan", "2.9 Latency engineering plan",
    "2.10 Reliability engineering plan", "2.11 Deployment plan", "2.12 Observability plan",
    "3.1 Why these two components land on different depths",
    "3.2 What would change each component's profile",
    "3.3 Shared infrastructure risk",
]

REQUIRED_PROFILE_KEYS = {"user_facing", "traffic", "real_time", "reversibility", "multi_step"}
REQUIRED_DEPTH_KEYS = {
    "evaluation", "cost_engineering", "latency_engineering",
    "reliability_engineering", "deployment_pattern", "observability",
}


def compose_production_methods(profile):
    """This chapter's own composition function, reused directly -- see
    lesson.html's Section 3 for the full explanation of each row."""
    depths = {}
    depths["evaluation"] = "full" if (
        profile["user_facing"] or profile["reversibility"] == "slow"
        or profile["multi_step"]
    ) else "light"
    depths["cost_engineering"] = "full" if profile["traffic"] == "high" else "light"
    depths["latency_engineering"] = "full" if (
        profile["real_time"] and profile["user_facing"]
    ) else "light"
    depths["reliability_engineering"] = "full" if (
        profile["user_facing"] and profile["real_time"]
    ) else "light"
    depths["deployment_pattern"] = "full" if (
        profile["user_facing"] and profile["traffic"] == "high"
    ) else "light"
    depths["observability"] = "full" if (
        profile["multi_step"] or profile["traffic"] == "high"
        or profile["user_facing"]
    ) else "light"
    return depths


def extract_code_blocks(markdown_text):
    """Returns every fenced ```python ... ``` block's raw text, in order."""
    return re.findall(r"```python\n(.*?)```", markdown_text, re.S)


def parse_dict_literal(block_text, var_name):
    """Finds `var_name = { ... }` inside a code block and safely parses it
    as a Python literal. Returns None if not found or not a valid literal
    (e.g. still contains a bare `None` placeholder is fine -- that's a
    valid literal, just an incomplete one; a completely missing block or a
    syntax error returns None)."""
    m = re.search(rf"{var_name}\s*=\s*(\{{.*?\}})", block_text, re.S)
    if not m:
        return None
    try:
        return ast.literal_eval(m.group(1))
    except (ValueError, SyntaxError):
        return None


def check_sections_present(text):
    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    return missing


def check_component(code_blocks, component_index):
    """component_index: 0 for CommuteNote's pair of blocks, 1 for
    MaintainNote's. Returns (profile, depths, issues)."""
    issues = []
    profile_block = code_blocks[component_index * 2] if len(code_blocks) > component_index * 2 else None
    depths_block = code_blocks[component_index * 2 + 1] if len(code_blocks) > component_index * 2 + 1 else None

    profile = parse_dict_literal(profile_block, "profile") if profile_block else None
    depths = parse_dict_literal(depths_block, "depths") if depths_block else None

    if profile is None:
        issues.append("profile block missing or unparseable")
    elif set(profile.keys()) != REQUIRED_PROFILE_KEYS:
        issues.append(f"profile keys don't match the required set: {sorted(profile.keys())}")
    elif any(v is None for v in profile.values()):
        issues.append("profile still has a None placeholder -- fill in every field")

    if depths is None:
        issues.append("depths block missing or unparseable")
    elif set(depths.keys()) != REQUIRED_DEPTH_KEYS:
        issues.append(f"depths keys don't match the required set: {sorted(depths.keys())}")
    elif any(v is None for v in depths.values()):
        issues.append("depths still has a None placeholder -- fill in every field")

    if profile and depths and not issues:
        expected = compose_production_methods(profile)
        if depths != expected:
            issues.append(f"depths don't match what the profile implies -- expected {expected}, got {depths}")

    return profile, depths, issues


def run_self_check(path):
    with open(path) as f:
        text = f.read()

    print(f"Chapter 13 Project -- Structural Self-Check for {path}")
    print("=" * 70)

    missing_sections = check_sections_present(text)
    if missing_sections:
        print(f"MISSING SECTIONS ({len(missing_sections)}):")
        for s in missing_sections:
            print(f"  - {s}")
    else:
        print("All 27 required section headers present: PASS")

    code_blocks = extract_code_blocks(text)
    print(f"\nFound {len(code_blocks)} python code block(s) (expected at least 4: profile+depths x2 components).")

    total_checks = 0
    total_pass = 0

    for idx, label in enumerate(["CommuteNote (Component 1)", "MaintainNote (Component 2)"]):
        profile, depths, issues = check_component(code_blocks, idx)
        total_checks += 1
        if not issues:
            total_pass += 1
            print(f"\n{label}: PASS -- profile={profile}, depths={depths}")
        else:
            print(f"\n{label}: FAIL")
            for issue in issues:
                print(f"  - {issue}")

    print("\n" + "=" * 70)
    sections_ok = len(missing_sections) == 0
    print(f"Sections: {'PASS' if sections_ok else 'FAIL'} ({len(REQUIRED_SECTIONS) - len(missing_sections)}/{len(REQUIRED_SECTIONS)})")
    print(f"Profile/depths arithmetic: {total_pass}/{total_checks} components correct")
    print("\nThis structural check covers what's objectively checkable. The rest of")
    print("this document -- the job-to-be-done sentences, the architecture reasoning,")
    print("and the six Chapter 5/8/9/10/11/12 plans per component -- needs a real,")
    print("qualitative read against RUBRIC.md. A perfect structural score here is a")
    print("necessary floor, not a passing grade on its own.")

    return sections_ok and total_pass == total_checks


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "solution/SOLUTION_DESIGN_DOCUMENT.md"
    ok = run_self_check(target)
    sys.exit(0 if ok else 1)
