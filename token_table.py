import os
import pandas as pd
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

samples = {
    "tweet": "Just finished my first Python script that talks to an AI model. Small step, but it works!",
    "sql": "SELECT region, SUM(revenue) AS total FROM sales WHERE year = 2026 GROUP BY region ORDER BY total DESC;",
    "email": "Hi team, the monthly churn report is delayed by two days because the billing data refresh failed. I will share the numbers by Thursday.",
    "csv": "month,region,revenue\nJan,North,120000\nJan,South,98000\nFeb,North,131000\nFeb,South,102000",
    "report": "Customer churn increased by 3 percent in Q3, mainly in the South region. Most customers who left had more than two billing complaints in the last six months. We recommend a faster complaint resolution process and a loyalty discount for long-term customers.",
}

rows = []

for name, text in samples.items():
    resp = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Summarize this in one sentence: " + text,
    )
    input_tokens = resp.usage_metadata.prompt_token_count
    output_tokens = resp.usage_metadata.candidates_token_count
    cost = (input_tokens * 0.30 + output_tokens * 2.50) / 1000000

    rows.append({
        "text": name,
        "characters": len(text),
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cost_10k_calls": cost * 10000,
    })
    print(name, "done")

df = pd.DataFrame(rows)
print(df)
df.to_csv("token_table.csv", index=False)