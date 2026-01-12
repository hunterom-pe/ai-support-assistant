# src/pipeline.py

from src.classification import classify_issue
from src.scoring import score_urgency
from src.llm import call_llm

def run_pipeline(issue_text: str) -> dict:
    """
    Complete pipeline: classify, score, call LLM.
    """
    # 1. Classification
    classification = classify_issue(issue_text)

    # 2. Urgency scoring
    urgency_score = score_urgency(issue_text)

    # 3. Fake context for LLM (could be replaced with real doc retrieval)
    context_texts = [f"Example context for {classification}"]

    # 4. Call LLM
    ai_output = call_llm(issue_text, context_texts)

    return {
        "classification": classification,
        "urgency_score": urgency_score,
        "ai_output": ai_output
    }