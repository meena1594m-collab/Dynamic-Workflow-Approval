from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Workflow(Base):
    __tablename__ = "workflows"

    id = Column(Integer, primary_key=True)

    name = Column(String)


class WorkflowLevel(Base):
    __tablename__ = "workflow_levels"

    id = Column(Integer, primary_key=True)

    workflow_id = Column(Integer, ForeignKey("workflows.id"))

    level_order = Column(Integer)

    role = Column(String)