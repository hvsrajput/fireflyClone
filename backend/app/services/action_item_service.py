"""Action item service — CRUD for action items."""

from sqlalchemy.orm import Session

from app.models import ActionItem
from app.schemas.action_item import ActionItemCreate, ActionItemUpdate


def create_action_item(db: Session, meeting_id: int, data: ActionItemCreate) -> ActionItem:
    """Create a new action item for a meeting."""
    item = ActionItem(
        meeting_id=meeting_id,
        text=data.text,
        assignee=data.assignee,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_action_item(db: Session, item_id: int, data: ActionItemUpdate) -> ActionItem | None:
    """Update an existing action item."""
    item = db.query(ActionItem).filter(ActionItem.id == item_id).first()
    if not item:
        return None

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)

    db.commit()
    db.refresh(item)
    return item


def delete_action_item(db: Session, item_id: int) -> bool:
    """Delete an action item."""
    item = db.query(ActionItem).filter(ActionItem.id == item_id).first()
    if not item:
        return False

    db.delete(item)
    db.commit()
    return True
