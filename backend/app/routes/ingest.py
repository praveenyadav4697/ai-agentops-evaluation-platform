from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas import IngestRequest
from app.db import get_db
from app.services.rag import ingest_texts
from app.utils import chunk_text
from app.models import DocumentChunk

router = APIRouter(prefix="/ingest", tags=["ingest"])

@router.post("")
def ingest(payload: IngestRequest, db: Session = Depends(get_db)):
    count = 0
    for text in payload.texts:
        chunks = chunk_text(text)
        ingest_texts(chunks, source=payload.source)
        for idx, chunk in enumerate(chunks):
            db.add(DocumentChunk(
                source=payload.source,
                content=chunk,
                embedding_key=f"{payload.source}:{len(chunk)}:{idx}:{abs(hash(chunk))}"
            ))
            count += 1
    db.commit()
    return {"status": "ok", "chunks_ingested": count}
