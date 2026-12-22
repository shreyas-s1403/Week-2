
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()


def classify_ticket(message):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing")

    response = requests.post(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-helium:generateContent",
        headers={
            "x-goog-api-key": api_key,
            "Content-Type": "application/json"
        },
        json={
            "systemInstruction": {
                "parts": [{
                    "text": (
                        "Classify customer support messages. Return JSON with "
                        "category (billing, technical, or general), sentiment "
                        "(positive, neutral, or negative), and a polite reply "
                        "of at most 2 sentences."
                    )
                }]
            },
            "contents": [
                {"parts": [{"text": message}]}
            ],
            "generationConfig": {
                "responseMimeType": "application/json",
                "responseSchema": {
                    "type": "OBJECT",
                    "properties": {
                        "category": {
                            "type": "STRING",
                            "enum": ["billing", "technical", "general"]
                        },
                        "sentiment": {
                            "type": "STRING",
                            "enum": ["positive", "neutral", "negative"]
                        },
                        "reply": {"type": "STRING"}
                    },
                    "required": ["category", "sentiment", "reply"]
                }
            }
        },
        timeout=30
    )

    if not response.ok:
        try:
            error_body = response.json()
            error_message = error_body.get("error", {}).get("message", response.text)
        except ValueError:
            error_message = response.text
        raise RuntimeError(
            f"Gemini API request failed ({response.status_code}): {error_message}"
        )

    result = response.json()
    output = result["candidates"][0]["content"]["parts"][0]["text"]
    data = json.loads(output)

    if data["category"] not in ["billing", "technical", "general"]:
        raise ValueError("Invalid category")

    if data["sentiment"] not in ["positive", "neutral", "negative"]:
        raise ValueError("Invalid sentiment")

    if not isinstance(data["reply"], str):
        raise ValueError("Invalid reply")

    if len(data["reply"].split(". ")) > 2:
        raise ValueError("Reply exceeds 2 sentences")

    return data
