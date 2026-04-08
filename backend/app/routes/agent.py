from __future__ import annotations

import time
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas import QueryRequest
from app.services.rag import retrieve_context
from app.services.llm import generate_answer
from app.services.evaluator import ragas_evaluate, detect_failure
from app.crud import create_query_bundle

router = APIRouter(prefix="/ask", tags=["agent"])

@router.post("")
def ask(payload: QueryRequest, db: Session = Depends(get_db)):
    start = time.perf_counter()
    context = retrieve_context(payload.query, top_k=payload.top_k)
    prompt = f"""Answer only from the context below. If the answer is absent, say you don't know.\n\nContext:\n{context}\n\nQuestion: {payload.query}"""
    response = generate_answer(prompt)
    latency_ms = int((time.perf_counter() - start) * 1000)

    scores = ragas_evaluate(payload.query, context, response)
    failure_type = detect_failure(payload.query, context, response)
    query_id = create_query_bundle(
        db=db,
        user_query=payload.query,
        context=context,
        response_text=response,
        latency_ms=latency_ms,
        faithfulness=scores["faithfulness"],
        relevance=scores["relevance"],
        overall=scores["overall"],
        failure_type=failure_type,
    )

    return {
        "query_id": query_id,
        "query": payload.query,
        "context": context,
        "response": response,
        "latency_ms": latency_ms,
        "evaluation": {**scores, "failure_type": failure_type},
    }
