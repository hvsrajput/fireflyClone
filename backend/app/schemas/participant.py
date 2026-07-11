"""Participant schemas."""

from pydantic import BaseModel


class ParticipantResponse(BaseModel):
    id: int
    name: str
    email: str | None = None
    avatar_url: str | None = None

    model_config = {"from_attributes": True}


class ParticipantCreate(BaseModel):
    name: str
    email: str | None = None
