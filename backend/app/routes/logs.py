from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.db import get_db
from app.models import Query, Response, Evaluation

router = APIRouter(prefix="/logs", tags=["logs"])

@router.get("")
def get_logs(db: Session = Depends(get_db)):
    rows = (
        db.query(Query, Response, Evaluation)
        .join(Response, Response.query_id == Query.id)
        .join(Evaluation, Evaluation.query_id == Query.id)
        .order_by(desc(Query.id))
        .limit(100)
        .all()
    )
    payload = []
    for q, r, e in rows:
        payload.append({
            "query_id": q.id,
            "query": q.user_query,
            "context": q.context,
            "response": r.model_response,
            "latency_ms": r.latency_ms,
            "faithfulness": e.faithfulness,
            "relevance": e.relevance,
            "overall": e.overall,
            "failure_type": e.failure_type,
            "ab_variant": e.ab_variant,
            "created_at": str(q.created_at) if q.created_at else None,
        })
    return payload
