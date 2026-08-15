"""
Chapter 4 Practice Bank: Structured Output and Tool-Calling Contracts -- REFERENCE SOLUTION

See starter.py for the full scenario descriptions and instructions.
"""

scenario_1_answer = "no"
scenario_2_answer = "yes"
scenario_3_answer = "semantic_error"
scenario_4_answer = "yes"
scenario_5_answer = "no"
scenario_6_answer = "no"
scenario_7_answer = 2
scenario_8_answer = 7


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Cattleman's Ridge Veterinary Supply)", scenario_1_answer.strip().lower() == "no", 1))
    results.append(("Scenario 2 (Ashgrove Property Management)", scenario_2_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 3 (Pinnacle Fitness Studios)", scenario_3_answer.strip().lower() == "semantic_error", 1))
    results.append(("Scenario 4 (Redshaw Auto Parts)", scenario_4_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 5 (Colby Creek Software, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Fenwick Legal Services, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Openfield Agriculture Co-op)", scenario_7_answer == 2, 1))
    results.append(("Scenario 8 (Twin Rivers Grain Cooperative)", scenario_8_answer == 7, 1))
    return results


def main():
    print("Chapter 4 Practice Bank -- Score Report (REFERENCE SOLUTION)")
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
