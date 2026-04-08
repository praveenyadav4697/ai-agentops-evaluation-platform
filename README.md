# AI AgentOps Evaluation Platform

A production-style full-stack system for monitoring, evaluating, and improving LLM workflows.

## What is included
- FastAPI backend
- PostgreSQL persistence
- FAISS vector retrieval
- RAG pipeline
- RAGAS-style evaluation with safe fallback scoring
- Prompt A/B testing
- Multi-agent orchestration
- Next.js dashboard scaffold
- Docker Compose setup

## Run locally

### Backend
```bash
cd backend
cp .env.example .env
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Docker
```bash
docker-compose up --build
```

## API docs
- Backend Swagger: http://localhost:8000/docs
- Dashboard: http://localhost:3000/dashboard
