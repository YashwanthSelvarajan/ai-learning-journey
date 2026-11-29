import os
import pandas as pd
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

report = "Customer churn increased by 3 percent in Q3, mainly in the South region. Most customers who left had more than two billing complaints in the last six months. We recommend a faster complaint resolution process and a loyalty discount for long-term customers."

prompts = {
    "short": "Summarize this in under 10 words: ",
    "normal": "Summarize this in one sentence: ",
    "long": "Explain this in detail with recommendations: ",
}

rows = []

for name, instruction in prompts.items():
    resp = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=instruction + report,
    )
    input_tokens = resp.usage_metadata.prompt_token_count
    output_tokens = resp.usage_metadata.candidates_token_count
    cost = (input_tokens * 0.30 + output_tokens * 2.50) / 1000000

    rows.append({
        "prompt": name,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cost_10k_calls": cost * 10000,
    })
    print("---", name, "---")
    print(resp.text)

df = pd.DataFrame(rows)
print(df)
df.to_csv("prompt_test.csv", index=False)