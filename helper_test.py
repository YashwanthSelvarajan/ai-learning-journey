from ai_helper import ask_gemini, ai_cost

resp = ask_gemini("What is customer churn? Answer in one sentence.")
print(resp.text)
print("Cost: $", round(ai_cost(resp), 7))