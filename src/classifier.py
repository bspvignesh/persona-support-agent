import os
import json

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def classify_persona(message):

    text = message.lower()

    # -----------------------------------
    # Frustrated User Rules
    # -----------------------------------

    frustrated_keywords = [
        "nothing works",
        "tried everything",
        "frustrated",
        "angry",
        "issue",
        "urgent",
        "immediately",
        "not working",
        "still not working",
        "broken",
        "failed",
        "reset",
        "5 times",
        "help me"
    ]

    if any(word in text for word in frustrated_keywords):

        return {
            "persona": "Frustrated User",
            "confidence": 0.95,
            "reason": "Detected emotional/frustrated language"
        }

    # -----------------------------------
    # Business Executive Rules
    # -----------------------------------

    executive_keywords = [
        "business",
        "operations",
        "impact",
        "roi",
        "revenue",
        "timeline",
        "downtime",
        "executive",
        "stakeholders",
        "customers",
        "when will it be resolved"
    ]

    if any(word in text for word in executive_keywords):

        return {
            "persona": "Business Executive",
            "confidence": 0.95,
            "reason": "Detected business-focused language"
        }

    # -----------------------------------
    # Technical Expert Rules
    # -----------------------------------

    technical_keywords = [
        "api",
        "token",
        "401",
        "403",
        "500",
        "logs",
        "endpoint",
        "authentication",
        "authorization",
        "webhook",
        "json",
        "sdk",
        "configuration",
        "integration"
    ]

    if any(word in text for word in technical_keywords):

        return {
            "persona": "Technical Expert",
            "confidence": 0.95,
            "reason": "Detected technical terminology"
        }

    # -----------------------------------
    # Gemini Fallback
    # -----------------------------------

    prompt = f"""
Classify this support message.

Return ONLY JSON:

{{
    "persona":"",
    "confidence":0.0,
    "reason":""
}}

Message:
{text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    try:

        cleaned = (
            response.text
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        return json.loads(cleaned)

    except:

        return {
            "persona": "Technical Expert",
            "confidence": 0.50,
            "reason": "Fallback classification"
        }