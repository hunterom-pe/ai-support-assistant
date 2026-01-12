def generate_response(issue: str, classification: str, urgency: str) -> dict:
    """
    Placeholder LLM interface.
    Later this can call OpenAI, Ollama, etc.
    """

    summary = f"Customer reported an issue related to {classification}."
    reply = (
        f"Thanks for reaching out. We see this is a {classification} issue "
        f"with {urgency} urgency. Our team is looking into it."
    )

    actions = []
    if urgency == "high":
        actions.append("Escalate to support team")
    if classification == "billing":
        actions.append("Verify billing records")

    return {
        "summary": summary,
        "draft_reply": reply,
        "recommended_actions": actions,
    }
