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