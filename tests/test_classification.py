from src.classification import classify_issue

def test_classify_login_issue():
    assert classify_issue("Cannot log in, password reset fails") == "login_issues"

def test_classify_billing_issue():
    assert classify_issue("Refund for wrong invoice") == "billing_issues"

def test_classify_general_issue():
    assert classify_issue("Some other problem") == "general_issues"