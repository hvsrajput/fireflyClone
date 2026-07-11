"""Meeting service — business logic for meeting CRUD, search, and filtering."""

import math
from datetime import datetime, UTC
from sqlalchemy import func, or_
from sqlalchemy.orm import Session

from app.models import Meeting, Participant, meeting_participants, TranscriptLine, Summary, KeyTopic, ActionItem
from app.schemas.meeting import MeetingCreateRequest, MeetingUpdateRequest


def list_meetings(
    db: Session,
    q: str | None = None,
    participant: str | None = None,
    date_from: datetime | None = None,
    date_to: datetime | None = None,
    sort: str = "recent",
    page: int = 1,
    limit: int = 12,
):
    """List meetings with search, filter, sort, and pagination."""
    query = db.query(Meeting)

    # Text search (title or participant name)
    if q:
        search_term = f"%{q}%"
        query = query.filter(
            or_(
                Meeting.title.ilike(search_term),
                Meeting.participants.any(Participant.name.ilike(search_term)),
            )
        )

    # Participant filter
    if participant:
        participant_names = [p.strip() for p in participant.split(",")]
        query = query.filter(
            Meeting.participants.any(Participant.name.in_(participant_names))
        )

    # Date range filter
    if date_from:
        query = query.filter(Meeting.date >= date_from)
    if date_to:
        query = query.filter(Meeting.date <= date_to)

    # Total count for pagination
    total = query.count()

    # Sort
    if sort == "oldest":
        query = query.order_by(Meeting.date.asc())
    else:
        query = query.order_by(Meeting.date.desc())

    # Paginate
    offset = (page - 1) * limit
    meetings = query.offset(offset).limit(limit).all()

    total_pages = math.ceil(total / limit) if limit > 0 else 1

    return {
        "items": meetings,
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": total_pages,
    }


def get_meeting(db: Session, meeting_id: int) -> Meeting | None:
    """Get a single meeting by ID with all related data."""
    return db.query(Meeting).filter(Meeting.id == meeting_id).first()


def create_meeting(db: Session, data: MeetingCreateRequest) -> Meeting:
    """Create a new meeting with participants."""
    meeting = Meeting(
        title=data.title,
        date=data.date,
        duration_seconds=data.duration_seconds,
        audio_url=data.audio_url,
    )
    db.add(meeting)
    db.flush()  # Get the meeting ID

    # Add participants
    for p in data.participants:
        participant = db.query(Participant).filter(Participant.name == p.name).first()
        if not participant:
            participant = Participant(name=p.name, email=p.email)
            db.add(participant)
            db.flush()
        meeting.participants.append(participant)

    # Parse pasted transcript text if provided
    if data.transcript_text:
        lines = parse_transcript_text(data.transcript_text)
        for i, line_data in enumerate(lines):
            line = TranscriptLine(
                meeting_id=meeting.id,
                speaker=line_data["speaker"],
                start_time=line_data["start_time"],
                end_time=line_data["end_time"],
                text=line_data["text"],
                order_index=i,
            )
            db.add(line)

        # Generate a basic summary from the transcript
        summary_text = generate_basic_summary(data.title, lines)
        summary = Summary(meeting_id=meeting.id, summary_text=summary_text)
        db.add(summary)

    db.commit()
    db.refresh(meeting)
    return meeting


def update_meeting(db: Session, meeting_id: int, data: MeetingUpdateRequest) -> Meeting | None:
    """Update meeting metadata."""
    meeting = db.query(Meeting).filter(Meeting.id == meeting_id).first()
    if not meeting:
        return None

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(meeting, field, value)

    meeting.updated_at = datetime.now(UTC)
    db.commit()
    db.refresh(meeting)
    return meeting


def delete_meeting(db: Session, meeting_id: int) -> bool:
    """Delete a meeting and cascade-delete all related data."""
    meeting = db.query(Meeting).filter(Meeting.id == meeting_id).first()
    if not meeting:
        return False

    db.delete(meeting)
    db.commit()
    return True


def get_all_participants(db: Session) -> list[Participant]:
    """Get all unique participants across meetings."""
    return db.query(Participant).order_by(Participant.name).all()


def search_meetings_global(db: Session, q: str):
    """Global search across meeting titles and transcript text."""
    search_term = f"%{q}%"

    # Search in meeting titles
    meetings = db.query(Meeting).filter(Meeting.title.ilike(search_term)).all()

    # Search in transcript lines
    transcript_matches = (
        db.query(TranscriptLine)
        .filter(TranscriptLine.text.ilike(search_term))
        .limit(20)
        .all()
    )

    return {
        "meetings": meetings,
        "transcript_matches": transcript_matches,
    }


def parse_transcript_text(text: str) -> list[dict]:
    """
    Parse raw pasted transcript text into structured lines.
    Expected format per line: "Speaker: text"
    Falls back to "Unknown" speaker if format doesn't match.
    """
    lines = []
    current_time = 0.0
    for raw_line in text.strip().split("\n"):
        raw_line = raw_line.strip()
        if not raw_line:
            continue

        if ":" in raw_line:
            speaker, text_content = raw_line.split(":", 1)
            speaker = speaker.strip()
            text_content = text_content.strip()
        else:
            speaker = "Unknown"
            text_content = raw_line

        # Estimate ~3 seconds per line
        end_time = current_time + 3.0
        lines.append({
            "speaker": speaker,
            "start_time": current_time,
            "end_time": end_time,
            "text": text_content,
        })
        current_time = end_time

    return lines


def generate_basic_summary(title: str, lines: list[dict]) -> str:
    """Generate a basic template summary from transcript data."""
    speakers = list(set(line["speaker"] for line in lines))
    speakers_str = ", ".join(speakers[:4])
    return (
        f"This meeting titled '{title}' involved {speakers_str}. "
        f"The discussion covered {len(lines)} exchanges across the participants. "
        f"Key discussion points and decisions were made during the session."
    )
