"""Meeting model."""

from datetime import datetime, timezone, UTC
from sqlalchemy import String, Integer, Float, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base


class Meeting(Base):
    __tablename__ = "meetings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    date: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    duration_seconds: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    audio_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC)
    )

    # Relationships
    participants = relationship(
        "Participant",
        secondary="meeting_participants",
        back_populates="meetings",
        lazy="selectin",
    )
    transcript_lines = relationship(
        "TranscriptLine",
        back_populates="meeting",
        cascade="all, delete-orphan",
        order_by="TranscriptLine.order_index",
        lazy="selectin",
    )
    summary = relationship(
        "Summary",
        back_populates="meeting",
        uselist=False,
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    key_topics = relationship(
        "KeyTopic",
        back_populates="meeting",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    action_items = relationship(
        "ActionItem",
        back_populates="meeting",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    # Index on date is defined via index=True on mapped_column above
