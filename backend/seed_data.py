import sys
import os
from datetime import datetime, timedelta

# Ensure backend root is on sys.path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.db.database import SessionLocal, engine, Base
from app.core.security import get_password_hash
from app.models import (
    Organization, User, Incident, IncidentEvent, IncidentIndicator,
    ThreatIndicator, ResponsePolicy, ResponseAction, AwarenessCourse,
    AuditLog, SystemSetting
)

def seed_database():
    print("Starting CyberShield AI Database Seeding...")
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    try:
        # 1. Create Organization
        org = db.query(Organization).filter(Organization.name == "Apex Cyber SME Solutions").first()
        if not org:
            org = Organization(
                name="Apex Cyber SME Solutions",
                industry="Financial & IT Services",
                domain="apexcyber.com",
                security_tier="ENTERPRISE_DEFENSE"
            )
            db.add(org)
            db.flush()
            print(f"Created SME Organization: {org.name}")
            
        # 2. Create / Update Users with valid bcrypt password hash
        users_data = [
            {"email": "nithin@demo.local", "name": "Nithin (SOC Admin)", "role": "ADMIN", "dept": "Cyber Security"},
            {"email": "dhakshatha@demo.local", "name": "Dhakshatha (Security Analyst)", "role": "SECURITY_ANALYST", "dept": "SOC Operations"},
            {"email": "beneta@demo.local", "name": "Beneta (Finance Associate)", "role": "EMPLOYEE", "dept": "Finance"},
            {"email": "superadmin@demo.local", "name": "System Administrator", "role": "SUPER_ADMIN", "dept": "IT Infra"}
        ]
        
        user_map = {}
        for u in users_data:
            existing = db.query(User).filter(User.email == u["email"]).first()
            pwd_hash = get_password_hash("password123")
            if not existing:
                usr = User(
                    organization_id=org.id,
                    email=u["email"],
                    hashed_password=pwd_hash,
                    full_name=u["name"],
                    role=u["role"],
                    department=u["dept"]
                )
                db.add(usr)
                db.flush()
                user_map[u["role"]] = usr
                print(f"Created User: {u['email']} [{u['role']}]")
            else:
                existing.hashed_password = pwd_hash
                existing.full_name = u["name"]
                existing.is_active = True
                user_map[u["role"]] = existing
                print(f"Updated User: {u['email']} [{u['role']}]")

        # 3. Create Default System Settings
        default_settings = [
            ("critical_threshold", "90", "Risk score threshold for Critical severity & quarantine"),
            ("high_threshold", "70", "Risk score threshold for High severity & alerts"),
            ("medium_threshold", "50", "Risk score threshold for Medium severity & warnings"),
            ("autonomous_response_enabled", "true", "Global switch for automated incident creation & response")
        ]
        for key, val, desc in default_settings:
            stg = db.query(SystemSetting).filter(SystemSetting.organization_id == org.id, SystemSetting.setting_key == key).first()
            if not stg:
                db.add(SystemSetting(organization_id=org.id, setting_key=key, setting_value=val, description=desc))

        # 4. Create Default Response Policies
        policies_data = [
            {
                "name": "Critical Phishing & Credential Harvesting Response",
                "desc": "Automated isolation for credential harvesting landing pages and look-alike domains.",
                "min_risk": 85,
                "max_risk": 100,
                "severities": ["CRITICAL", "HIGH"],
                "categories": ["PHISHING", "MALICIOUS"],
                "actions": ["CREATE_INCIDENT", "SIMULATE_QUARANTINE", "SIMULATE_BLOCK", "ALERT_ANALYST", "NOTIFY_ADMIN"]
            },
            {
                "name": "Executive & CEO Payment Fraud Containment",
                "desc": "Intercepts unauthorized wire transfer requests and vendor invoice alterations.",
                "min_risk": 70,
                "max_risk": 100,
                "severities": ["HIGH", "CRITICAL"],
                "categories": ["FRAUD"],
                "actions": ["CREATE_INCIDENT", "SIMULATE_QUARANTINE", "ALERT_ANALYST", "FLAG_INDICATOR"]
            },
            {
                "name": "Suspicious Attachment Triage",
                "desc": "Holds executable attachments or double extensions for static sandbox verification.",
                "min_risk": 60,
                "max_risk": 100,
                "severities": ["MEDIUM", "HIGH", "CRITICAL"],
                "categories": ["MALICIOUS"],
                "actions": ["CREATE_INCIDENT", "SIMULATE_QUARANTINE", "FLAG_INDICATOR"]
            }
        ]
        
        for p in policies_data:
            existing_pol = db.query(ResponsePolicy).filter(ResponsePolicy.name == p["name"]).first()
            if not existing_pol:
                pol = ResponsePolicy(
                    organization_id=org.id,
                    name=p["name"],
                    description=p["desc"],
                    min_risk_score=p["min_risk"],
                    max_risk_score=p["max_risk"],
                    trigger_severities=p["severities"],
                    trigger_categories=p["categories"],
                    actions=p["actions"]
                )
                db.add(pol)
                
        # 5. Threat Intelligence Seed Data with CLEAN Indicators
        threats_seed = [
            {"val": "micr0soft-login-verify.com", "type": "DOMAIN", "sev": "CRITICAL", "desc": "Active credential harvesting domain impersonating Microsoft 365 login portal"},
            {"val": "185.220.101.5", "type": "IP", "sev": "HIGH", "desc": "Command & control (C2) IP associated with phishing proxy campaign"},
            {"val": "invoice-update-secure.org", "type": "DOMAIN", "sev": "HIGH", "desc": "Look-alike payment diversion domain targeting SME vendor payments"},
            {"val": "docusign-verify-account.net", "type": "DOMAIN", "sev": "CRITICAL", "desc": "Fake DocuSign e-signature credential stealing page"},
            {"val": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", "type": "HASH", "sev": "CRITICAL", "desc": "SHA256 signature for malicious macro document container"}
        ]
        
        for t in threats_seed:
            existing_t = db.query(ThreatIndicator).filter(ThreatIndicator.indicator_value == t["val"]).first()
            if not existing_t:
                ti = ThreatIndicator(
                    indicator_value=t["val"],
                    type=t["type"],
                    source="CyberShield Global Threat Feed",
                    confidence_score=95,
                    severity=t["sev"],
                    description=t["desc"]
                )
                db.add(ti)
                
        # 6. Create Realistic SME Incidents
        sample_incidents = [
            {
                "num": "INC-20260820-0001",
                "source": "URL",
                "title": "Microsoft 365 Credential Harvesting Domain",
                "desc": "Submitted URL: http://micr0soft-login-portal.security-update.xyz/login.php",
                "sev": "CRITICAL",
                "status": "TRIAGED",
                "cls": "PHISHING",
                "risk": 94,
                "conf": 95.0,
                "indicators": [
                    ("DOMAIN", "micr0soft-login-portal.security-update.xyz", 40),
                    ("KEYWORD", "login", 20),
                    ("DOMAIN", "security-update.xyz", 25)
                ]
            },
            {
                "num": "INC-20260820-0002",
                "source": "EMAIL",
                "title": "Urgent CEO Wire Transfer Request (Spear Phishing)",
                "desc": "Sender claims to be CEO Johnathan Smith requesting immediate $45,000 wire to new vendor account.",
                "sev": "HIGH",
                "status": "CONTAINED",
                "cls": "FRAUD",
                "risk": 88,
                "conf": 91.0,
                "indicators": [
                    ("EMAIL", "john@evil-scam-mail.org", 35),
                    ("KEYWORD", "wire transfer", 25)
                ]
            },
            {
                "num": "INC-20260820-0003",
                "source": "FILE",
                "title": "Malicious Double Extension Attachment 'Quarterly_Invoice.pdf.exe'",
                "desc": "Employee received email with attachment 'Quarterly_Invoice.pdf.exe'.",
                "sev": "CRITICAL",
                "status": "CONTAINED",
                "cls": "MALICIOUS",
                "risk": 96,
                "conf": 98.0,
                "indicators": [
                    ("HASH", "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", 50),
                    ("KEYWORD", "pdf.exe", 40)
                ]
            },
            {
                "num": "INC-20260820-0004",
                "source": "QR",
                "title": "Quishing QR Code Parking Payment Scam",
                "desc": "Decoded QR Code points to suspicious URL http://pay-city-parking.online/checkout",
                "sev": "MEDIUM",
                "status": "NEW",
                "cls": "PHISHING",
                "risk": 65,
                "conf": 82.0,
                "indicators": [
                    ("URL", "http://pay-city-parking.online/checkout", 10),
                    ("DOMAIN", "pay-city-parking.online", 25)
                ]
            },
            {
                "num": "INC-20260820-0005",
                "source": "MESSAGE",
                "title": "SMS Bank Account Suspension Fraud Alert",
                "desc": "SMS message: 'ALERT: Your SME Chase account is suspended. Click http://bit.ly/chase-verify-now to restore access.'",
                "sev": "HIGH",
                "status": "INVESTIGATING",
                "cls": "FRAUD",
                "risk": 82,
                "conf": 89.0,
                "indicators": [
                    ("URL", "http://bit.ly/chase-verify-now", 30),
                    ("KEYWORD", "account suspended", 25)
                ]
            }
        ]
        
        for inc_item in sample_incidents:
            existing_inc = db.query(Incident).filter(Incident.incident_number == inc_item["num"]).first()
            if not existing_inc:
                inc = Incident(
                    incident_number=inc_item["num"],
                    organization_id=org.id,
                    source_type=inc_item["source"],
                    title=inc_item["title"],
                    description=inc_item["desc"],
                    severity=inc_item["sev"],
                    status=inc_item["status"],
                    classification=inc_item["cls"],
                    risk_score=inc_item["risk"],
                    confidence=inc_item["conf"],
                    submitted_by_id=user_map.get("EMPLOYEE").id if user_map.get("EMPLOYEE") else None,
                    assigned_to_id=user_map.get("SECURITY_ANALYST").id if user_map.get("SECURITY_ANALYST") else None,
                    created_at=datetime.utcnow() - timedelta(hours=inc_item["risk"] % 12)
                )
                db.add(inc)
                db.flush()
                
                # Timeline events
                e1 = IncidentEvent(
                    incident_id=inc.id,
                    event_type="SUBMITTED",
                    description=f"Suspicious {inc_item['source']} submitted to CyberShield AI by Beneta.",
                    actor_name="Beneta (Finance)",
                    created_at=inc.created_at
                )
                e2 = IncidentEvent(
                    incident_id=inc.id,
                    event_type="RISK_SCORED",
                    description=f"AI Engine evaluated risk score: {inc_item['risk']}/100 ({inc_item['sev']} severity).",
                    actor_name="CyberShield AI Risk Engine",
                    created_at=inc.created_at + timedelta(seconds=2)
                )
                e3 = IncidentEvent(
                    incident_id=inc.id,
                    event_type="ACTION_EXECUTED",
                    description="[AUTONOMOUS AGENT] Quarantined payload in SME sandbox. Dhakshatha alerted.",
                    actor_name="CyberShield Autonomous Policy Agent",
                    created_at=inc.created_at + timedelta(seconds=5)
                )
                db.add_all([e1, e2, e3])
                
                # Indicators
                for ind_t, ind_v, ind_w in inc_item["indicators"]:
                    ii = IncidentIndicator(
                        incident_id=inc.id,
                        indicator_type=ind_t,
                        indicator_value=ind_v,
                        risk_weight=ind_w
                    )
                    db.add(ii)
                    
        # 7. Security Awareness Courses
        courses_data = [
            {
                "title": "Phishing Fundamentals & Link Safety",
                "cat": "PHISHING",
                "desc": "Learn how to spot look-alike domain names, suspicious sender headers, and fake login pages.",
                "html": "<h3>Spotting Fake Domains</h3><p>Always inspect the domain name before entering credentials. Look for subtle character swaps like <b>micr0soft</b> instead of <b>microsoft</b>.</p>",
                "quiz": [
                    {"question": "What is typosquatting?", "options": ["A method to speed up typing", "Creating domains with deliberate misspellings of real brands", "Encrypting email attachments", "Installing antivirus software"], "correct_option_index": 1},
                    {"question": "Should you enter your corporate password on an HTTP unencrypted site?", "options": ["Yes, if the link came via email", "No, never enter credentials on unencrypted connections", "Only if it is urgent", "Yes, if it has a corporate logo"], "correct_option_index": 1}
                ]
            },
            {
                "title": "CEO & Business Email Compromise (BEC) Defense",
                "cat": "CEO_FRAUD",
                "desc": "Understand payment diversion tactics, urgent wire requests, and out-of-band verification procedures.",
                "html": "<h3>Verification Rule</h3><p>Never process an urgent wire transfer request or bank detail change based solely on an email request. Always verify via phone call.</p>",
                "quiz": [
                    {"question": "What should you do if an executive emails asking for an immediate wire transfer and says 'Do not call me'?", "options": ["Wire the money immediately", "Pause and verify via a secondary known phone channel", "Forward to all employees", "Ignore and delete the email"], "correct_option_index": 1}
                ]
            }
        ]
        
        for c in courses_data:
            existing_c = db.query(AwarenessCourse).filter(AwarenessCourse.title == c["title"]).first()
            if not existing_c:
                crs = AwarenessCourse(
                    title=c["title"],
                    category=c["cat"],
                    description=c["desc"],
                    content_html=c["html"],
                    duration_minutes=10,
                    quiz_json=c["quiz"]
                )
                db.add(crs)

        # 8. Audit Log Seed
        audit_entry = AuditLog(
            organization_id=org.id,
            user_email="system@cybershield.local",
            user_role="SYSTEM",
            action="DATABASE_SEEDED",
            resource="SEED_DATA",
            details="CyberShield AI database initialized with Nithin (Admin), Dhakshatha (Analyst), and Beneta (Employee)."
        )
        db.add(audit_entry)
        
        db.commit()
        print("Database Seed Completed Successfully!")
        
    except Exception as e:
        db.rollback()
        print(f"Error during seeding: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
