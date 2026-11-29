# Week 1 — Lab notes

## Day 0 (Sat Nov 28) — Setup + first API call

**What I did:** Installed Python 3.13, VS Code, Git. Set up a project with a
virtual environment and made my first call to Gemini from Python.

**What broke:** `gemini-flash-latest` returned a 404 "model not found" error.
A newer model also seemed to hang for a long time.

**How I fixed it:** Wrote a small script to list the available models and
picked one that exists. Learned to read the last lines of an error first.

**What surprised me:** The model used ~560–930 "thinking" tokens before
answering, much more than the answer itself (75–580 tokens).

**Next:** Token cost table, testing 5 different kinds of input. 


## Day 1 – Token cost experiment

**What I did:**
Built token_test.py. It sends a text to Gemini 3.5 Flash-Lite, asks for a
one-sentence summary, and prints input tokens, output tokens and cost.

**Results:**
| Text | Input tokens | Output tokens |
|---|---|---|
| Short email (1 line) | 18 | 10 |
| Longer email (3 lines) | 49 | 35 |

Cost for 1 email: $0.0001 → 10,000 emails: about $1.02
(Pricing: $0.30 input / $2.50 output per 1M tokens, paid tier)

**What broke:**
- gemini-3.8-flash gave 503 UNAVAILABLE (high demand). Switched to 3.5-flash-lite.
- I typed Python code into the terminal by mistake. Learned: code goes in the
  file, terminal is only for commands.

**What I learned:**
- A token is a small piece of a word. 1 word ≈ 1.3 tokens.
- Output tokens cost ~8x more than input tokens.
- Free tier data can be used by Google, so no real company data on free tier.

**Next:** Try 5 different types of text (SQL, CSV, tweet...) and compare tokens.
