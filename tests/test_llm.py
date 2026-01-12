from src.llm import call_llm

def test_call_llm_returns_dict():
    result = call_llm("Some issue")
    assert isinstance(result, dict)
    assert "issue_summary" in result
    assert "draft_reply" in result
    assert "recommended_actions" in result