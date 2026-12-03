from ai_helper import client

resp = client.models.embed_content(model="gemini-embedding-001", contents="refund")
numbers = resp.embeddings[0].values
print("Total numbers:", len(numbers))
print("First 5 numbers:", numbers[:5])