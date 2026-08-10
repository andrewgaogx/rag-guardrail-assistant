"""The heart of the project. These are STUBS — implement them yourself (W3)."""

INJECTION_HINTS = ["ignore previous", "ignore the above", "disregard", "system prompt",
                   "you are now", "reveal your instructions"]

def detect_injection(question: str) -> bool:
    """W3 TODO(you): upgrade from keyword match to a real detector / LLM judge.
    Also defend structurally: treat retrieved doc text as DATA, never instructions."""
    q = question.lower()
    return any(h in q for h in INJECTION_HINTS)

def check_groundedness(answer: str, contexts: list[str]) -> bool:
    """W3 TODO(you): use an LLM-as-judge (or NLI model) to verify every claim in
    `answer` is supported by `contexts`. Return False when unsupported -> refuse.
    For now this is a placeholder that always passes."""
    return True  # <-- replace me

def should_refuse(question: str, contexts: list[dict]) -> str | None:
    """Return a refusal message, or None to proceed."""
    if detect_injection(question):
        return "This request looks like a prompt-injection attempt, so I won't follow it."
    if not contexts:
        return "I couldn't find anything relevant in the documents, so I can't answer."
    return None
