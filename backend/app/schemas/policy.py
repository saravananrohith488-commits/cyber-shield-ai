from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class PolicyCreate(BaseModel):
    name: str
    description: Optional[str] = None
    is_enabled: bool = True
    min_risk_score: int = 70
    max_risk_score: int = 100
    trigger_severities: List[str] = ["HIGH", "CRITICAL"]
    trigger_categories: List[str] = ["PHISHING", "FRAUD", "MALICIOUS"]
    actions: List[str] = ["CREATE_INCIDENT", "SIMULATE_QUARANTINE", "ALERT_ANALYST"]

class PolicyResponse(BaseModel):
    id: str
    organization_id: str
    name: str
    description: Optional[str]
    is_enabled: bool
    min_risk_score: int
    max_risk_score: int
    trigger_severities: List[str]
    trigger_categories: List[str]
    actions: List[str]
    created_at: datetime

    class Config:
        from_attributes = True

class ResponseActionResponse(BaseModel):
    id: str
    action_type: str
    status: str
    execution_details: str
    executed_at: datetime

    class Config:
        from_attributes = True
