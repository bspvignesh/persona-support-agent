import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

def generate_handoff_summary(
    user_query,
    persona,
    context_chunks
):

    return {
        "persona": persona,
        "issue": user_query,
        "documents_used": [
            item["source"]
            for item in context_chunks
        ],
        "confidence_score": max(
            [
                item["score"]
                for item in context_chunks
            ],
            default=0.0
        ),
        "recommended_action":
        "Human review required."
    }


def generate_adaptive_response(
    user_query,
    persona,
    context_chunks
):

    confidence_threshold = 0.45

    best_score = max(
        [
            item["score"]
            for item in context_chunks
        ],
        default=0.0
    )

    # --------------------------
    # Escalation
    # --------------------------

    if (
        not context_chunks
        or best_score < confidence_threshold
    ):

        return {
            "escalated": True,
            "response": None,
            "handoff_summary":
            generate_handoff_summary(
                user_query,
                persona,
                context_chunks
            )
        }

    # --------------------------
    # Persona Prompt
    # --------------------------

    if persona == "Technical Expert":

        persona_prompt = """
You are a Senior Technical Support Engineer.

Provide:

- Root cause
- Technical explanation
- Configuration details
- Troubleshooting steps

Use ONLY context.
"""

    elif persona == "Frustrated User":

        persona_prompt = """
You are an empathetic support specialist.

Provide:

- Acknowledgement
- Reassurance
- Simple steps
- Friendly tone

Use ONLY context.
"""

    else:

        persona_prompt = """
You are a Customer Success Manager.

Provide:

- Business impact
- Resolution estimate
- Concise answer

Avoid technical jargon.

Use ONLY context.
"""

    context = "\n\n".join(

        [
            f"Source: {item['source']}\n{item['text']}"
            for item in context_chunks
        ]

    )

    system_prompt = f"""
{persona_prompt}

Context:
{context}

Never answer outside the context.
"""

    try:

        client = genai.Client(
            api_key=os.getenv(
                "GEMINI_API_KEY"
            )
        )

        response = (
            client.models.generate_content(
                model="gemini-2.5-flash",
                contents=user_query,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=0.2
                )
            )
        )

        return {
            "escalated": False,
            "response": response.text,
            "handoff_summary": None
        }

    except Exception as e:

        print(
            "Generation Error:",
            e
        )

        return {
            "escalated": True,
            "response": None,
            "handoff_summary":
            generate_handoff_summary(
                user_query,
                persona,
                context_chunks
            )
        }


# ---------------------------------------
# Compatibility Wrapper
# ---------------------------------------

def generate_response(
    query,
    persona,
    docs
):

    return generate_adaptive_response(
        query,
        persona,
        docs
    )