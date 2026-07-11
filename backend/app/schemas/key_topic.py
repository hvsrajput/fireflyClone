"""Key topic schemas."""

from pydantic import BaseModel


class KeyTopicResponse(BaseModel):
    id: int
    meeting_id: int
    title: str
    timestamp_ref: float | None = None

    model_config = {"from_attributes": True}
