from ai_helper import ask_gemini, ai_cost

complaint = "I was charged twice this month and my internet keeps dropping every evening."

prompts = {
    "1_zero_shot": "Classify this customer complaint: " + complaint,

    "2_role": "You are a telecom customer support analyst. Classify this customer complaint: " + complaint,

    "3_few_shot": """Classify customer complaints into: Billing, Network, Service, Other.

Example: "My bill shows a charge I don't recognize." -> Billing
Example: "No signal at my house since Monday." -> Network
Example: "The store staff was rude to me." -> Service

Complaint: """ + complaint,

    "4_format": "Classify this complaint into ONE or MORE of: Billing, Network, Service, Other. Reply with only the category names, comma separated. Complaint: " + complaint,
}

for name, prompt in prompts.items():
    resp = ask_gemini(prompt)
    print("=====", name, "=====")
    print(resp.text)
    print("Output tokens:", resp.usage_metadata.candidates_token_count)
    print()