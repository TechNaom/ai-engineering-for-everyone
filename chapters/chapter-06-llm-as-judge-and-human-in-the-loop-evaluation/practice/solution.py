"""
Chapter 6 Practice Bank: LLM-as-Judge and Human-in-the-Loop Evaluation
-- REFERENCE SOLUTION

See starter.py for the full scenario descriptions and instructions.
"""

scenario_1_answer = "non_deterministic"
scenario_2_answer = "self_preference"
scenario_3_answer = "position"
scenario_4_answer = "verbosity"
scenario_5_answer = "drift"
scenario_6_answer = "no"
scenario_7_answer = 70
scenario_8_order = ["x", "z", "w", "y"]


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Millbrook Public Library)", scenario_1_answer.strip().lower() == "non_deterministic", 1))
    results.append(("Scenario 2 (Sunderland Youth Soccer League)", scenario_2_answer.strip().lower() == "self_preference", 1))
    results.append(("Scenario 3 (Foxglove Botanical Gardens)", scenario_3_answer.strip().lower() == "position", 1))
    results.append(("Scenario 4 (Emberton Radio Network)", scenario_4_answer.strip().lower() == "verbosity", 1))
    results.append(("Scenario 5 (Woodmere Senior Living)", scenario_5_answer.strip().lower() == "drift", 1))
    results.append(("Scenario 6 (Quarrytown Auto Auction, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Gantry Freight Brokers)", scenario_7_answer == 70, 1))
    results.append(("Scenario 8 (Blythedale Museum of Natural History)", [x.strip().lower() for x in scenario_8_order] == ["x", "z", "w", "y"], 1))
    return results


def main():
    print("Chapter 6 Practice Bank -- Score Report (REFERENCE SOLUTION)")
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
