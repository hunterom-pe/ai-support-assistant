# src/scoring.py

def score_urgency(issue_text: str) -> int:
    """
    Returns urgency score 1 (low) - 5 (high) based on keywords.
    """
    issue_text = issue_text.lower()
    if any(word in issue_text for word in ["down", "critical", "urgent"]):
        return 5
    elif any(word in issue_text for word in ["fail", "error", "issue"]):
        return 3
    else:
        return 1