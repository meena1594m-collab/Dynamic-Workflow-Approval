from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db

from app.models.workflow import (
    Workflow,
    WorkflowLevel
)

from app.schemas.workflow import WorkflowCreate

from app.dependencies.role_checker import (
    require_role
)

router = APIRouter(
    prefix="/workflow",
    tags=["Workflow"]
)


# CREATE WORKFLOW
@router.post("/")
def create_workflows(
    data: WorkflowCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("Admin"))
):

    workflow = Workflow(
        name=data.name
    )

    db.add(workflow)
    db.commit()
    db.refresh(workflow)

    for level in data.levels:

        workflow_level = WorkflowLevel(
            workflow_id=workflow.id,
            level_order=level.level_order,
            role=level.role
        )

        db.add(workflow_level)

    db.commit()

    return {
        "message": "Workflow created"
    }


# GET WORKFLOWS
@router.get("/")
def get_workflows(
    db: Session = Depends(get_db)
):

    workflows = db.query(Workflow).all()

    result = []

    for workflow in workflows:

        levels = db.query(WorkflowLevel).filter(
            WorkflowLevel.workflow_id == workflow.id
        ).all()

        result.append({
            "id": workflow.id,
            "name": workflow.name,
            "levels": [
                {
                    "level_order": level.level_order,
                    "role": level.role
                }
                for level in levels
            ]
        })

    return result


# UPDATE WORKFLOW
@router.put("/{id}")
def update_workflow(
    id: int,
    workflow_data: WorkflowCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("Admin"))
):

    workflow = db.query(Workflow).filter(
        Workflow.id == id
    ).first()

    if not workflow:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found"
        )

    
    workflow.name = workflow_data.name

    
    db.query(WorkflowLevel).filter(
        WorkflowLevel.workflow_id == id
    ).delete()

    
    for level in workflow_data.levels:

        new_level = WorkflowLevel(
            workflow_id=id,
            level_order=level.level_order,
            role=level.role
        )

        db.add(new_level)

    db.commit()

    return {
        "message": "Workflow updated successfully"
    }