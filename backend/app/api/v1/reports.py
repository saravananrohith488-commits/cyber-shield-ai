from datetime import datetime
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.organization import Organization
from app.models.incident import Incident

router = APIRouter(prefix="/reports", tags=["Executive Reports"])

@router.get("/summary")
def generate_executive_summary_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    org = db.query(Organization).filter(Organization.id == current_user.organization_id).first()
    incidents = db.query(Incident).filter(Incident.organization_id == current_user.organization_id).all()
    
    total = len(incidents)
    critical = sum(1 for i in incidents if i.severity == "CRITICAL")
    high = sum(1 for i in incidents if i.severity == "HIGH")
    contained = sum(1 for i in incidents if i.status in ["CONTAINED", "RESOLVED"])
    
    top_vectors = {}
    for i in incidents:
        top_vectors[i.source_type] = top_vectors.get(i.source_type, 0) + 1
        
    return {
        "report_title": "CyberShield AI — Executive SME Cybersecurity Posture Report",
        "generated_at": datetime.utcnow().isoformat(),
        "organization": org.name if org else "Acme SME Corp",
        "executive_summary": (
            f"During the current evaluation cycle, CyberShield AI monitored and protected {org.name if org else 'Acme SME Corp'}. "
            f"A total of {total} security threats were analyzed. Autonomous defense policies contained {contained} high-risk vectors, "
            f"reducing human triage effort while preserving strict auditability."
        ),
        "statistics": {
            "total_incidents_analyzed": total,
            "critical_threats": critical,
            "high_threats": high,
            "contained_rate_percent": round((contained / total * 100)) if total > 0 else 100,
            "top_attack_vectors": top_vectors
        },
        "recommendations": [
            "Enforce mandatory multi-factor authentication (MFA) for all SME email accounts.",
            "Conduct quarterly phishing simulation training for high-risk departments (Finance & HR).",
            "Maintain automated quarantine policy for URLs with risk scores >= 70."
        ]
    }
