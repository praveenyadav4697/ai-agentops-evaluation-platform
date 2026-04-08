from typing import List, Dict
from app.services.vector_store import VECTOR_STORE

def ingest_texts(texts: List[str], source: str = "manual") -> Dict[str, int]:
    VECTOR_STORE.add_texts(texts, source=source)
    return {"ingested": len(texts)}

def retrieve_context(query: str, top_k: int = 3) -> str:
    results = VECTOR_STORE.search(query, top_k=top_k)
    return "\n".join([f"[{source}] {text}" for text, source, _ in results])
