# src/llm.py

def call_llm(issue_text: str, context_texts: list) -> dict:
    """
    Fake LLM function for now. Returns a summary, draft reply, and recommended actions.
    """
    # Combine all context into one string
    context_combined = "\n".join(context_texts) if context_texts else ""
    
    issue_summary = f"Summary of the issue: {issue_text}"
    draft_reply = f"""Dear Customer,

We have received your issue: '{issue_text}'. Our support team is reviewing it and will get back to you shortly.

Best Regards,
Support Team"""
    
    recommended_actions = [
        "Check system status",
        "Verify account credentials",
        "Contact support if the issue persists"
    ]
    
    return {
        "issue_summary": issue_summary,
        "draft_reply": draft_reply,
        "recommended_actions": recommended_actions
    }