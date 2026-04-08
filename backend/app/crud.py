from sqlalchemy.orm import Session
from app.models import Query, Response, Evaluation, ExperimentResult

def create_query_bundle(
    db: Session,
    user_query: str,
    context: str,
    response_text: str,
    latency_ms: int,
    faithfulness: float,
    relevance: float,
    overall: float,
    failure_type: str,
    ab_variant: str | None = None,
):
    query = Query(user_query=user_query, context=context)
    db.add(query)
    db.flush()

    response = Response(query_id=query.id, model_response=response_text, latency_ms=latency_ms)
    evaluation = Evaluation(
        query_id=query.id,
        faithfulness=faithfulness,
        relevance=relevance,
        overall=overall,
        failure_type=failure_type,
        ab_variant=ab_variant,
    )
    db.add(response)
    db.add(evaluation)
    db.commit()
    db.refresh(query)
    return query.id

def create_experiment_result(db: Session, query_id: int, variant_a: str, variant_b: str, winner: str):
    record = ExperimentResult(query_id=query_id, variant_a=variant_a, variant_b=variant_b, winner=winner)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record
