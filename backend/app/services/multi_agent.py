from __future__ import annotations

from app.services.rag import retrieve_context
from app.services.llm import generate_answer
from app.services.evaluator import ragas_evaluate, detect_failure

def retriever_agent(query: str, top_k: int = 3) -> str:
    return retrieve_context(query, top_k=top_k)

def answer_agent(query: str, context: str) -> str:
    prompt = f"""Answer only from context.\n\nContext:\n{context}\n\nQuestion: {query}"""
    return generate_answer(prompt)

def evaluator_agent(query: str, context: str, response: str):
    metrics = ragas_evaluate(query, context, response)
    failure_type = detect_failure(query, context, response)
    return {**metrics, "failure_type": failure_type}

def run_multi_agent(query: str, top_k: int = 3):
    context = retriever_agent(query, top_k=top_k)
    response = answer_agent(query, context)
    evaluation = evaluator_agent(query, context, response)
    return {"context": context, "response": response, "evaluation": evaluation}
