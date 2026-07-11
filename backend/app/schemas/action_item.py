"""Action item schemas."""

from datetime import datetime
from pydantic import BaseModel


class ActionItemCreate(BaseModel):
    text: str
    assignee: str | None = None


class ActionItemUpdate(BaseModel):
    text: str | None = None
    is_complete: bool | None = None
    assignee: str | None = None


class ActionItemResponse(BaseModel):
    id: int
    meeting_id: int
    text: str
    assignee: str | None = None
    is_complete: bool
    created_at: datetime

    model_config = {"from_attributes": True}
