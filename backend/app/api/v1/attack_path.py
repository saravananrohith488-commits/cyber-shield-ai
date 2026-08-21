from fastapi import APIRouter, Depends
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/attack-path", tags=["Attack Path Analysis"])

@router.get("")
def get_attack_path(current_user: User = Depends(get_current_user)):
    return {
        "campaign_name": "Op-PhishBank: SME Wire Transfer Attack Vector",
        "nodes": [
            {
                "id": "node-1",
                "label": "1. PHISHING EMAIL",
                "type": "EMAIL",
                "details": "Spoofed Email from john@evil-scam-mail.org claiming urgent $45,000 wire transfer.",
                "risk_score": 85,
                "severity": "HIGH"
            },
            {
                "id": "node-2",
                "label": "2. MALICIOUS URL",
                "type": "URL",
                "details": "Typosquatted domain micr0soft-login-portal.security-update.xyz.",
                "risk_score": 94,
                "severity": "CRITICAL"
            },
            {
                "id": "node-3",
                "label": "3. CREDENTIAL THEFT",
                "type": "EXPOSURE",
                "details": "Fake M365 credential harvesting landing page capturing user passwords.",
                "risk_score": 90,
                "severity": "CRITICAL"
            },
            {
                "id": "node-4",
                "label": "4. COMPROMISED ACCOUNT",
                "type": "ACCOUNT",
                "details": "Employee account beneta@demo.local flagged for suspicious login location.",
                "risk_score": 88,
                "severity": "HIGH"
            },
            {
                "id": "node-5",
                "label": "5. LATERAL MOVEMENT",
                "type": "CONTAINMENT",
                "details": "Autonomous Policy #1 triggered. Session revoked & domain blocked.",
                "risk_score": 15,
                "severity": "SAFE"
            }
        ],
        "edges": [
            {"source": "node-1", "target": "node-2", "relationship": "contains_link"},
            {"source": "node-2", "target": "node-3", "relationship": "redirects_to"},
            {"source": "node-3", "target": "node-4", "relationship": "harvests_credentials"},
            {"source": "node-4", "target": "node-5", "relationship": "contained_by_policy"}
        ]
    }
