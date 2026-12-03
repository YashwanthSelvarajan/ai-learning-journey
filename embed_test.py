import numpy as np
from ai_helper import client

with open("zentora_handbook.txt", encoding="utf-8") as f:
    text = f.read()
chunks = text.split("\n\n")

MODEL = "gemini-embedding-001"


def embed(texts):
    resp = client.models.embed_content(model=MODEL, contents=texts)
    vectors = []
    for e in resp.embeddings:
        vectors.append(e.values)
    return vectors


def similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


chunk_vectors = embed(chunks)
print("Chunks:", len(chunks))
print("Numbers per chunk:", len(chunk_vectors[0]))
print()

questions = [
    "I want my money back for a wrong charge",
    "My wifi has been dead for two days",
    "How do I stop my subscription?",
]

for question in questions:
    q_vector = embed([question])[0]

    scores = []
    for chunk, vector in zip(chunks, chunk_vectors):
        scores.append((similarity(q_vector, vector), chunk))
    scores.sort(reverse=True)

    print("=====", question, "=====")
    for score, chunk in scores[:2]:
        print(round(score, 3), "->", chunk[:50])
    print()