import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Text, JSON
from app.db.database import Base

class Incident(Base):
    __tablename__ = "incidents"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    incident_number = Column(String, unique=True, index=True, nullable=False)
    organization_id = Column(String, ForeignKey("organizations.id"), nullable=False)
    source_type = Column(String, nullable=False)  # URL, EMAIL, MESSAGE, QR, FILE
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    severity = Column(String, nullable=False)  # INFO, LOW, MEDIUM, HIGH, CRITICAL
    status = Column(String, nullable=False, default="NEW")  # NEW, TRIAGED, INVESTIGATING, CONTAINED, RESOLVED, FALSE_POSITIVE
    classification = Column(String, nullable=False)  # SAFE, SUSPICIOUS, PHISHING, FRAUD, MALICIOUS
    risk_score = Column(Integer, nullable=False)
    confidence = Column(Float, nullable=False)
    
    submitted_by_id = Column(String, ForeignKey("users.id"), nullable=True)
    assigned_to_id = Column(String, ForeignKey("users.id"), nullable=True)
    
    resolution = Column(String, nullable=True)
    resolution_notes = Column(Text, nullable=True)
    analyst_feedback = Column(String, nullable=True)  # TRUE_POSITIVE, FALSE_POSITIVE, BENIGN
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class IncidentEvent(Base):
    __tablename__ = "incident_events"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    incident_id = Column(String, ForeignKey("incidents.id"), nullable=False)
    event_type = Column(String, nullable=False)  # SUBMITTED, ANALYZED, RISK_SCORED, POLICY_MATCHED, ACTION_EXECUTED, STATUS_CHANGED, COMMENT_ADDED
    description = Column(Text, nullable=False)
    actor_id = Column(String, nullable=True)  # User ID or SYSTEM
    actor_name = Column(String, nullable=False, default="SYSTEM AI")
    metadata_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class IncidentIndicator(Base):
    __tablename__ = "incident_indicators"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    incident_id = Column(String, ForeignKey("incidents.id"), nullable=False)
    indicator_type = Column(String, nullable=False)  # URL, DOMAIN, IP, EMAIL_SENDER, HASH, KEYWORD
    indicator_value = Column(String, nullable=False)
    risk_weight = Column(Integer, default=50)
    details_json = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
