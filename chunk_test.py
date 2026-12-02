from ai_helper import ask_gemini, ai_cost

with open("zentora_handbook.txt", encoding="utf-8") as f:
    text = f.read()

chunks = text.split("\n\n")
print("Total chunks:", len(chunks))


def find_best_chunks(question, chunks, top_n=2):
    words = question.lower().split()
    scored = []
    for chunk in chunks:
        score = 0
        for word in words:
            word = word.strip("?.,")
            if len(word) > 3 and word in chunk.lower():
                score = score + 1
        scored.append((score, chunk))
    scored.sort(reverse=True)

    best = []
    for score, chunk in scored[:top_n]:
        best.append(chunk)
    return best


questions = [
    "What is the late fee if I pay after the due date?",
    "How many days do I have to return equipment after cancelling?",
    "Do you offer free international roaming?",
]

for question in questions:
    best = find_best_chunks(question, chunks)
    selected = "\n\n".join(best)

    rules = """Answer using ONLY the document below.
If the answer is not in the document, say "Not in the document".

Document:
"""
    small_prompt = rules + selected + "\n\nQuestion: " + question
    full_prompt = rules + text + "\n\nQuestion: " + question

    small = ask_gemini(small_prompt)
    full = ask_gemini(full_prompt)

    print("=====", question, "=====")
    print("CHUNKS SENT:", len(best))
    print("ANSWER:", small.text)
    print("Input tokens (chunks):", small.usage_metadata.prompt_token_count)
    print("Input tokens (full doc):", full.usage_metadata.prompt_token_count)
    print()