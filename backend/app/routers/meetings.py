"""Meetings API router — list, create, get, update, delete."""

from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, File, Form
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas import (
    MeetingListResponse,
    MeetingDetailResponse,
    MeetingCreateRequest,
    MeetingUpdateRequest,
    ParticipantResponse,
)
from app.schemas.common import PaginatedResponse
from app.services import meeting_service

router = APIRouter(prefix="/meetings", tags=["meetings"])


@router.get("", response_model=PaginatedResponse[MeetingListResponse])
def list_meetings(
    q: str | None = Query(None, description="Search by title or participant"),
    participant: str | None = Query(None, description="Filter by participant names (comma-separated)"),
    date_from: datetime | None = Query(None, description="Filter from date"),
    date_to: datetime | None = Query(None, description="Filter to date"),
    sort: str = Query("recent", description="Sort order: 'recent' or 'oldest'"),
    page: int = Query(1, ge=1),
    limit: int = Query(12, ge=1, le=50),
    db: Session = Depends(get_db),
):
    result = meeting_service.list_meetings(
        db, q=q, participant=participant, date_from=date_from,
        date_to=date_to, sort=sort, page=page, limit=limit,
    )
    return result


@router.post("", response_model=MeetingDetailResponse, status_code=201)
def create_meeting(
    data: MeetingCreateRequest,
    db: Session = Depends(get_db),
):
    meeting = meeting_service.create_meeting(db, data)
    return meeting


@router.get("/participants", response_model=list[ParticipantResponse])
def list_participants(db: Session = Depends(get_db)):
    """Get all unique participants for filter controls."""
    return meeting_service.get_all_participants(db)


@router.get("/search", response_model=dict)
def global_search(
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
):
    """Global search across meetings and transcripts."""
    results = meeting_service.search_meetings_global(db, q)
    return {
        "meetings": [MeetingListResponse.model_validate(m) for m in results["meetings"]],
        "transcript_matches": [
            {
                "id": t.id,
                "meeting_id": t.meeting_id,
                "speaker": t.speaker,
                "text": t.text,
                "start_time": t.start_time,
            }
            for t in results["transcript_matches"]
        ],
    }


@router.get("/{meeting_id}", response_model=MeetingDetailResponse)
def get_meeting(meeting_id: int, db: Session = Depends(get_db)):
    meeting = meeting_service.get_meeting(db, meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")
    return meeting


@router.patch("/{meeting_id}", response_model=MeetingDetailResponse)
def update_meeting(
    meeting_id: int,
    data: MeetingUpdateRequest,
    db: Session = Depends(get_db),
):
    meeting = meeting_service.update_meeting(db, meeting_id, data)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")
    return meeting


@router.delete("/{meeting_id}", status_code=204)
def delete_meeting(meeting_id: int, db: Session = Depends(get_db)):
    deleted = meeting_service.delete_meeting(db, meeting_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Meeting not found")
    return None
