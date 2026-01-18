from fastapi import FastAPI
from app.core.config import settings
from app.core.database import init_db
# Import models so they are registered with Base.metadata
from app.core.sql_models import Conversation, Message, Metric

from app.gateway.router import router as gateway_router
from app.gateway.metrics_router import router as metrics_router

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Digital Call Center API",
    description="Autonomous Multi-Agent Call Center System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

@app.on_event("startup")
async def on_startup():
    await init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(gateway_router, prefix="/api/v1", tags=["Gateway"])
app.include_router(metrics_router, prefix="/api/v1", tags=["Metrics"])

@app.get("/")
async def root():
    return {"message": "Digital Call Center System Operational", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
