from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas import ABTestRequest
from app.services.rag import retrieve_context
from app.services.ab_testing import run_ab_test
from app.crud import create_query_bundle, create_experiment_result
from app.services.evaluator import detect_failure

router = APIRouter(prefix="/ab-test", tags=["ab-test"])

@router.post("")
def ab_test(payload: ABTestRequest, db: Session = Depends(get_db)):
    context = retrieve_context(payload.query, top_k=payload.top_k)
    result = run_ab_test(payload.query, context)
    winner = result["winner"]
    winner_response = result[winner]["response"]
    winner_eval = result[winner]["evaluation"]
    failure_type = detect_failure(payload.query, context, winner_response)

    query_id = create_query_bundle(
        db=db,
        user_query=payload.query,
        context=context,
        response_text=winner_response,
        latency_ms=0,
        faithfulness=winner_eval["faithfulness"],
        relevance=winner_eval["relevance"],
        overall=winner_eval["overall"],
        failure_type=failure_type,
        ab_variant=winner,
    )
    create_experiment_result(
        db=db,
        query_id=query_id,
        variant_a=result["A"]["response"],
        variant_b=result["B"]["response"],
        winner=winner,
    )

    return {"query_id": query_id, "context": context, "result": result}
