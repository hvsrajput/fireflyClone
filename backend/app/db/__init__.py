"""Database configuration — SQLAlchemy engine, session, and Base."""

import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_DIR = Path(__file__).resolve().parent.parent.parent
# In production, this can be set to e.g., sqlite:////var/data/fireflies.db
# Render uses DATABASE_URL natively, but we also support SQLITE_DB_PATH
_local_db = f"sqlite:///{DATABASE_DIR}/fireflies.db"
DATABASE_URL = os.getenv("DATABASE_URL") or os.getenv("SQLITE_DB_PATH") or _local_db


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
