"""Transcript schemas."""

from pydantic import BaseModel


class TranscriptLineResponse(BaseModel):
    id: int
    meeting_id: int
    speaker: str
    start_time: float
    end_time: float
    text: str
    order_index: int

    model_config = {"from_attributes": True}


class TranscriptSearchResponse(BaseModel):
    lines: list[TranscriptLineResponse]
    query: str
    match_count: int
    matching_line_ids: list[int]
