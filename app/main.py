from fastapi import FastAPI, HTTPException
from .schemas import GreetingRequest, GreetingResponse, RetrievedDoc
from .rag_pipeline import generate_greeting

app = FastAPI(title="Governor Greeting RAG API", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/greeting/generate", response_model=GreetingResponse)
async def greeting_generate(req: GreetingRequest):
    try:
        greeting, docs = await generate_greeting(
            prompt=req.prompt,
            tone=req.tone or "공식적",
            audience=req.audience or "도민",
            length=req.length or "medium",
            top_k=req.top_k
        )
        return GreetingResponse(
            greeting=greeting,
            used_docs=[RetrievedDoc(**d) for d in docs]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

