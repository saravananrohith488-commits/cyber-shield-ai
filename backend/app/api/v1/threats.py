import re
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.deps import get_current_user, RoleChecker
from app.models.user import User
from app.models.threat import ThreatIndicator
from app.schemas.threat import ThreatIndicatorCreate, ThreatIndicatorResponse

router = APIRouter(prefix="/threat-intelligence", tags=["Threat Intelligence"])

def sanitize_indicator_value(val: str, ind_type: str) -> str:
    cleaned = val.strip().lower()
    # Strip URL protocol if pure domain or IP requested
    if ind_type == "DOMAIN":
        cleaned = re.sub(r'^https?://', '', cleaned).split('/')[0].split(':')[0]
    elif ind_type == "IP":
        cleaned = re.sub(r'^https?://', '', cleaned).split('/')[0].split(':')[0]
    elif ind_type == "HASH":
        cleaned = cleaned.replace(" ", "").lower()
    return cleaned

@router.get("", response_model=List[ThreatIndicatorResponse])
def list_threat_indicators(
    query_str: Optional[str] = Query(None, alias="query"),
    indicator_type: Optional[str] = Query(None, alias="type"),
    severity: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    q = db.query(ThreatIndicator)
    if query_str and query_str.strip():
        q = q.filter(ThreatIndicator.indicator_value.ilike(f"%{query_str.strip()}%"))
    if indicator_type and indicator_type.strip():
        q = q.filter(ThreatIndicator.type == indicator_type.strip().upper())
    if severity and severity.strip():
        q = q.filter(ThreatIndicator.severity == severity.strip().upper())
        
    return q.order_by(ThreatIndicator.last_seen.desc()).all()

@router.post("", response_model=ThreatIndicatorResponse, dependencies=[Depends(RoleChecker(["ADMIN", "SECURITY_ANALYST"]))])
def add_threat_indicator(
    ind_in: ThreatIndicatorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    clean_val = sanitize_indicator_value(ind_in.indicator_value, ind_in.type.upper())
    if not clean_val or len(clean_val) < 3:
        raise HTTPException(status_code=400, detail="Invalid indicator format")

    existing = db.query(ThreatIndicator).filter(ThreatIndicator.indicator_value == clean_val).first()
    if existing:
        raise HTTPException(status_code=400, detail=f"Indicator '{clean_val}' is already registered in threat intelligence")
        
    ti = ThreatIndicator(
        indicator_value=clean_val,
        type=ind_in.type.upper(),
        source=ind_in.source or f"Added by {current_user.full_name}",
        confidence_score=ind_in.confidence_score or 90,
        severity=ind_in.severity or "HIGH",
        description=ind_in.description
    )
    db.add(ti)
    db.commit()
    db.refresh(ti)
    return ti
