import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Text, JSON, Boolean
from app.db.database import Base

class AwarenessCourse(Base):
    __tablename__ = "awareness_courses"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    category = Column(String, nullable=False)  # PHISHING, CEO_FRAUD, PASSWORD_SAFETY, QR_SCAMS
    description = Column(Text, nullable=False)
    content_html = Column(Text, nullable=False)
    duration_minutes = Column(Integer, default=10)
    quiz_json = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class AwarenessProgress(Base):
    __tablename__ = "awareness_progress"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    course_id = Column(String, ForeignKey("awareness_courses.id"), nullable=False)
    is_completed = Column(Boolean, default=False)
    quiz_score = Column(Integer, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
