import json

def generate_handoff(
    persona,
    issue,
    sources,
    history
):

    return {
        "persona": persona,
        "issue": issue,
        "documents_used": sources,
        "conversation_history": history,
        "recommended_action": "Human review required"
    }