"""
Chapter 2 Practice Bank: System Design for LLM-Powered Features -- REFERENCE SOLUTION

See starter.py for the full scenario descriptions and instructions.
"""

scenario_1_answer = "sync"
scenario_2_answer = "code"
scenario_3_answer = "rag"
scenario_4_answer = "fine-tune"
scenario_5_answer = "no"
scenario_6_answer = "a"
scenario_7_answer = "b"
scenario_8_answer = "overscoped"


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Ashford Parcel)", scenario_1_answer.strip().lower() == "sync", 1))
    results.append(("Scenario 2 (Bellwood Health Clinic)", scenario_2_answer.strip().lower() == "code", 1))
    results.append(("Scenario 3 (Cranmoor Legal Aid)", scenario_3_answer.strip().lower() == "rag", 1))
    results.append(("Scenario 4 (Windmere Retail)", scenario_4_answer.strip().lower() == "fine-tune", 1))
    results.append(("Scenario 5 (Oakstead Credit Union, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Pinehaven Telecom, judgment)", scenario_6_answer.strip().lower() == "a", 1))
    results.append(("Scenario 7 (Rosewick Manufacturing)", scenario_7_answer.strip().lower() == "b", 1))
    results.append(("Scenario 8 (Talbridge University)", scenario_8_answer.strip().lower() == "overscoped", 1))
    return results


def main():
    print("Chapter 2 Practice Bank -- Score Report (REFERENCE SOLUTION)")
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
