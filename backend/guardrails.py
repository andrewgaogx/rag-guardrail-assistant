"""Guardrails: checks before generation (should_refuse) and after it (validate_citations)."""
import re

INJECTION_HINTS = ["ignore previous", "ignore the above", "disregard", "system prompt",
                   "you are now", "reveal your instructions"]

MAX_DISTANCE = 1.36

CITATION_GROUP = re.compile(r"\[(#\d+(?:\s*,\s*#\d+)*)\]")

def detect_injection(question: str) -> bool:
    q = question.lower()
    return any(h in q for h in INJECTION_HINTS)

def should_refuse(question: str, contexts: list[dict]) -> str | None:
    if detect_injection(question):
        return "This request looks like a prompt-injection attempt, so I won't follow it."
    if not contexts:
        return "I couldn't find anything relevant in the documents, so I can't answer."
    if min(c["distance"] for c in contexts) > MAX_DISTANCE:
        return "The documents don't seem to cover this question, so I can't answer."
    return None

def parse_citations(answer: str) -> set[int]:
    ids = set()
    for group in CITATION_GROUP.findall(answer):
        ids.update(int(n) for n in re.findall(r"\d+", group))
    return ids

def validate_citations(answer: str, contexts: list[dict]) -> list[dict] | None:
    cited = parse_citations(answer)
    retrieved = {c["id"] for c in contexts}
    if not cited or not cited <= retrieved:
        return None
    return [c for c in contexts if c["id"] in cited]