# Task A2 — Word Frequency

Implements `count_words(text)` (using `clean_text`) and `top_words(text, n)` to return the top `n` `(word, count)` pairs sorted descending[cite: 1].

## Install
Requires Python 3.10+ (standard library only; no extra packages required)[cite: 1].

```powershell
python --version

RUN:
python task_a2.py

SAMPLE OUTPUT:
top_words("AI is fun and AI is new and AI is here", 2)
-> [('ai', 3), ('is', 3)]