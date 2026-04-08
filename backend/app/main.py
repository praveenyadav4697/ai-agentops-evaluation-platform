from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.db import Base, engine
from app.routes.health import router as health_router
from app.routes.ingest import router as ingest_router
from app.routes.agent import router as ask_router
from app.routes.ab_test import router as ab_router
from app.routes.multi_agent import router as multi_router
from app.routes.logs import router as logs_router
from app.routes.metrics import router as metrics_router

settings = get_settings()
app = FastAPI(title=settings.APP_NAME)

origins = [origin.strip() for origin in settings.BACKEND_CORS_ORIGINS.split(",") if origin.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins or ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

app.include_router(health_router)
app.include_router(ingest_router)
app.include_router(ask_router)
app.include_router(ab_router)
app.include_router(multi_router)
app.include_router(logs_router)
app.include_router(metrics_router)
