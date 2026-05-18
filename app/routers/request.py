from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db

from app.models.request import Request

from app.models.workflow import Workflow

from app.schemas.request import RequestCreate
from app.models.audit import AuditLog

from app.dependencies.role_checker import (
    require_role,
    get_current_user
)

router = APIRouter(
    prefix="/requests",
    tags=["Requests"]
)
@router.post("/")
def create_request(
    data: RequestCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("Employee"))
):

    workflow = db.query(Workflow).filter(
        Workflow.id == data.workflow_id
    ).first()

    if not workflow:
        return {"message": "Workflow not found"}

    # 1. Create Request
    new_request = Request(
        user_id=current_user.id,
        workflow_id=data.workflow_id,
        current_level=1,
        status="Pending",
        request_type=data.request_type,
        content=data.content
    )

    db.add(new_request)
    db.flush()   # 👈 IMPORTANT (id get panna)

    # 2. Audit Log ADD panniyachu ✔
    audit = AuditLog(
        request_id=new_request.id,
        user_id=current_user.id,
        action="Created",
        comments="Request submitted"
    )

    db.add(audit)

    # 3. Final commit
    db.commit()

    return {
        "message": "Request submitted",
        "request_id": new_request.id
    }

@router.get("/my")
def get_my_requests(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    requests = db.query(Request).filter(
        Request.user_id == current_user.id
    ).all()
    return requests

@router.get("/{id}")
def get_request_by_id(
    id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    request = db.query(Request).filter(
        Request.id == id
    ).first()

    if not request:
        raise HTTPException(
            status_code=404,
            detail="Request not found"
        )

    return request