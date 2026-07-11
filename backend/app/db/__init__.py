"""Database configuration — SQLAlchemy engine, session, and Base."""

import os
import shutil
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

APP_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = APP_DIR.parent

# Vercel Serverless environment handling
if os.getenv("VERCEL") == "1":
    db_path = Path("/tmp/fireflies.db")
    seed_path = APP_DIR / "seed" / "fireflies.seed.db"
    
    # On cold start, copy the pre-seeded DB to the ephemeral /tmp dir
    if not db_path.exists() and seed_path.exists():
        shutil.copy2(seed_path, db_path)
        
    DATABASE_URL = f"sqlite:///{db_path}"
else:
    # Local development
    DATABASE_URL = f"sqlite:///{BACKEND_DIR}/fireflies.db"


engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # Required for SQLite
    echo=False,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    """FastAPI dependency that yields a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
