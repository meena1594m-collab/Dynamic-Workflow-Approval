from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db

from app.models.request import Request

from app.models.workflow import WorkflowLevel

from app.models.approval import ApprovalAction
from app.models.audit import AuditLog

from app.dependencies.role_checker import (
    get_current_user
)

router = APIRouter(
    prefix="/approvals",
    tags=["Approvals"]
)

@router.post("/{request_id}/approve")
def approve_request(
    request_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    request = db.query(Request).filter(
        Request.id == request_id
    ).first()

    if not request:
        return {"message": "Request not found"}

    request.current_level += 1
    request.status = "Approved"

    
    audit = AuditLog(
        request_id=request.id,
        user_id=current_user.id,
        action="Approved",
        comments="Level approved"
    )

    db.add(audit)

    
    db.commit()

    return {"message": "Request approved"}
@router.post("/{request_id}/reject")
def reject_request(
    request_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    request = db.query(Request).filter(
        Request.id == request_id
    ).first()

    if not request:
        return {"message": "Request not found"}

    
    request.status = "Rejected"

    
    audit = AuditLog(
        request_id=request.id,
        user_id=current_user.id,
        action="Rejected",
        comments="Request rejected"
    )

    db.add(audit)

    db.commit()

    return {"message": "Request rejected"}