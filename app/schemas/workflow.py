from pydantic import BaseModel
from typing import List


class WorkflowLevelCreate(BaseModel):
    level_order: int
    role: str


class WorkflowCreate(BaseModel):
    name: str
    levels: List[WorkflowLevelCreate]