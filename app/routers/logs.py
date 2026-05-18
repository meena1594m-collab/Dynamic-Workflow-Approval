from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.audit import AuditLog

router = APIRouter(
    prefix="/logs",
    tags=["Audit Logs"]
)

@router.get("/{request_id}")
def get_request_history(
    request_id: int,
    db: Session = Depends(get_db)
):
    logs = db.query(AuditLog).filter(
        AuditLog.request_id == request_id
    ).all()

    return logs
