"""
test_chatbot.py
---------------
Automated test suite for the Financial Analysis Chatbot.
Verifies that every predefined query category returns a non-empty,
relevant response.

Run:
    python test_chatbot.py
"""

from chatbot_logic import simple_chatbot

TEST_CASES = [
    # (query, expected_keyword_in_response)
    ("What is Apple's total revenue?",                    "Apple"),
    ("What is Microsoft's total revenue for 2024?",       "Microsoft"),
    ("How has Tesla's net income changed?",               "Tesla"),
    ("Show me Apple's operating cash flow",               "Apple"),
    ("What are total assets for all companies?",          "Microsoft"),
    ("What are total liabilities for Tesla?",             "Tesla"),
    ("What is the net profit margin for Microsoft?",      "Microsoft"),
    ("What is Apple's debt ratio?",                       "Apple"),
    ("Compare all companies",                             "Microsoft"),
    ("Which company has the best net margin?",            "Winner"),
    ("help",                                              "Welcome"),
    ("What is net income for all companies?",             "Microsoft"),
    ("Show revenue growth",                               "Revenue"),
    ("What is tesla cash flow?",                          "Tesla"),
    ("random gibberish xyz",                              "not sure"),
]

PASS = "✅ PASS"
FAIL = "❌ FAIL"

def run_tests():
    passed = 0
    failed = 0
    print("\n" + "="*60)
    print("  FinBOT Test Suite")
    print("="*60)
    for query, expected in TEST_CASES:
        response = simple_chatbot(query)
        ok = expected.lower() in response.lower()
        status = PASS if ok else FAIL
        print(f"{status}  [{query[:45]:<46}]")
        if not ok:
            print(f"       Expected '{expected}' in response.")
            print(f"       Got: {response[:120]}…")
            failed += 1
        else:
            passed += 1

    print("="*60)
    print(f"  Results: {passed} passed, {failed} failed out of {len(TEST_CASES)} tests")
    print("="*60 + "\n")
    return failed == 0

if __name__ == "__main__":
    ok = run_tests()
    raise SystemExit(0 if ok else 1)
