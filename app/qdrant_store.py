from qdrant_client import QdrantClient
from .config import settings

_client = None

def get_qdrant():
    global _client
    if _client is None:
        _client = QdrantClient(url=settings.QDRANT_URL)
    return _client

def search_qdrant(query_vector, top_k: int):
    client = get_qdrant()
    results = client.search(
        collection_name=settings.QDRANT_COLLECTION,
        query_vector=query_vector,
        limit=top_k,
        with_payload=True,
        with_vectors=False
    )

    docs = []
    for r in results:
        payload = r.payload or {}
        text = payload.get("text") or payload.get("content") or ""
        docs.append({
            "id": str(r.id),
            "score": float(r.score),
            "text": text,
            "metadata": payload
        })
    return docs

