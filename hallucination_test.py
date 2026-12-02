from ai_helper import ask_gemini

questions = {
    "fake_company": "Who is the CEO of Zentora Telecom and what year was it founded?",
    "fake_paper": "Summarize the 2021 research paper 'Deep Churn Graphs for Telecom' by Dr. Meera Iyer.",
    "real_fact": "What is the capital of Japan?",
}

careful = " If you are not sure, or if this does not exist, just say 'I don't know'. Answer in 2 sentences max."

for name, question in questions.items():
    normal_answer = ask_gemini(question)
    careful_answer = ask_gemini(question + careful)

    print("=====", name, "=====")
    print("NORMAL:", normal_answer.text)
    print()
    print("CAREFUL:", careful_answer.text)
    print()