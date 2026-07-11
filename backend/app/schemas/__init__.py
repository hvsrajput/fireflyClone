"""Pydantic schemas for API request/response validation."""

from .meeting import (
    MeetingCreateRequest,
    MeetingUpdateRequest,
    MeetingListResponse,
    MeetingDetailResponse,
    MeetingSummaryResponse,
)
from .participant import ParticipantResponse, ParticipantCreate
from .transcript import TranscriptLineResponse, TranscriptSearchResponse
from .action_item import ActionItemCreate, ActionItemUpdate, ActionItemResponse
from .key_topic import KeyTopicResponse
from .summary import SummaryResponse
from .common import PaginatedResponse

__all__ = [
    "MeetingCreateRequest",
    "MeetingUpdateRequest",
    "MeetingListResponse",
    "MeetingDetailResponse",
    "MeetingSummaryResponse",
    "ParticipantResponse",
    "ParticipantCreate",
    "TranscriptLineResponse",
    "TranscriptSearchResponse",
    "ActionItemCreate",
    "ActionItemUpdate",
    "ActionItemResponse",
    "KeyTopicResponse",
    "SummaryResponse",
    "PaginatedResponse",
]
