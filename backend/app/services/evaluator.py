from __future__ import annotations

import re
from typing import Dict

def detect_failure(query: str, context: str, response: str) -> str:
    text = response.lower().strip()
    if not text:
        return "empty"
    if "i don't know" in text or "not sure" in text:
        return "low_confidence"
    if len(text) < 25:
        return "incomplete"
    if context and context.strip():
        context_tokens = set(re.findall(r"[a-zA-Z0-9]+", context.lower()))
        response_tokens = set(re.findall(r"[a-zA-Z0-9]+", response.lower()))
        overlap = len(context_tokens.intersection(response_tokens)) / max(1, len(response_tokens))
        if overlap < 0.08:
            return "possible_hallucination"
    return "ok"

def simple_score(query: str, context: str, response: str) -> Dict[str, float]:
    q_tokens = set(re.findall(r"[a-zA-Z0-9]+", query.lower()))
    c_tokens = set(re.findall(r"[a-zA-Z0-9]+", context.lower()))
    r_tokens = set(re.findall(r"[a-zA-Z0-9]+", response.lower()))

    if not r_tokens:
        return {"faithfulness": 0.0, "relevance": 0.0, "overall": 0.0}

    faith = len(c_tokens.intersection(r_tokens)) / max(1, len(r_tokens))
    rel = len(q_tokens.intersection(r_tokens)) / max(1, len(q_tokens))
    overall = round((faith + rel) / 2.0, 4)
    return {"faithfulness": round(float(faith), 4), "relevance": round(float(rel), 4), "overall": overall}

def ragas_evaluate(query: str, context: str, response: str) -> Dict[str, float]:
    # Safe fallback. If RAGAS is available in your environment, wire it here.
    return simple_score(query, context, response)
