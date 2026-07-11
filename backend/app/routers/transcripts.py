"""Transcripts API router — get and search transcript lines."""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas.transcript import TranscriptLineResponse, TranscriptSearchResponse
from app.services import transcript_service
from app.services import meeting_service

router = APIRouter(tags=["transcripts"])


@router.get(
    "/meetings/{meeting_id}/transcript",
    response_model=TranscriptSearchResponse,
)
def get_transcript(
    meeting_id: int,
    q: str | None = Query(None, description="Search within transcript"),
    db: Session = Depends(get_db),
):
    # Verify meeting exists
    meeting = meeting_service.get_meeting(db, meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")

    if q:
        return transcript_service.search_transcript(db, meeting_id, q)
    else:
        lines = transcript_service.get_transcript(db, meeting_id)
        return {
            "lines": lines,
            "query": "",
            "match_count": 0,
            "matching_line_ids": [],
        }
