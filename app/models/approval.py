from sqlalchemy import Column, Integer, String
from app.database import Base

class ApprovalAction(Base):
    __tablename__ = "approval_actions"

    id = Column(Integer, primary_key=True)

    request_id = Column(Integer)

    user_id = Column(Integer)

    action = Column(String)

    comments = Column(String)