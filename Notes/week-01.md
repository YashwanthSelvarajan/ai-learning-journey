# Week 1 Lab Notes

## Day 1 notes

### Concepts learned
- AI > ML > Deep Learning > Generative AI > LLMs (each one sits inside the previous one).
- ML works best on structured/tabular data. Deep learning is used for unstructured data (images, audio, text).
- ChatGPT, Claude and Gemini are apps. The models behind them are different things.
- Parameters are the numbers a model learns during training. Example: Llama 2 70B has 70 billion parameters, about 140 GB at 2 bytes each.
- Tokens are small pieces of text (about 1.3 tokens per word). Numbers and commas create more tokens.
- Output tokens cost about 8x more than input tokens.

### Setup
- Python virtual environment (`.venv`), API key stored in `.env` (never pushed to GitHub, listed in `.gitignore`).
- Used the Gemini API with model `gemini-3.5-flash-lite`.
- Free tier data can be used by Google to improve products, so only fake/sample data is used.

### Experiment: First Gemini call (`first_call.py`)
- Connected to the Gemini API from Python and printed the reply.
- `load_dotenv()` loads the API key from `.env`. `genai.Client(...)` creates the connection.

### Experiment: Token cost (`token_test.py`)
- Read input and output token counts from `resp.usage_metadata`.
- Cost formula: (input_tokens x 0.30 + output_tokens x 2.50) / 1,000,000.
- Short text: 18 input / 10 output tokens. Long text: 49 input / 35 output tokens.
- About $0.0001 per call, about $1.02 for 10,000 calls.

### Experiment: Token table (`token_table.py`)
- Tested 5 text types (tweet, SQL, email, CSV, report) and saved results to `token_table.csv` with pandas.
- Input tokens: tweet 28, SQL 35, email 35, CSV 56, report 58.
- Cost per 10k calls: between about $0.51 and $1.05.

### Python learned
- `import` and `from ... import`, variables, `print`
- Lists `[]`, dictionaries `{}`, `for` loops, indentation
- `.items()`, `.keys()`, `.values()`, `.append()`
- pandas: `DataFrame`, `read_csv`, `to_csv(index=False)`

### What broke
- Typed Python code in the PowerShell terminal. Code goes in the editor, the terminal is only for commands.
- Model `gemini-3.8-flash` gave 503 UNAVAILABLE (high demand). Switched to `gemini-3.5-flash-lite`.
- Print line was outside the loop, so only one row printed. Fixed the indentation.
- Edited a file on the GitHub website, which caused a Git divergence and a merge. Rule: edit only in VS Code.

---

## Day 1 notes (part 2)

### Experiment: Prompt length vs cost (`prompt_test.py`)
- Same report, three instructions: short, normal, long.
- Output tokens: 12 / 38 / 1,061.
- Cost per 10k calls: $0.48 / $1.12 / $26.70. The long prompt was about 55x more expensive.
- The long answer also made up details (SLA, VIP tier, legacy database).
- Learning: prompt wording decides answer length, and length decides cost.

### What decides response length
- The prompt, the type of question, the hidden system prompt, training, the END token and max limits.
- Chat apps are subscription-based, so the company pays the token cost. That is why message limits exist.
- Long chats resend the full history as input tokens.

### Functions and my own module
- `def` and `return` (`function_practice.py`).
- Created `ai_helper.py` with `ask_gemini(prompt)` and `ai_cost(resp)` so I can reuse them with `from ai_helper import ...`.

### Experiment: Prompt styles (`prompt_styles.py`)
- Tested zero-shot, role, few-shot and format prompts on one complaint.
- Output tokens: role 225, few-shot 40, format 3 ("Billing, Network").
- Few-shot + format works best for automation: short, cheap and easy to read in code.

### Project: Customer Complaint Classifier (`classifier.py`)
- Data: 10 fake telecom complaints in `complaints.csv` with my own expected labels.
- Sorted each complaint into Billing, Network, Service or Other using a few-shot prompt.
- Checked accuracy by comparing AI labels with my labels.
- Result: 90% accuracy. Cost: $0.000351 for 10 complaints, about $3.51 for 100,000.
- The one mismatch (row 5) was my label mistake, the AI was right.
- Learning: label quality matters when measuring accuracy.
- Added a README to the repo with how it works and the results.

### Python learned
- Triple quotes, `.strip()`, `len`, `round`, `sum`, `zip`, `in`
- Boolean filter in pandas, `value_counts`
- Scientific notation in output (example: `5.89e-05`)

### Git learned
- Save is not commit, and commit is not sync. Commit, then Sync Changes.
- `__pycache__/` added to `.gitignore`.

---

## Day 2 notes

### Experiment: Hallucination test (`hallucination_test.py`)
- Asked Gemini about a fake company, a fake research paper, and a real fact (capital of Japan).
- Asked each question two ways: normal, and with "if you're not sure, say I don't know".
- Result: the model did not make up answers for the fake ones, but the normal replies were long and chatty. The careful version gave a short "I don't know". Both gave "Tokyo" for the real fact.
- Learning: a small instruction in the prompt makes answers safer, shorter and cheaper.

### Experiment: RAG demo (`rag_test.py`)
- Made a fake company policy file (`zentora_policy.txt`).
- Asked two questions with and without the document.
- Without the document, the AI could not answer (it asked which company I meant).
- With the document, it gave the exact answer (14 days, Billing Manager), and said "Not in the document" when the answer was missing.
- Cost: about $0.0001 per call.
- Learning: giving the AI the right document plus "answer only from this" stops it from guessing.
- Limit: I sent the whole document in the prompt. For big documents I need to split it into chunks and send only the relevant ones.

### What broke
- `python hallucination_test.py` said "No such file or directory". The file was inside the Notes folder. Moved it to the main folder and it worked.

### Python / tools learned
- Opening a file: `with open("file.txt", encoding="utf-8") as f:` and `f.read()`
- Joining text with `+` to build a prompt from instruction + document + question
- A script only runs from the folder where the file is