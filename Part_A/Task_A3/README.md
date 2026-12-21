# Task A3 — Reading JSON Data Safely

### Virtual Environment (venv)

A virtual environment is an isolated Python environment that maintains project-specific packages and dependencies without affecting the system-wide Python installation. It helps prevent dependency conflicts between projects.

### Why `.env` must be in `.gitignore`

The `.env` file often contains sensitive information such as API keys, passwords, and tokens. Adding it to `.gitignore` prevents Git from tracking it, reducing the risk of accidentally exposing secrets in a public repository.

Implements `spend_by_city(path)` to aggregate `spend` per `city` from `customers.json` (sorted highest to lowest) while handling missing files and invalid JSON without crashing[cite: 1].

## Install
Requires Python 3.10+ (standard library only; no extra packages required)[cite: 1]. Ensure `customers.json` is in the folder[cite: 1].

```powershell
python --version

RUN:
python task_a3.py

SAMPLE OUTPUT:
INPUT: CUSTOMERS = [
	{"name": "Arun", "city": "Chennai", "spend": 1200},
	{"name": "Priya", "city": "Bengaluru", "spend": 800},
	{"name": "Kiran", "city": "Chennai", "spend": 450},
	{"name": "Meena", "city": "Hyderabad", "spend": 900},
	{"name": "Rahul", "city": "Bengaluru", "spend": 300},
]
{'Chennai': 1650, 'Bengaluru': 1100, 'Hyderabad': 900}

Missing file test:
Error: Could not find 'missing.json'.

Invalid JSON test:
Error: 'broken.json' contains invalid JSON.