from sqlalchemy import Column, Integer, String, ForeignKey, Text
from app.database import Base

class Request(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    workflow_id = Column(Integer, ForeignKey("workflows.id"))

    current_level = Column(Integer)

    status = Column(String)

    request_type = Column(String)

    content = Column(Text)