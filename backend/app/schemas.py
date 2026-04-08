from typing import List, Optional
from pydantic import BaseModel, Field

class IngestRequest(BaseModel):
    source: str = Field(default="manual")
    texts: List[str]

class QueryRequest(BaseModel):
    query: str
    top_k: int = 3

class ABTestRequest(BaseModel):
    query: str
    top_k: int = 3

class QueryResponse(BaseModel):
    query_id: int
    response: str
    context: str
    latency_ms: int

class EvaluationOut(BaseModel):
    faithfulness: float
    relevance: float
    overall: float
    failure_type: str
    ab_variant: Optional[str] = None

class LogsOut(BaseModel):
    query_id: int
    query: str
    response: str
    context: str
    faithfulness: float
    relevance: float
    overall: float
    failure_type: str
