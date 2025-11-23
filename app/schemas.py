from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class GreetingRequest(BaseModel):
    prompt: str = Field(..., description="사용자 요청 프롬프트")
    tone: Optional[str] = Field("공식적", description="말투/톤 옵션")
    audience: Optional[str] = Field("도민", description="대상(도민/청년/기업/관광객 등)")
    length: Optional[str] = Field("medium", description="short|medium|long")
    top_k: Optional[int] = Field(None, description="RAG 검색 문서 수 override")

class RetrievedDoc(BaseModel):
    id: str
    score: float
    text: str
    metadata: Dict[str, Any]

class GreetingResponse(BaseModel):
    greeting: str
    used_docs: List[RetrievedDoc]

