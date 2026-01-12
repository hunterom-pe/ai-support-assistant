from dataclasses import dataclass
from typing import List

@dataclass
class SupportIssue:
    text: str

@dataclass
class ScoredIssue:
    urgency: int
    reasons: List[str]

@dataclass
class ClassifiedIssue:
    category: str
    confidence: float

@dataclass
class PipelineResult:
    issue: SupportIssue
    score: ScoredIssue
    classification: ClassifiedIssue