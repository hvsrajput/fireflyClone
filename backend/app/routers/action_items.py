"""Action items API router — create, update, delete."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas.action_item import ActionItemCreate, ActionItemUpdate, ActionItemResponse
from app.services import action_item_service
from app.services import meeting_service

router = APIRouter(tags=["action-items"])


@router.post(
    "/meetings/{meeting_id}/action-items",
    response_model=ActionItemResponse,
    status_code=201,
)
def create_action_item(
    meeting_id: int,
    data: ActionItemCreate,
    db: Session = Depends(get_db),
):
    meeting = meeting_service.get_meeting(db, meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")

    return action_item_service.create_action_item(db, meeting_id, data)


@router.patch("/action-items/{item_id}", response_model=ActionItemResponse)
def update_action_item(
    item_id: int,
    data: ActionItemUpdate,
    db: Session = Depends(get_db),
):
    item = action_item_service.update_action_item(db, item_id, data)
    if not item:
        raise HTTPException(status_code=404, detail="Action item not found")
    return item


@router.delete("/action-items/{item_id}", status_code=204)
def delete_action_item(item_id: int, db: Session = Depends(get_db)):
    deleted = action_item_service.delete_action_item(db, item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Action item not found")
    return None
