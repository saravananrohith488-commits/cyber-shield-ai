import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Text, Boolean, JSON
from app.db.database import Base

class ResponsePolicy(Base):
    __tablename__ = "response_policies"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    organization_id = Column(String, ForeignKey("organizations.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    is_enabled = Column(Boolean, default=True)
    min_risk_score = Column(Integer, nullable=False, default=70)
    max_risk_score = Column(Integer, nullable=False, default=100)
    trigger_severities = Column(JSON, nullable=False)  # ["HIGH", "CRITICAL"]
    trigger_categories = Column(JSON, nullable=False)  # ["PHISHING", "FRAUD", "MALICIOUS"]
    actions = Column(JSON, nullable=False)  # ["CREATE_INCIDENT", "SIMULATE_QUARANTINE", "ALERT_ANALYST", "FLAG_INDICATOR"]
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ResponseAction(Base):
    __tablename__ = "response_actions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    organization_id = Column(String, ForeignKey("organizations.id"), nullable=False)
    policy_id = Column(String, ForeignKey("response_policies.id"), nullable=True)
    incident_id = Column(String, ForeignKey("incidents.id"), nullable=True)
    action_type = Column(String, nullable=False)  # SIMULATE_QUARANTINE, SIMULATE_BLOCK, ALERT_ANALYST, NOTIFY_ADMIN, CREATE_INCIDENT
    status = Column(String, nullable=False, default="SUCCESS")  # SUCCESS, PENDING, FAILED
    execution_details = Column(Text, nullable=False)
    metadata_json = Column(JSON, nullable=True)
    executed_at = Column(DateTime, default=datetime.utcnow)
