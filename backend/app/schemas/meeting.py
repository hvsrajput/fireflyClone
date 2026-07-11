"""Meeting schemas."""

from datetime import datetime
from pydantic import BaseModel, Field
from .participant import ParticipantResponse, ParticipantCreate
from .transcript import TranscriptLineResponse
from .action_item import ActionItemResponse
from .key_topic import KeyTopicResponse
from .summary import SummaryResponse


class MeetingCreateRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    date: datetime
    duration_seconds: int = Field(ge=0)
    audio_url: str | None = None
    participants: list[ParticipantCreate] = []
    transcript_text: str | None = None  # Raw pasted transcript


class MeetingUpdateRequest(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=255)
    date: datetime | None = None
    duration_seconds: int | None = Field(None, ge=0)
    audio_url: str | None = None


class MeetingSummaryResponse(BaseModel):
    """Lightweight meeting info for list views."""
    id: int
    title: str
    date: datetime
    duration_seconds: int
    audio_url: str | None = None
    created_at: datetime
    updated_at: datetime
    participants: list[ParticipantResponse] = []
    action_item_count: int = 0
    action_items_completed: int = 0

    model_config = {"from_attributes": True}


class MeetingListResponse(BaseModel):
    """List of meetings for the dashboard."""
    id: int
    title: str
    date: datetime
    duration_seconds: int
    audio_url: str | None = None
    created_at: datetime
    updated_at: datetime
    participants: list[ParticipantResponse] = []

    model_config = {"from_attributes": True}


class MeetingDetailResponse(BaseModel):
    """Full meeting detail including transcript, summary, topics, and action items."""
    id: int
    title: str
    date: datetime
    duration_seconds: int
    audio_url: str | None = None
    created_at: datetime
    updated_at: datetime
    participants: list[ParticipantResponse] = []
    transcript_lines: list[TranscriptLineResponse] = []
    summary: SummaryResponse | None = None
    key_topics: list[KeyTopicResponse] = []
    action_items: list[ActionItemResponse] = []

    model_config = {"from_attributes": True}
