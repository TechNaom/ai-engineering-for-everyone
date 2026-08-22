"""
Chapter 5 Practice Bank: Building an Evaluation Harness -- REFERENCE SOLUTION

See starter.py for the full scenario descriptions and instructions.
"""

scenario_1_answer = "redundant"
scenario_2_answer = "non_deterministic"
scenario_3_answer = "smoke_test"
scenario_4_answer = "yes"
scenario_5_answer = False
scenario_6_answer = "no"
scenario_7_answer = 20
scenario_8_order = ["x", "z", "y", "w"]


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Fairhaven Municipal Water Utility)", scenario_1_answer.strip().lower() == "redundant", 1))
    results.append(("Scenario 2 (Briarcliff Dental Group)", scenario_2_answer.strip().lower() == "non_deterministic", 1))
    results.append(("Scenario 3 (Kestrel Peak Ski Resort)", scenario_3_answer.strip().lower() == "smoke_test", 1))
    results.append(("Scenario 4 (Oldfield Grain Exchange)", scenario_4_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 5 (Thistledown Home Health)", scenario_5_answer is False, 1))
    results.append(("Scenario 6 (Marchbanks Legal Aid Clinic, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Corvid Bay Logistics)", scenario_7_answer == 20, 1))
    results.append(("Scenario 8 (Elmsworth Community College)", [x.strip().lower() for x in scenario_8_order] == ["x", "z", "y", "w"], 1))
    return results


def main():
    print("Chapter 5 Practice Bank -- Score Report (REFERENCE SOLUTION)")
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
