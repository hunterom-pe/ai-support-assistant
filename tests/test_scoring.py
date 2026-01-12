from src.scoring import score_urgency

def test_score_basic():
    assert 1 <= score_urgency("Everything is fine") <= 10
    assert score_urgency("System is down") >= 1