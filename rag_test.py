from ai_helper import ask_gemini, ai_cost

with open("zentora_policy.txt", encoding="utf-8") as f:
    policy = f.read()

questions = [
    "How many days do I have to ask for a refund, and who approves it?",
    "Do you offer free international roaming?",
]

for question in questions:
    plain = ask_gemini(question)

    prompt = """Answer the question using ONLY the document below.
If the answer is not in the document, say "Not in the document".

Document:
""" + policy + """

Question: """ + question

    grounded = ask_gemini(prompt)

    print("=====", question, "=====")
    print("WITHOUT DOCUMENT:", plain.text)
    print()
    print("WITH DOCUMENT:", grounded.text)
    print("Cost: $", round(ai_cost(grounded), 7))
    print()