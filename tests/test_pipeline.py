from src.pipeline import run_pipeline

def test_pipeline():
    issue = "System is down and billing failed"
    result = run_pipeline(issue)
    assert "classification" in result
    assert "urgency_score" in result
    assert "ai_output" in result