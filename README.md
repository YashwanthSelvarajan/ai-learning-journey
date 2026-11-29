## Project: Customer Complaint Classifier
Uses Gemini to sort telecom customer complaints into Billing, Network, Service or Other.

**How it works**
1. Reads complaints from `complaints.csv`
2. Uses a few-shot + strict-format prompt to classify each one
3. Saves results to `classified_complaints.csv`
4. Checks accuracy against my own labels

**Results**
- Accuracy: 90% on 10 sample complaints (the one miss was actually a labeling question on my side)
- Cost: about $3.51 for 100,000 complaints (Gemini 3.5 Flash-Lite)

## Experiments
- `token_table.py`: which kinds of text use the most tokens (CSV used more than a longer email)
- `prompt_test.py`: same report, 3 prompt lengths (the long prompt cost ~55x more)
- `prompt_styles.py`: zero-shot vs role vs few-shot vs format (format answer used 3 tokens vs 225)

## Tools
Python, pandas, Google Gemini API, VS Code, Git

*All data is sample data written by me. No real customer data.*