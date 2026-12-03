from rag_embed import answer

import time

def safe_answer(question):
    for attempt in range(4):
        try:
            return answer(question).text
        except Exception:
            print("   server busy, waiting 10 seconds...")
            time.sleep(10)
    return "ERROR: no answer"

tests = [
    ("I want my money back for a wrong charge", "14 days"),
    ("How long until I get my refund?", "5 business days"),
    ("i wnat my mony bak", "14 days"),
    ("My wifi has been dead for two days", "$5"),
    ("My wifi has been dead for two days, what compensation do I get?", "$5"),
    ("How do I stop my subscription?", "30 days"),
    ("Is there a fee if I send my equipment back late?", "$50"),
    ("I paid my bill late, what happens?", "$10"),
    ("Do you offer free international roaming?", "Not in the document"),
    ("What is the capital of France?", "Not in the document"),
]

passed = 0
for question, expected in tests:
    reply = safe_answer(question)
    ok = expected.lower() in reply.lower()
    if ok:
        passed = passed + 1
    print("PASS" if ok else "FAIL", "|", question)
    if not ok:
        print("   expected:", expected)
        print("   got:     ", reply)

print()
print("Score:", passed, "/", len(tests))