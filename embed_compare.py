import numpy as np
from ai_helper import client


def get_numbers(text):
    resp = client.models.embed_content(model="gemini-embedding-001", contents=text)
    return np.array(resp.embeddings[0].values)


def closeness(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


refund = get_numbers("refund")
money_back = get_numbers("I want my money back")
wifi = get_numbers("my wifi is not working")

print("refund vs money back:", round(closeness(refund, money_back), 3))
print("refund vs wifi:", round(closeness(refund, wifi), 3)) 