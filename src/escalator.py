from src.config import (
    CONFIDENCE_THRESHOLD,
    ESCALATION_KEYWORDS
)

def should_escalate(
    query,
    confidence
):

    query = query.lower()

    if confidence < CONFIDENCE_THRESHOLD:
        return True

    for keyword in ESCALATION_KEYWORDS:

        if keyword.lower() in query:
            return True

    return False