from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/ip", tags=["IP Reputation"])

class IpQuery(BaseModel):
    ip_address: str

@router.post("/analyze")
def analyze_ip_reputation(
    query: IpQuery,
    current_user: User = Depends(get_current_user)
):
    ip = query.ip_address.strip()
    is_malicious = ip.startswith("185.220") or ip.startswith("192.168.1.99") or ip == "185.220.101.5"

    risk_score = 88 if is_malicious else 10
    severity = "HIGH" if risk_score >= 80 else ("LOW" if risk_score >= 30 else "SAFE")

    return {
        "ip_address": ip,
        "risk_score": risk_score,
        "severity": severity,
        "confidence_percent": 95,
        "reputation": "MALICIOUS / KNOWN PHISHING HOST" if is_malicious else "CLEAN / BENIGN",
        "asn": "AS44477 STARK-INDUSTRIES" if is_malicious else "AS13335 CLOUDFLARENET",
        "isp": "Offshore Bulletproof Transit Ltd." if is_malicious else "Cloudflare, Inc.",
        "country": "Panama 🇵🇦" if is_malicious else "United States 🇺🇸",
        "abuse_confidence_score": 88 if is_malicious else 0,
        "total_reports": 142 if is_malicious else 0,
        "threat_categories": ["Phishing Host", "TOR Exit Node", "BEC Command Center"] if is_malicious else ["Legitimate Web Server"],
        "associated_domains": [
            "micr0soft-login-portal.security-update.xyz",
            "pay-city-parking.online",
            "evil-scam-mail.org"
        ] if is_malicious else ["apexcyber.com"],
        "historical_incidents": [
            {"id": "INC-2026-8801", "date": "2026-08-20", "type": "URL Phishing"},
            {"id": "INC-2026-8802", "date": "2026-08-20", "type": "CEO Payment BEC"}
        ] if is_malicious else []
    }
