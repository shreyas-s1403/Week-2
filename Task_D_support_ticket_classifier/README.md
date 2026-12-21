<<<<<<< HEAD
# Week1-Tasks
Internship Tasks Given in Week 1
=======
# Support Ticket Classifier (Part D)

A mini web application that classifies customer support messages using the Gemini API and returns structured JSON containing the **category**, **sentiment**, and a polite **reply** (at most 2 sentences). Built with Python and Streamlit.

## Features

* **Structured Classification:** Classifies messages into `billing`, `technical`, or `general`.
* **Sentiment Analysis:** Detects sentiment as `positive`, `neutral`, or `negative`.
* **Polite Auto-Reply:** Generates a customer-ready reply of at most 2 sentences.
* **Schema Enforcement:** Uses Gemini's `responseMimeType` and `responseSchema` to enforce valid JSON output.
* **Secure Configuration:** Reads `GEMINI_API_KEY` from environment variables or a `.env` file via `python-dotenv`.
* **Graceful Error Handling:** Validates API responses, JSON structure, enum values, and reply length without crashing the Streamlit UI.

## Project Structure

```text
part_d/
├── app.py            # Streamlit user interface
├── classifier.py     # Gemini API client, schema enforcement, and validation
├── .env              # Local environment variables (do not commit to Git)
└── screenshots/      # Test run screenshots
```

## Prerequisites

* Python 3.10 or later
* A valid Gemini API key

## Installation

1. **Navigate to the project folder:**
   ```bash
   cd part_d
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # On Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # On macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install streamlit requests python-dotenv
   ```

## Configuration

Create a `.env` file in the `part_d/` folder and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

## How to Run

Start the Streamlit application:

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## Sample Output & Test Cases

Tested with the three required messages:

### 1. Billing Inquiry
**Input:** `"I was charged twice this month, please refund."`

**Output:**
```json
{
  "category": "billing",
  "sentiment": "negative",
  "reply": "I am sorry to hear about the duplicate charge. I have flagged this for our billing team so they can review and process your refund right away."
}
```
![Billing test case](screenshots/billing.png)

### 2. Technical Issue
**Input:** `"The app crashes every time I upload a photo."`

**Output:**
```json
{
  "category": "technical",
  "sentiment": "negative",
  "reply": "I apologize for the trouble with photo uploads. Our technical team is looking into this crash, and sharing your device and OS version can help speed it up."
}
```
![Technical test case](screenshots/technical.png)

### 3. General Question
**Input:** `"Do you have an office in Chennai?"`

**Output:**
```json
{
  "category": "general",
  "sentiment": "neutral",
  "reply": "Yes, we can help check our current office availability in Chennai. Please share if you need an in-person visit so we can point you to the right team."
}
```
![General test case](screenshots/general.png)

## Error Handling

* **Missing API Key:** Raises a `ValueError` if `GEMINI_API_KEY` is not set.
* **API / HTTP Errors:** Raises a `RuntimeError` with the HTTP status code and error message if the Gemini API call fails or times out (30s timeout).
* **Validation Errors:** Catches invalid JSON, unexpected `category`/`sentiment` values, non-string replies, or replies exceeding 2 sentences, displaying a clear error message in the UI via `st.error()`.
>>>>>>> 2f171ac (Week 1 Task D)
