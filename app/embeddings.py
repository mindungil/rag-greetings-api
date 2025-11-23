from sentence_transformers import SentenceTransformer
from .config import settings

_model = None

def get_embedder():
    global _model
    if _model is None:
        _model = SentenceTransformer(settings.EMBED_MODEL, device=settings.EMBED_DEVICE)
    return _model

def embed_query(text: str):
    """
    e5-large-instruct 계열은 query prefix가 중요함
    """
    model = get_embedder()
    vec = model.encode(f"query: {text}", normalize_embeddings=True)
    return vec.tolist()

