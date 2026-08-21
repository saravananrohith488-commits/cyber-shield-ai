import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime
from app.db.database import Base

class Organization(Base):
    __tablename__ = "organizations"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    industry = Column(String, nullable=False, default="Technology")
    domain = Column(String, nullable=False, default="sme-corp.com")
    security_tier = Column(String, nullable=False, default="ENTERPRISE_DEFENSE")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
