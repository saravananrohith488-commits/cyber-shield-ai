from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ThreatIndicatorCreate(BaseModel):
    indicator_value: str
    type: str  # DOMAIN, IP, URL, EMAIL, HASH, KEYWORD
    source: Optional[str] = "Manual Entry"
    confidence_score: Optional[int] = 90
    severity: Optional[str] = "HIGH"
    description: Optional[str] = None

class ThreatIndicatorResponse(BaseModel):
    id: str
    indicator_value: str
    type: str
    source: str
    confidence_score: int
    severity: str
    description: Optional[str]
    status: str
    first_seen: datetime
    last_seen: datetime

    class Config:
        from_attributes = True
