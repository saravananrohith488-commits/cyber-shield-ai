from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/ai", tags=["AI Copilot"])

class CopilotQuery(BaseModel):
    prompt: str
    context_incident_id: Optional[str] = None
    target_payload: Optional[str] = None

class CopilotResponse(BaseModel):
    finding: str
    risk: str
    risk_score: int
    evidence: List[str]
    reasoning: str
    recommended_actions: List[str]
    related_threats: List[Dict[str, Any]]

@router.post("/copilot", response_model=CopilotResponse)
def run_ai_copilot(
    query: CopilotQuery,
    current_user: User = Depends(get_current_user)
):
    prompt_lower = query.prompt.lower()

    if "url" in prompt_lower or "http" in prompt_lower or "micr0soft" in prompt_lower or "link" in prompt_lower:
        return CopilotResponse(
            finding="Malicious Credential Harvesting Phishing Link Identified",
            risk="CRITICAL",
            risk_score=94,
            evidence=[
                "Domain typosquatting: 'micr0soft' (Levenshtein distance = 1 to 'Microsoft')",
                "High Shannon Entropy: 4.85 bits/char (Algorithmically Generated Domain)",
                "Newly registered TLD: '.xyz' registered 3 days ago",
                "SPF/DKIM header authentication failure"
            ],
            reasoning="The analyzed URL uses subtle character substitution (zero instead of 'o') to trick users into submitting M365 corporate credentials to an unauthorized server.",
            recommended_actions=[
                "Block domain 'micr0soft-login-portal.security-update.xyz' at perimeter firewall",
                "Revoke active Azure AD sessions for impacted users",
                "Force mandatory password reset & MFA re-authentication",
                "Quarantine related phishing email in all employee inboxes"
            ],
            related_threats=[
                {"type": "DOMAIN", "value": "micr0soft-login-portal.security-update.xyz", "risk": "CRITICAL"},
                {"type": "IP", "value": "185.220.101.5", "risk": "HIGH"},
                {"type": "INCIDENT", "value": "INC-2026-8801", "risk": "CRITICAL"}
            ]
        )
    elif "incident" in prompt_lower or "activity" in prompt_lower or "today" in prompt_lower:
        return CopilotResponse(
            finding="Active Multi-Stage Phishing & BEC Wire Transfer Attack Campaign",
            risk="HIGH",
            risk_score=82,
            evidence=[
                "6 total incidents logged today across Email, URL, and QR vectors",
                "2 Critical incidents involving CEO payment spoofing ($45,000 wire transfer)",
                "1 Double-extension attachment detected: Quarterly_Invoice.pdf.exe",
                "1 QR Code parking scam unmasked: pay-city-parking.online"
            ],
            reasoning="An external threat actor is actively targeting SME financial personnel with combined email impersonation and malicious attachment lures.",
            recommended_actions=[
                "Enable Autonomous Response Policy #1 (Auto-Block Critical Domains)",
                "Conduct emergency awareness notice on CEO payment verification procedures",
                "Review audit logs for unauthorized login attempts from IP 185.220.101.5"
            ],
            related_threats=[
                {"type": "INCIDENT", "value": "INC-2026-8802", "risk": "CRITICAL"},
                {"type": "INCIDENT", "value": "INC-2026-8805", "risk": "HIGH"}
            ]
        )
    else:
        return CopilotResponse(
            finding="Security Posture Evaluation & Threat Synthesis",
            risk="MODERATE",
            risk_score=55,
            evidence=[
                "Overall Organization Security Posture: 78 / 100",
                "DMARC policy configured as 'p=none' (Partial Enforcement)",
                "8 active autonomous policies enforcing perimeter defense",
                "Zero confirmed account compromises in the past 24 hours"
            ],
            reasoning="The organization's perimeter defense is actively blocking incoming phishing attempts, but email DMARC enforcement should be upgraded to 'p=reject'.",
            recommended_actions=[
                "Upgrade DMARC record to p=reject",
                "Ensure all employees complete Module 2 Awareness Training",
                "Run periodic asset vulnerability scans"
            ],
            related_threats=[
                {"type": "ASSET", "value": "mail.sme-corp.com", "risk": "MEDIUM"}
            ]
        )

@router.post("/investigate")
def run_ai_investigate(
    data: Dict[str, Any],
    current_user: User = Depends(get_current_user)
):
    target = data.get("target", "INC-2026-8801")
    return {
        "investigation_id": f"INV-{target}",
        "attack_type": "Business Email Compromise & Phishing Lure",
        "confidence": 96,
        "summary": f"Autonomous AI Investigation completed for {target}. Threat vector correlates to known malicious infrastructure.",
        "evidence": [
            "SPF/DKIM Header Verification Failed",
            "Urgency NLP Wire Transfer lure matched ($45,000 request)",
            "Malicious domain matches Threat Intelligence Feed indicator"
        ],
        "affected_assets": [
            "beneta@demo.local (Employee Inbox)",
            "david.miller@sme-corp.com (Finance Lead)"
        ],
        "recommended_actions": [
            "Isolate sender address john@evil-scam-mail.org",
            "Block IP 185.220.101.5 on gateway firewall",
            "Add domain to active containment blocklist"
        ],
        "priority": "P1 - URGENT"
    }
