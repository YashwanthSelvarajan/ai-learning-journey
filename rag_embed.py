import numpy as np
from ai_helper import client, ask_gemini

with open("zentora_handbook.txt", encoding="utf-8") as f:
    text = f.read()
chunks = text.split("\n\n")


def embed_many(texts):
    resp = client.models.embed_content(model="gemini-embedding-001", contents=texts)
    vectors = []
    for e in resp.embeddings:
        vectors.append(np.array(e.values))
    return vectors


def closeness(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


chunk_vectors = embed_many(chunks)


def find_best_chunks(question, top_n=2):
    q_vector = embed_many([question])[0]
    scored = []
    for chunk, vector in zip(chunks, chunk_vectors):
        scored.append((closeness(q_vector, vector), chunk))
    scored.sort(reverse=True)

    best = []
    for score, chunk in scored[:top_n]:
        best.append(chunk)
    return best


def answer(question):
    best = find_best_chunks(question)
    prompt = """Answer using ONLY the document below.
If the answer is not in the document, say "Not in the document".

Document:
""" + "\n\n".join(best) + "\n\nQuestion: " + question
    return ask_gemini(prompt)


questions = [
    "I want my money back for a wrong charge",
    "My wifi has been dead for two days, what compensation do I get?",
    "How do I stop my subscription?",
    "Do you offer free international roaming?",
]

for question in questions:
    resp = answer(question)
    print("Q:", question)
    print("A:", resp.text)
    print()