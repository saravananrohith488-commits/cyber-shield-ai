import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, Text, JSON
from app.db.database import Base

class ThreatIndicator(Base):
    __tablename__ = "threat_indicators"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    indicator_value = Column(String, unique=True, index=True, nullable=False)
    type = Column(String, nullable=False)  # DOMAIN, IP, URL, EMAIL, HASH, KEYWORD
    source = Column(String, nullable=False, default="CyberShield Threat Intel Feed")
    confidence_score = Column(Integer, nullable=False, default=90)
    severity = Column(String, nullable=False, default="HIGH")  # LOW, MEDIUM, HIGH, CRITICAL
    description = Column(Text, nullable=True)
    tags_json = Column(JSON, nullable=True)
    status = Column(String, nullable=False, default="ACTIVE")  # ACTIVE, INACTIVE, VERIFIED
    first_seen = Column(DateTime, default=datetime.utcnow)
    last_seen = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
