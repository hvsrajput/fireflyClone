"""
Fireflies.ai Clone — FastAPI Backend

Main application entry point. Initializes the FastAPI app, registers routers,
configures CORS, and seeds the database on first startup.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db import Base, engine, SessionLocal
from app.routers import meetings, transcripts, action_items
from app.seed.seed_data import seed_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create tables and seed data on startup."""
    if os.getenv("VERCEL") != "1":
        Base.metadata.create_all(bind=engine)
        db = SessionLocal()
        try:
            seed_database(db)
        finally:
            db.close()
    yield


app = FastAPI(
    title="Fireflies Clone API",
    description="Meeting transcription and notes platform API",
    version="1.0.0",
    lifespan=lifespan,
)

import os

# CORS — allow frontend dev server and configurable origins
allowed_origins_env = os.getenv("ALLOWED_ORIGINS", "")
allowed_origins = [
    origin.strip() for origin in allowed_origins_env.split(",") if origin.strip()
]

if not allowed_origins:
    allowed_origins = [
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
    ]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,

    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers under /api prefix
app.include_router(meetings.router, prefix="/api")
app.include_router(transcripts.router, prefix="/api")
app.include_router(action_items.router, prefix="/api")


@app.get("/api/health")
def health_check():
    return {"status": "ok"}
