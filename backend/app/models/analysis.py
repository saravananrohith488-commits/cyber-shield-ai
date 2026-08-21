import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Text, JSON
from app.db.database import Base

class UrlAnalysis(Base):
    __tablename__ = "url_analyses"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    organization_id = Column(String, ForeignKey("organizations.id"), nullable=False)
    user_id = Column(String, ForeignKey("users.id"), nullable=True)
    target_url = Column(Text, nullable=False)
    domain = Column(String, nullable=False)
    risk_score = Column(Integer, nullable=False)
    severity = Column(String, nullable=False)
    classification = Column(String, nullable=False)
    confidence = Column(Float, nullable=False)
    factors_json = Column(JSON, nullable=False)
    explanation_json = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class EmailAnalysis(Base):
    __tablename__ = "email_analyses"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    organization_id = Column(String, ForeignKey("organizations.id"), nullable=False)
    user_id = Column(String, ForeignKey("users.id"), nullable=True)
    sender = Column(String, nullable=False)
    recipient = Column(String, nullable=False)
    subject = Column(String, nullable=False)
    body_text = Column(Text, nullable=False)
    headers_text = Column(Text, nullable=True)
    phishing_score = Column(Integer, nullable=False)
    fraud_score = Column(Integer, nullable=False)
    risk_score = Column(Integer, nullable=False)
    severity = Column(String, nullable=False)
    classification = Column(String, nullable=False)
    confidence = Column(Float, nullable=False)
    factors_json = Column(JSON, nullable=False)
    explanation_json = Column(JSON, nullable=False)
    extracted_urls = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class MessageAnalysis(Base):
    __tablename__ = "message_analyses"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    organization_id = Column(String, ForeignKey("organizations.id"), nullable=False)
    user_id = Column(String, ForeignKey("users.id"), nullable=True)
    channel = Column(String, nullable=False, default="SMS")  # SMS, WHATSAPP, CHAT
    sender_info = Column(String, nullable=True)
    message_body = Column(Text, nullable=False)
    risk_score = Column(Integer, nullable=False)
    severity = Column(String, nullable=False)
    classification = Column(String, nullable=False)
    confidence = Column(Float, nullable=False)
    factors_json = Column(JSON, nullable=False)
    explanation_json = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class QrAnalysis(Base):
    __tablename__ = "qr_analyses"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    organization_id = Column(String, ForeignKey("organizations.id"), nullable=False)
    user_id = Column(String, ForeignKey("users.id"), nullable=True)
    decoded_payload = Column(Text, nullable=False)
    is_url = Column(String, nullable=False, default="YES")
    risk_score = Column(Integer, nullable=False)
    severity = Column(String, nullable=False)
    classification = Column(String, nullable=False)
    confidence = Column(Float, nullable=False)
    factors_json = Column(JSON, nullable=False)
    explanation_json = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class FileAnalysis(Base):
    __tablename__ = "file_analyses"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    organization_id = Column(String, ForeignKey("organizations.id"), nullable=False)
    user_id = Column(String, ForeignKey("users.id"), nullable=True)
    filename = Column(String, nullable=False)
    file_size_bytes = Column(Integer, nullable=False)
    mime_type = Column(String, nullable=False)
    file_hash = Column(String, nullable=False)
    risk_score = Column(Integer, nullable=False)
    severity = Column(String, nullable=False)
    classification = Column(String, nullable=False)
    confidence = Column(Float, nullable=False)
    factors_json = Column(JSON, nullable=False)
    explanation_json = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
