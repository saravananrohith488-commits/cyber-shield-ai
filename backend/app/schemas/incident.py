from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class IncidentEventSchema(BaseModel):
    id: str
    event_type: str
    description: str
    actor_name: str
    created_at: datetime
    metadata_json: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True

class IncidentIndicatorSchema(BaseModel):
    id: str
    indicator_type: str
    indicator_value: str
    risk_weight: int

    class Config:
        from_attributes = True

class IncidentResponse(BaseModel):
    id: str
    incident_number: str
    organization_id: str
    source_type: str
    title: str
    description: Optional[str]
    severity: str
    status: str
    classification: str
    risk_score: int
    confidence: float
    submitted_by_id: Optional[str] = None
    assigned_to_id: Optional[str] = None
    resolution: Optional[str] = None
    analyst_feedback: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    events: Optional[List[IncidentEventSchema]] = []
    indicators: Optional[List[IncidentIndicatorSchema]] = []

    class Config:
        from_attributes = True

class IncidentUpdate(BaseModel):
    status: Optional[str] = None
    severity: Optional[str] = None
    resolution_notes: Optional[str] = None
    analyst_feedback: Optional[str] = None  # TRUE_POSITIVE, FALSE_POSITIVE, BENIGN
