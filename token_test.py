import os 
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

text = "Hi team, the monthly churn report for the North and South regions is delayed by two days because the billing data refresh failed on Friday. I will share the updated numbers by Thursday morning. Thanks, Yashwanth"

resp =client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Summarize this in one sentence "+ text,
)

print(resp.text)
print("Input tokens:", resp.usage_metadata.prompt_token_count)
print("Output tokens:", resp.usage_metadata.candidates_token_count)

input_tokens = resp.usage_metadata.prompt_token_count
output_tokens = resp.usage_metadata.candidates_token_count

input_price = 0.30
output_price = 2.50

cost_one = (input_tokens * input_price + output_tokens * output_price) / 1000000

print("Cost for 1 email: $", cost_one)
print("Cost for 10,000 emails: $", cost_one * 10000)