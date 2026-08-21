from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/assets", tags=["Asset Inventory & Posture"])

class AssetCreate(BaseModel):
    name: str
    asset_type: str
    owner: str

@router.get("")
def get_assets(current_user: User = Depends(get_current_user)):
    return [
        {
            "id": "AST-101",
            "name": "sme-corp.com",
            "asset_type": "PRIMARY_DOMAIN",
            "owner": "IT Infrastructure Team",
            "status": "SECURE",
            "risk_score": 12,
            "last_scanned": "2026-08-21 08:30:00",
            "vulnerabilities_count": 0
        },
        {
            "id": "AST-102",
            "name": "mail.sme-corp.com",
            "asset_type": "EMAIL_GATEWAY",
            "owner": "Security Team (Dhakshatha)",
            "status": "WARNING",
            "risk_score": 45,
            "last_scanned": "2026-08-21 09:15:00",
            "vulnerabilities_count": 2
        },
        {
            "id": "AST-103",
            "name": "192.168.1.50 (Main Office Gateway)",
            "asset_type": "PUBLIC_IP",
            "owner": "Network Admin",
            "status": "SECURE",
            "risk_score": 8,
            "last_scanned": "2026-08-21 10:00:00",
            "vulnerabilities_count": 0
        },
        {
            "id": "AST-104",
            "name": "AWS EC2 Web App Instance",
            "asset_type": "CLOUD_ASSET",
            "owner": "DevOps",
            "status": "SECURE",
            "risk_score": 15,
            "last_scanned": "2026-08-21 07:45:00",
            "vulnerabilities_count": 1
        }
    ]

@router.get("/posture")
def get_security_posture(current_user: User = Depends(get_current_user)):
    return {
        "overall_score": 78,
        "status": "GOOD / MODERATE RISK",
        "categories": [
            {"category": "Identity & Access", "score": 88, "status": "GOOD", "issues": 1, "recommendation": "Force MFA re-authentication for inactive accounts"},
            {"category": "Email Security", "score": 82, "status": "GOOD", "issues": 2, "recommendation": "Upgrade DMARC policy from 'p=none' to 'p=reject'"},
            {"category": "Network & Perimeter", "score": 75, "status": "MODERATE", "issues": 3, "recommendation": "Close unused SSH management port 22 on external IP"},
            {"category": "Endpoints & Workstations", "score": 70, "status": "MODERATE", "issues": 4, "recommendation": "Deploy latest OS security patch build"},
            {"category": "Web Applications & Domains", "score": 85, "status": "GOOD", "issues": 1, "recommendation": "Monitor typosquatting variants for brand protection"}
        ]
    }
