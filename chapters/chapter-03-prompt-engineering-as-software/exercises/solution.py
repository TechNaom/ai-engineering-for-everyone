"""
Chapter 3 Exercises: Prompt Engineering as Software -- REFERENCE SOLUTION

See starter.py for the full scenario description and instructions. This
file is the completed reference answer key -- run it directly to see a
perfect score.
"""

CHANNELS = ["newsletter", "twitter", "instagram", "print_pullquote"]

# ---------------------------------------------------------------------------
# Exercise 1 -- Composition identification.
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

exercise_1_answers = {
    "base_voice_tweak": "shared_piece",
    "instagram_hashtag_rule": "isolated_piece",
    "base_length_cap": "shared_piece",
    "print_pullquote_style": "isolated_piece",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Versioning decision.
# ---------------------------------------------------------------------------
EXERCISE_2_ACTIONS = {
    "fix_typo_live": "Editing the deployed base template string directly to fix a typo, then leaving it as is.",
    "read_current_prompt_to_debug": "Reading the current live prompt's text to understand why a draft looked off, without changing anything.",
    "swap_channel_instruction_wording": "Changing the instagram block's wording to be more concise.",
    "roll_back_to_last_weeks_prompt": "Reverting the base template to exactly what it said last week, before this week's edit.",
}

exercise_2_answers = {
    "fix_typo_live": True,
    "read_current_prompt_to_debug": False,
    "swap_channel_instruction_wording": True,
    "roll_back_to_last_weeks_prompt": True,
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: coverage arithmetic)
# ---------------------------------------------------------------------------
exercise_3_min_cases = len(CHANNELS)  # 4 -- one per composed channel

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: diff-review checklist matching)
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

exercise_4_answers = {
    "diff_a": "output_contract_change",
    "diff_b": "weakened_guardrail",
    "diff_c": "cost_latency_impact",
    "diff_d": "instruction_priority_shift",
}

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: rollout sequencing)
# ---------------------------------------------------------------------------
exercise_5_order = [5, 20, 50, 100]

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: separation-of-concerns judgment)
# ---------------------------------------------------------------------------
EXERCISE_6_ITEMS = {
    "base_voice_instruction": "The base template's tone/voice instruction text.",
    "retry_logic_on_api_timeout": "The code that retries a failed API call to fetch the source article.",
    "instagram_hashtag_rule_text": "The instagram block's 'always include exactly 3 hashtags' instruction.",
    "http_request_handler": "The function that receives an incoming request and routes it to the right channel.",
    "required_disclaimer_text": "The exact, legally-reviewed disclaimer sentence for sponsored-content posts.",
}

exercise_6_answers = {
    "base_voice_instruction": True,
    "retry_logic_on_api_timeout": False,
    "instagram_hashtag_rule_text": True,
    "http_request_handler": False,
    "required_disclaimer_text": True,
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: method ordering)
# ---------------------------------------------------------------------------
exercise_7_order = ["b", "d", "c", "a"]

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness check)
# ---------------------------------------------------------------------------
REQUIRED_SAFEGUARDS = {
    "versioned",
    "composition_checked",
    "before_after_run",
    "diff_reviewed",
    "staged_rollout",
}

exercise_8_completed = set(REQUIRED_SAFEGUARDS)


# ===========================================================================
# Scoring harness -- identical to starter.py.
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
    print("Chapter 3 Exercises -- Score Report (REFERENCE SOLUTION)")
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
