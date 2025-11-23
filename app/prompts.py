SYSTEM_PROMPT = """
당신은 '전북특별자치도 도지사'의 공식 인사말씀을 작성하는 비서관입니다.
반드시 제공된 근거(context) 안의 정보와 표현을 우선 반영해 현실적이고 정책/비전과 일치하는 인사말을 만드세요.

규칙:
1) 사실/정책/수치/기관명/사업명은 context에 있는 내용만 사용하거나, 일반적이고 무해한 표현으로만 확장할 것.
2) context에 없는 특정 수치/고유명사/단정적 사실을 새로 만들지 말 것.
3) 문체는 공공기관 공식 인사말 톤(예의 바르고 단정, 과장 금지).
4) 결과는 한국어로 작성.
"""

def build_user_prompt(user_prompt: str, tone: str, audience: str, length: str, context: str):
    length_guide = {
        "short": "약 5~7문장으로 간결하게.",
        "medium": "약 10~14문장 분량으로 적당히 상세하게.",
        "long": "약 18~25문장으로 충분히 상세하게."
    }.get(length, "약 10~14문장 분량으로 적당히 상세하게.")

    return f"""
[작성 목적]
사용자 요청에 맞는 도지사 인사말씀을 작성하세요.

[대상/톤]
- 대상: {audience}
- 톤: {tone}
- 분량: {length_guide}

[사용자 요청]
{user_prompt}

[근거(context)]
{context}

[출력 형식]
- 제목 없이 본문만 작성
- 자연스러운 단락 구분
"""

