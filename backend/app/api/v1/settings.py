from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.deps import get_current_user, RoleChecker
from app.models.user import User
from app.models.audit import SystemSetting
from pydantic import BaseModel, Field

router = APIRouter(prefix="/settings", tags=["System Settings"])

class SettingUpdate(BaseModel):
    critical_threshold: int = Field(90, ge=0, le=100)
    high_threshold: int = Field(70, ge=0, le=100)
    medium_threshold: int = Field(50, ge=0, le=100)
    autonomous_response_enabled: bool = True
    simulate_quarantine_enabled: bool = True

@router.get("", dependencies=[Depends(RoleChecker(["ADMIN"]))])
def get_settings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    settings = db.query(SystemSetting).filter(
        SystemSetting.organization_id == current_user.organization_id
    ).all()
    res = {s.setting_key: s.setting_value for s in settings}
    if not res:
        res = {
            "critical_threshold": "90",
            "high_threshold": "70",
            "medium_threshold": "50",
            "autonomous_response_enabled": "true",
            "simulate_quarantine_enabled": "true"
        }
    return res

@router.post("", dependencies=[Depends(RoleChecker(["ADMIN"]))])
def update_settings(
    body: SettingUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Strict validation: Critical > High > Medium
    if not (body.critical_threshold > body.high_threshold > body.medium_threshold):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid threshold configuration. Critical threshold must be greater than High threshold, which must be greater than Medium threshold."
        )

    settings_map = {
        "critical_threshold": str(body.critical_threshold),
        "high_threshold": str(body.high_threshold),
        "medium_threshold": str(body.medium_threshold),
        "autonomous_response_enabled": str(body.autonomous_response_enabled).lower(),
        "simulate_quarantine_enabled": str(body.simulate_quarantine_enabled).lower()
    }
    
    for key, val in settings_map.items():
        item = db.query(SystemSetting).filter(
            SystemSetting.organization_id == current_user.organization_id,
            SystemSetting.setting_key == key
        ).first()
        if not item:
            item = SystemSetting(
                organization_id=current_user.organization_id,
                setting_key=key,
                setting_value=val
            )
            db.add(item)
        else:
            item.setting_value = val
            
    db.commit()
    return {"success": True, "message": "System settings updated successfully", "settings": settings_map}
