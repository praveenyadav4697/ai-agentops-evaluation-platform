from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas import QueryRequest
from app.services.multi_agent import run_multi_agent
from app.crud import create_query_bundle

router = APIRouter(prefix="/multi-agent", tags=["multi-agent"])

@router.post("")
def multi_agent(payload: QueryRequest, db: Session = Depends(get_db)):
    result = run_multi_agent(payload.query, top_k=payload.top_k)
    evaluation = result["evaluation"]
    query_id = create_query_bundle(
        db=db,
        user_query=payload.query,
        context=result["context"],
        response_text=result["response"],
        latency_ms=0,
        faithfulness=evaluation["faithfulness"],
        relevance=evaluation["relevance"],
        overall=evaluation["overall"],
        failure_type=evaluation["failure_type"],
    )
    return {"query_id": query_id, **result}
