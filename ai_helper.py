import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])


def ask_gemini(prompt):
    resp = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return resp


def ai_cost(resp):
    input_tokens = resp.usage_metadata.prompt_token_count
    output_tokens = resp.usage_metadata.candidates_token_count
    return (input_tokens * 0.30 + output_tokens * 2.50) / 1000000