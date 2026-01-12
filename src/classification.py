# src/classification.py

def classify_issue(issue_text: str) -> str:
    """
    Simple keyword-based classification of customer issues.
    Returns category as string.
    """
    issue_text = issue_text.lower()
    if any(word in issue_text for word in ["login", "password", "authentication"]):
        return "login_issues"
    elif any(word in issue_text for word in ["billing", "invoice", "refund"]):
        return "billing_issues"
    else:
        return "general_issues"