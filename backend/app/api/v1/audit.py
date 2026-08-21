from typing import List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.audit import AuditLog

router = APIRouter(prefix="/audit-logs", tags=["Audit Logging"])

@router.get("")
def list_audit_logs(
    action: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    q = db.query(AuditLog).filter(AuditLog.organization_id == current_user.organization_id)
    if action:
        q = q.filter(AuditLog.action == action.upper())
    return q.order_by(AuditLog.created_at.desc()).limit(100).all()
