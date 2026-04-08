from __future__ import annotations

from app.services.llm import generate_answer
from app.services.evaluator import ragas_evaluate

def run_ab_test(query: str, context: str):
    prompt_a = f"Answer using only the context. If not present, say you don't know.\n\nContext:\n{context}\n\nQuestion: {query}"
    prompt_b = f"You are an expert assistant. Be concise and helpful. Use only the context below.\n\nContext:\n{context}\n\nQuestion: {query}"

    response_a = generate_answer(prompt_a)
    response_b = generate_answer(prompt_b)

    eval_a = ragas_evaluate(query, context, response_a)
    eval_b = ragas_evaluate(query, context, response_b)

    winner = "A" if eval_a["overall"] >= eval_b["overall"] else "B"

    return {
        "A": {"response": response_a, "evaluation": eval_a},
        "B": {"response": response_b, "evaluation": eval_b},
        "winner": winner,
    }
