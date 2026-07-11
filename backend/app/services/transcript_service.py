"""Transcript service — transcript retrieval and search."""

from sqlalchemy.orm import Session

from app.models import TranscriptLine


def get_transcript(db: Session, meeting_id: int) -> list[TranscriptLine]:
    """Get all transcript lines for a meeting, ordered by order_index."""
    return (
        db.query(TranscriptLine)
        .filter(TranscriptLine.meeting_id == meeting_id)
        .order_by(TranscriptLine.order_index)
        .all()
    )


def search_transcript(db: Session, meeting_id: int, query: str):
    """
    Search within a meeting's transcript. Returns all lines plus
    the IDs and count of lines matching the query.
    """
    all_lines = get_transcript(db, meeting_id)
    search_lower = query.lower()

    matching_ids = [
        line.id for line in all_lines if search_lower in line.text.lower()
    ]

    return {
        "lines": all_lines,
        "query": query,
        "match_count": len(matching_ids),
        "matching_line_ids": matching_ids,
    }
