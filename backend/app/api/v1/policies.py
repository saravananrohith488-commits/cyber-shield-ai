from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.deps import get_current_user, RoleChecker
from app.models.user import User
from app.models.policy import ResponsePolicy, ResponseAction
from app.schemas.policy import PolicyCreate, PolicyResponse, ResponseActionResponse

router = APIRouter(prefix="/policies", tags=["Response Policies"])

@router.get("", response_model=List[PolicyResponse])
def list_policies(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(ResponsePolicy).filter(
        ResponsePolicy.organization_id == current_user.organization_id
    ).order_by(ResponsePolicy.min_risk_score.desc()).all()

@router.post("", response_model=PolicyResponse, dependencies=[Depends(RoleChecker(["ADMIN", "SECURITY_ANALYST"]))])
def create_policy(
    pol_in: PolicyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    pol = ResponsePolicy(
        organization_id=current_user.organization_id,
        name=pol_in.name,
        description=pol_in.description,
        is_enabled=pol_in.is_enabled,
        min_risk_score=pol_in.min_risk_score,
        max_risk_score=pol_in.max_risk_score,
        trigger_severities=pol_in.trigger_severities,
        trigger_categories=pol_in.trigger_categories,
        actions=pol_in.actions
    )
    db.add(pol)
    db.commit()
    db.refresh(pol)
    return pol

@router.patch("/{policy_id}/toggle", response_model=PolicyResponse, dependencies=[Depends(RoleChecker(["ADMIN", "SECURITY_ANALYST"]))])
def toggle_policy(
    policy_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    pol = db.query(ResponsePolicy).filter(
        ResponsePolicy.id == policy_id,
        ResponsePolicy.organization_id == current_user.organization_id
    ).first()
    if not pol:
        raise HTTPException(status_code=404, detail="Policy not found")
        
    pol.is_enabled = not pol.is_enabled
    db.commit()
    db.refresh(pol)
    return pol

@router.get("/actions/log", response_model=List[ResponseActionResponse])
def list_response_actions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(ResponseAction).filter(
        ResponseAction.organization_id == current_user.organization_id
    ).order_by(ResponseAction.executed_at.desc()).limit(50).all()
