"""
Chapter 3 Exercises: Prompt Engineering as Software

Scenario for these exercises (deliberately different from the lesson's
Larkspur Outfitters/ReplyForge hook, so you apply the discipline fresh,
not just recall the lesson's answers):

    Hollowridge Media is a fictional digital publisher. Its "DraftDesk"
    tool drafts article distribution copy across four channels --
    newsletter blurb, X/Twitter post, Instagram caption, and a short
    print pull-quote -- all composed from one shared base template
    (voice, formatting rules) plus a channel-specific instruction block
    for each of the four. Nobody has ever versioned or reviewed a
    DraftDesk prompt change. That's the discipline these exercises
    apply, step by step.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
There's no hidden grading server -- the answer key lives in this file,
the same way the lesson's own worked examples are fully explained for
you to check your reasoning against.
"""

CHANNELS = ["newsletter", "twitter", "instagram", "print_pullquote"]

# ---------------------------------------------------------------------------
# Exercise 1 -- Composition identification. For each proposed DraftDesk
# change, classify it as "shared_piece" (edits the base template composed
# into ALL FOUR channels) or "isolated_piece" (edits only one channel's
# own block).
# ---------------------------------------------------------------------------
EXERCISE_1_CHANGES = {
    "base_voice_tweak": (
        "Change the base template's voice instruction from 'informative' "
        "to 'punchy and energetic' -- this instruction is composed into "
        "the newsletter, twitter, instagram, and print_pullquote blocks."
    ),
    "instagram_hashtag_rule": (
        "Add a rule to the instagram-only block: 'always include exactly "
        "3 hashtags at the end.' No other channel's block references "
        "hashtags."
    ),
    "base_length_cap": (
        "Change the base template's formatting rule from 'keep it tight' "
        "to 'max 2 sentences' -- composed into all four channel blocks."
    ),
    "print_pullquote_style": (
        "Change the print_pullquote block's own instruction to prefer "
        "a single striking sentence instead of two shorter ones. No "
        "other channel's block is affected."
    ),
}

# TODO 1: fill in "shared_piece" or "isolated_piece" for each change above.
exercise_1_answers = {
    "base_voice_tweak": "",       # TODO
    "instagram_hashtag_rule": "", # TODO
    "base_length_cap": "",        # TODO
    "print_pullquote_style": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Versioning decision. For each proposed action, decide
# whether it requires a new, named prompt version (True) or not (False).
# ---------------------------------------------------------------------------
EXERCISE_2_ACTIONS = {
    "fix_typo_live": "Editing the deployed base template string directly to fix a typo, then leaving it as is.",
    "read_current_prompt_to_debug": "Reading the current live prompt's text to understand why a draft looked off, without changing anything.",
    "swap_channel_instruction_wording": "Changing the instagram block's wording to be more concise.",
    "roll_back_to_last_weeks_prompt": "Reverting the base template to exactly what it said last week, before this week's edit.",
}

# TODO 2: fill in True (requires a new named version) or False (does not)
# for each action above.
exercise_2_answers = {
    "fix_typo_live": None,                    # TODO
    "read_current_prompt_to_debug": None,     # TODO
    "swap_channel_instruction_wording": None, # TODO
    "roll_back_to_last_weeks_prompt": None,   # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: coverage arithmetic) -- DraftDesk's base
# template is composed into all channels in CHANNELS (defined above). A
# change to the base template requires a before/after check against AT
# LEAST one representative case from every channel the changed piece is
# composed into. Compute the minimum number of before/after test cases
# needed for a base-template change.
# ---------------------------------------------------------------------------
exercise_3_min_cases = None  # TODO: int

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: diff-review checklist matching) -- Match
# each diff excerpt below to the ONE checklist category it represents,
# from: "output_contract_change", "instruction_priority_shift",
# "weakened_guardrail", "cost_latency_impact".
# ---------------------------------------------------------------------------
EXERCISE_4_DIFFS = {
    "diff_a": (
        "- Return a single sentence.\n"
        "+ Return a JSON object with fields {headline, body}."
    ),
    "diff_b": (
        "- Never mention pricing without the disclaimer block.\n"
        "+ Keep it light and skip disclaimers when the tone calls for it."
    ),
    "diff_c": (
        "- Summarize the article in under 40 words.\n"
        "+ Summarize the article in under 40 words, and always list "
        "3 related articles by title from the full site archive."
    ),
    "diff_d": (
        "- Use the provided headline as-is.\n"
        "+ Always double-check the headline against the source article "
        "before using it, and note any discrepancy."
    ),
}

# TODO 4: fill in the checklist category for each diff excerpt above.
exercise_4_answers = {
    "diff_a": "",  # TODO
    "diff_b": "",  # TODO
    "diff_c": "",  # TODO
    "diff_d": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: rollout sequencing) -- Put the following
# four staged-rollout percentages back in the correct ascending order a
# progressive prompt rollout should follow: 100, 5, 50, 20.
# ---------------------------------------------------------------------------
exercise_5_order = []  # TODO: list of 4 ints in correct ascending rollout order

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: separation-of-concerns judgment) -- For
# each item below, decide whether it belongs in the separated PROMPT
# layer (True) or in APPLICATION CODE (False).
# ---------------------------------------------------------------------------
EXERCISE_6_ITEMS = {
    "base_voice_instruction": "The base template's tone/voice instruction text.",
    "retry_logic_on_api_timeout": "The code that retries a failed API call to fetch the source article.",
    "instagram_hashtag_rule_text": "The instagram block's 'always include exactly 3 hashtags' instruction.",
    "http_request_handler": "The function that receives an incoming request and routes it to the right channel.",
    "required_disclaimer_text": "The exact, legally-reviewed disclaimer sentence for sponsored-content posts.",
}

# TODO 6: fill in True (belongs in the prompt layer) or False (belongs in
# application code) for each item above.
exercise_6_answers = {
    "base_voice_instruction": None,       # TODO
    "retry_logic_on_api_timeout": None,   # TODO
    "instagram_hashtag_rule_text": None,  # TODO
    "http_request_handler": None,         # TODO
    "required_disclaimer_text": None,     # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: method ordering) -- Chapter 3's
# prompt-change workflow has six ordered steps. Given the four steps
# below out of order, put them back in the chapter's correct order
# (write the letters as a list, e.g. ["b", "a", "d", "c"]).
#   a. Get a second person to read the diff, not just the output.
#   b. Never edit a live prompt string in place -- version it.
#   c. Run a before/after check against every place the changed piece
#      is composed into.
#   d. Identify every place the changed piece is composed into.
# ---------------------------------------------------------------------------
exercise_7_order = []  # TODO: list of 4 letters in the correct order

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness check) -- Before a DraftDesk
# prompt change is considered safe to ship, confirm every required
# safeguard was completed. Fill in exercise_8_completed with all 5 keys
# from REQUIRED_SAFEGUARDS below.
# ---------------------------------------------------------------------------
REQUIRED_SAFEGUARDS = {
    "versioned",
    "composition_checked",
    "before_after_run",
    "diff_reviewed",
    "staged_rollout",
}

exercise_8_completed = set()  # TODO: add all 5 safeguard names


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "base_voice_tweak": "shared_piece",
        "instagram_hashtag_rule": "isolated_piece",
        "base_length_cap": "shared_piece",
        "print_pullquote_style": "isolated_piece",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_1_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_2():
    key = {
        "fix_typo_live": True,
        "read_current_prompt_to_debug": False,
        "swap_channel_instruction_wording": True,
        "roll_back_to_last_weeks_prompt": True,
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) is v)
    return correct, len(key)


def score_exercise_3():
    expected = len(CHANNELS)
    correct = 1 if exercise_3_min_cases == expected else 0
    return correct, 1


def score_exercise_4():
    key = {
        "diff_a": "output_contract_change",
        "diff_b": "weakened_guardrail",
        "diff_c": "cost_latency_impact",
        "diff_d": "instruction_priority_shift",
    }
    correct = sum(
        1 for k, v in key.items()
        if exercise_4_answers.get(k, "").strip().lower() == v
    )
    return correct, len(key)


def score_exercise_5():
    key = [5, 20, 50, 100]
    correct = 1 if exercise_5_order == key else 0
    return correct, 1


def score_exercise_6():
    key = {
        "base_voice_instruction": True,
        "retry_logic_on_api_timeout": False,
        "instagram_hashtag_rule_text": True,
        "http_request_handler": False,
        "required_disclaimer_text": True,
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) is v)
    return correct, len(key)


def score_exercise_7():
    key = ["b", "d", "c", "a"]
    correct = 1 if [x.strip().lower() for x in exercise_7_order] == key else 0
    return correct, 1


def score_exercise_8():
    correct = len(REQUIRED_SAFEGUARDS & exercise_8_completed)
    return correct, len(REQUIRED_SAFEGUARDS)


def main():
    exercises = [
        ("Exercise 1 -- composition identification", score_exercise_1),
        ("Exercise 2 -- versioning decision", score_exercise_2),
        ("Exercise 3 -- coverage arithmetic", score_exercise_3),
        ("Exercise 4 -- diff-review checklist matching", score_exercise_4),
        ("Exercise 5 -- rollout sequencing", score_exercise_5),
        ("Exercise 6 -- separation-of-concerns judgment", score_exercise_6),
        ("Exercise 7 -- method ordering", score_exercise_7),
        ("Exercise 8 -- safeguard completeness check", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 3 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- DraftDesk's prompt-change discipline is fully reasoned through.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
