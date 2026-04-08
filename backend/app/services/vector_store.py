from __future__ import annotations

import hashlib
from typing import List, Tuple

import numpy as np

try:
    import faiss  # type: ignore
except Exception:  # pragma: no cover
    faiss = None

class InMemoryVectorStore:
    def __init__(self, dimension: int = 1536):
        self.dimension = dimension
        self.texts: List[str] = []
        self.sources: List[str] = []
        self.embeddings: List[np.ndarray] = []
        self.index = faiss.IndexFlatIP(dimension) if faiss else None

    def _embed(self, text: str) -> np.ndarray:
        # Deterministic pseudo-embedding so the project works even without external embedding APIs.
        h = hashlib.sha256(text.encode("utf-8")).digest()
        seed = int.from_bytes(h[:8], "little", signed=False)
        rng = np.random.default_rng(seed)
        vec = rng.normal(size=self.dimension).astype("float32")
        vec /= (np.linalg.norm(vec) + 1e-9)
        return vec

    def add_texts(self, texts: List[str], source: str) -> None:
        for text in texts:
            emb = self._embed(text)
            self.texts.append(text)
            self.sources.append(source)
            self.embeddings.append(emb)
            if self.index is not None:
                self.index.add(np.expand_dims(emb, axis=0))

    def search(self, query: str, top_k: int = 3) -> List[Tuple[str, str, float]]:
        if not self.texts:
            return []
        q = self._embed(query)
        if self.index is not None and self.index.ntotal > 0:
            scores, indices = self.index.search(np.expand_dims(q, axis=0), min(top_k, len(self.texts)))
            results = []
            for idx, score in zip(indices[0].tolist(), scores[0].tolist()):
                if idx == -1:
                    continue
                results.append((self.texts[idx], self.sources[idx], float(score)))
            return results
        sims = []
        for text, source, emb in zip(self.texts, self.sources, self.embeddings):
            score = float(np.dot(q, emb))
            sims.append((text, source, score))
        sims.sort(key=lambda x: x[2], reverse=True)
        return sims[:top_k]

VECTOR_STORE = InMemoryVectorStore()
