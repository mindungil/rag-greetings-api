from .embeddings import embed_query
from .qdrant_store import search_qdrant
from .prompts import SYSTEM_PROMPT, build_user_prompt
from .llm_client import call_llm
from .config import settings

def format_context(docs):
    """
    검색된 문서를 LLM에 넣기 좋게 정리
    (너무 길면 잘라서 넣음)
    """
    chunks = []
    for i, d in enumerate(docs, 1):
        text = d["text"].strip()
        if len(text) > 1500:
            text = text[:1500] + "..."
        title = d["metadata"].get("title") or d["metadata"].get("source") or f"문서{i}"
        chunks.append(f"- [{title}] (score={d['score']:.3f})\n{text}")
    return "\n\n".join(chunks)

async def generate_greeting(prompt: str, tone: str, audience: str, length: str, top_k=None):
    top_k = top_k or settings.QDRANT_TOP_K

    # 1) embed query
    qvec = embed_query(prompt)

    # 2) retrieve
    docs = search_qdrant(qvec, top_k=top_k)

    # 3) build context
    context = format_context(docs)

    # 4) call LLM
    user_prompt = build_user_prompt(prompt, tone, audience, length, context)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt}
    ]
    greeting = await call_llm(messages)

    return greeting, docs

