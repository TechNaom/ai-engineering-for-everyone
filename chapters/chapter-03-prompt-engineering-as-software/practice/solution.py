"""
Chapter 3 Practice Bank: Prompt Engineering as Software -- REFERENCE SOLUTION

See starter.py for the full scenario descriptions and instructions.
"""

scenario_1_answer = "yes"
scenario_2_answer = "yes"
scenario_3_answer = "all"
scenario_4_answer = "weakened_guardrail"
scenario_5_answer = "no"
scenario_6_answer = "no"
scenario_7_answer = 6
scenario_8_answer = "c"


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Ferncroft Veterinary Clinics)", scenario_1_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 2 (Bramhall Home Services)", scenario_2_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 3 (Coldwater Kayak Co.)", scenario_3_answer.strip().lower() == "all", 1))
    results.append(("Scenario 4 (Instep Footwear)", scenario_4_answer.strip().lower() == "weakened_guardrail", 1))
    results.append(("Scenario 5 (Nettlewood Nonprofit Alliance, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Sparrow Ridge Gaming, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Vantage Point Automotive)", scenario_7_answer == 6, 1))
    results.append(("Scenario 8 (Marrow & Finch Bakery Co.)", scenario_8_answer.strip().lower() == "c", 1))
    return results


def main():
    print("Chapter 3 Practice Bank -- Score Report (REFERENCE SOLUTION)")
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
