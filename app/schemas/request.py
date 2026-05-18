from pydantic import BaseModel


class RequestCreate(BaseModel):
    workflow_id: int
    request_type: str
    content: str