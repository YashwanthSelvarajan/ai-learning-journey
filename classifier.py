import pandas as pd
from ai_helper import ask_gemini, ai_cost

df = pd.read_csv("complaints.csv")


def classify(complaint):
    prompt = """Classify the customer complaint into one or more of: Billing, Network, Service, Other.
Reply with only the category names, comma separated.

Example: "My bill shows a charge I don't recognize." -> Billing
Example: "No signal at my house since Monday." -> Network
Example: "The store staff was rude to me." -> Service
Example: "How do I update my email address?" -> Other

Complaint: """ + complaint
    resp = ask_gemini(prompt)
    return resp.text.strip(), ai_cost(resp)


categories = []
costs = []

for complaint in df["complaint"]:
    category, cost = classify(complaint)
    categories.append(category)
    costs.append(cost)
    print(category, "<-", complaint)

df["category"] = categories
df["cost"] = costs
df.to_csv("classified_complaints.csv", index=False)

print()
print(df["category"].value_counts())
print("Total cost for", len(df), "complaints: $", round(sum(costs), 6))
print("Cost for 100,000 complaints: $", round(sum(costs) / len(df) * 100000, 2))

matches = []
for expected, category in zip(df["expected"], df["category"]):
    matches.append(expected in category)

df["match"] = matches
df.to_csv("classified_complaints.csv", index=False)

accuracy = sum(matches) / len(matches) * 100
print()
print("Accuracy:", accuracy, "%")
print()
print("Mismatches:")
print(df[df["match"] == False][["complaint", "expected", "category"]])