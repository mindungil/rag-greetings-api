FROM python:3.10-slim

WORKDIR /app

# 시스템 deps (sentence-transformers / torch 설치 필요)
RUN apt-get update && apt-get install -y \
    build-essential git curl && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 앱 복사
COPY app ./app

ENV PYTHONPATH=/app

# FastAPI 포트
EXPOSE 5004

# 서버 실행
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "5004"]

