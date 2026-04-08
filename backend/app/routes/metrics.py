from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.db import get_db
from app.models import Evaluation

router = APIRouter(prefix="/metrics", tags=["metrics"])

@router.get("")
def metrics(db: Session = Depends(get_db)):
    total = db.query(func.count(Evaluation.id)).scalar() or 0
    avg_overall = db.query(func.avg(Evaluation.overall)).scalar() or 0
    failure_rate = (
        db.query(func.count(Evaluation.id))
        .filter(Evaluation.failure_type != "ok")
        .scalar() or 0
    )
    return {
        "total_evaluations": int(total),
        "average_overall": float(avg_overall or 0),
        "failure_rate": float((failure_rate / total) if total else 0),
    }
