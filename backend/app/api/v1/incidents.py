from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.db.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.incident import Incident, IncidentEvent, IncidentIndicator
from app.models.audit import AuditLog
from app.schemas.incident import IncidentResponse, IncidentUpdate

router = APIRouter(prefix="/incidents", tags=["Incident Management"])

@router.get("", response_model=List[IncidentResponse])
def list_incidents(
    severity: Optional[str] = None,
    status_val: Optional[str] = Query(None, alias="status"),
    source_type: Optional[str] = None,
    classification: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Incident).filter(Incident.organization_id == current_user.organization_id)
    
    if severity and severity.strip():
        query = query.filter(Incident.severity == severity.upper())
    if status_val and status_val.strip():
        query = query.filter(Incident.status == status_val.upper())
    if source_type and source_type.strip():
        query = query.filter(Incident.source_type == source_type.upper())
    if classification and classification.strip():
        query = query.filter(Incident.classification == classification.upper())
        
    incidents = query.order_by(Incident.created_at.desc()).all()
    
    res = []
    for inc in incidents:
        events = db.query(IncidentEvent).filter(IncidentEvent.incident_id == inc.id).order_by(IncidentEvent.created_at.asc()).all()
        indicators = db.query(IncidentIndicator).filter(IncidentIndicator.incident_id == inc.id).all()
        inc_dict = IncidentResponse.from_orm(inc)
        inc_dict.events = events
        inc_dict.indicators = indicators
        res.append(inc_dict)
        
    return res

@router.get("/{incident_id}", response_model=IncidentResponse)
def get_incident_by_id(
    incident_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    inc = db.query(Incident).filter(
        or_(Incident.id == incident_id, Incident.incident_number == incident_id),
        Incident.organization_id == current_user.organization_id
    ).first()
    if not inc:
        raise HTTPException(status_code=404, detail="Incident not found")
        
    events = db.query(IncidentEvent).filter(IncidentEvent.incident_id == inc.id).order_by(IncidentEvent.created_at.asc()).all()
    indicators = db.query(IncidentIndicator).filter(IncidentIndicator.incident_id == inc.id).all()
    
    res = IncidentResponse.from_orm(inc)
    res.events = events
    res.indicators = indicators
    return res

@router.patch("/{incident_id}", response_model=IncidentResponse)
def update_incident(
    incident_id: str,
    upd: IncidentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    inc = db.query(Incident).filter(
        or_(Incident.id == incident_id, Incident.incident_number == incident_id),
        Incident.organization_id == current_user.organization_id
    ).first()
    if not inc:
        raise HTTPException(status_code=404, detail="Incident not found")
        
    if upd.status:
        inc.status = upd.status.upper()
        evt = IncidentEvent(
            incident_id=inc.id,
            event_type="STATUS_CHANGED",
            description=f"Incident status updated to '{inc.status}' by {current_user.full_name}",
            actor_id=current_user.id,
            actor_name=current_user.full_name
        )
        db.add(evt)
        
    if upd.severity:
        inc.severity = upd.severity.upper()
        
    if upd.resolution_notes:
        inc.resolution_notes = upd.resolution_notes
        
    if upd.analyst_feedback:
        inc.analyst_feedback = upd.analyst_feedback.upper()
        if upd.analyst_feedback.upper() == "FALSE_POSITIVE":
            inc.status = "FALSE_POSITIVE"
        evt_fb = IncidentEvent(
            incident_id=inc.id,
            event_type="ANALYST_FEEDBACK",
            description=f"Analyst triaged feedback recorded: {upd.analyst_feedback.upper()}",
            actor_id=current_user.id,
            actor_name=current_user.full_name
        )
        db.add(evt_fb)
        
    # Audit log
    audit = AuditLog(
        organization_id=current_user.organization_id,
        user_id=current_user.id,
        user_email=current_user.email,
        user_role=current_user.role,
        action="INCIDENT_UPDATED",
        resource=inc.incident_number,
        details=f"Updated incident {inc.incident_number}. Status: {inc.status}, Feedback: {inc.analyst_feedback}"
    )
    db.add(audit)
    
    db.commit()
    db.refresh(inc)
    
    events = db.query(IncidentEvent).filter(IncidentEvent.incident_id == inc.id).order_by(IncidentEvent.created_at.asc()).all()
    indicators = db.query(IncidentIndicator).filter(IncidentIndicator.incident_id == inc.id).all()
    
    res = IncidentResponse.from_orm(inc)
    res.events = events
    res.indicators = indicators
    return res
