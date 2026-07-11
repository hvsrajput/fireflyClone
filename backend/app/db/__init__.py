"""Database configuration — SQLAlchemy engine, session, and Base."""

import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

APP_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = APP_DIR.parent

# Database path: use SQLITE_DB_PATH env var if set (e.g. on Azure),
# otherwise default to local dev path.
_env_db_path = os.getenv("SQLITE_DB_PATH")
if _env_db_path:
    db_path = Path(_env_db_path)
    os.makedirs(db_path.parent, exist_ok=True)
else:
    db_path = BACKEND_DIR / "fireflies.db"

DATABASE_URL = f"sqlite:///{db_path}"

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
