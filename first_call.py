import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

resp = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain what is RAG and how it works in simple terms.",
)
print(resp.text)
print(resp.usage_metadata)