# Task A1 — Text Cleaning Function

Implements `clean_text(text)` to normalize strings by trimming whitespace, lowercasing, removing punctuation (`. , ! ? ; : ' "`), and collapsing repeated spaces.

## Install
Requires Python 3.10+ (standard library only; no extra packages required).

```powershell
python --version

RUN:
python word strip.py

SAMPLE OUTPUT:
Input:  "  Hello,   World!!  Welcome to   AI.  "
Output: "hello world welcome to ai"