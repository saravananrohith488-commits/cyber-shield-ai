import base64
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.analysis import UrlAnalysis, EmailAnalysis, MessageAnalysis, QrAnalysis, FileAnalysis
from app.models.threat import ThreatIndicator
from app.models.audit import SystemSetting
from app.schemas.analyze import (
    UrlAnalyzeRequest, EmailAnalyzeRequest, MessageAnalyzeRequest,
    QrAnalyzeRequest, FileAnalyzeRequest, AnalysisResponse
)
from app.engines.url_engine import analyze_url_static
from app.engines.email_engine import analyze_email_content
from app.engines.fraud_engine import analyze_message_fraud
from app.engines.qr_engine import analyze_qr_payload
from app.engines.file_engine import analyze_file_metadata
from app.engines.risk_engine import evaluate_unified_risk
from app.engines.policy_engine import execute_autonomous_policy

router = APIRouter(prefix="/analyze", tags=["Threat Analyzers"])

def get_org_thresholds(db: Session, org_id: str) -> dict:
    settings_items = db.query(SystemSetting).filter(SystemSetting.organization_id == org_id).all()
    s_map = {s.setting_key: s.setting_value for s in settings_items}
    return {
        "critical": int(s_map.get("critical_threshold", 90)),
        "high": int(s_map.get("high_threshold", 70)),
        "medium": int(s_map.get("medium_threshold", 50))
    }

def check_threat_intel_match(db: Session, indicator_value: str) -> int:
    if not indicator_value or len(indicator_value) < 3:
        return 0
    clean_val = indicator_value.strip().lower()
    match = db.query(ThreatIndicator).filter(
        ThreatIndicator.indicator_value == clean_val
    ).first()
    if not match:
        match = db.query(ThreatIndicator).filter(
            ThreatIndicator.indicator_value.ilike(f"%{clean_val}%")
        ).first()
    if match:
        return match.confidence_score
    return 0

@router.post("/url", response_model=AnalysisResponse)
def analyze_url(
    req: UrlAnalyzeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    url_res = analyze_url_static(req.url)
    threat_match = check_threat_intel_match(db, url_res["domain"])
    thresholds = get_org_thresholds(db, current_user.organization_id)
    
    ml_features = {
        "url_length": len(req.url),
        "domain_entropy": url_res["entropy"],
        "subdomain_count": url_res["subdomain_count"],
        "brand_impersonation_score": url_res["brand_impersonation"]["similarity_score"],
        "urgency_keyword_count": 0,
        "payment_keyword_count": 0,
        "header_anomaly_flag": 0,
        "threat_intel_match_score": threat_match
    }
    
    risk_assessment = evaluate_unified_risk(
        source_type="URL",
        rule_score=url_res["rule_score"],
        factors=url_res["factors"],
        ml_features=ml_features,
        threat_intel_match=threat_match,
        thresholds=thresholds
    )
    
    policy_res = execute_autonomous_policy(
        db=db,
        organization_id=current_user.organization_id,
        source_type="URL",
        title=f"Suspicious URL: {url_res['domain']}",
        description=f"Analyzed URL: {req.url}",
        risk_assessment=risk_assessment,
        submitted_by_id=current_user.id
    )
    
    analysis_record = UrlAnalysis(
        organization_id=current_user.organization_id,
        user_id=current_user.id,
        target_url=req.url,
        domain=url_res["domain"],
        risk_score=risk_assessment["risk_score"],
        severity=risk_assessment["severity"],
        classification=risk_assessment["classification"],
        confidence=risk_assessment["confidence"],
        factors_json=risk_assessment["factors"],
        explanation_json=risk_assessment["explanation"]
    )
    db.add(analysis_record)
    db.commit()
    
    return {
        "analysis_id": analysis_record.id,
        "source_type": "URL",
        "target_summary": req.url,
        "risk_score": risk_assessment["risk_score"],
        "severity": risk_assessment["severity"],
        "classification": risk_assessment["classification"],
        "confidence": risk_assessment["confidence"],
        "factors": risk_assessment["factors"],
        "explanation": risk_assessment["explanation"],
        "recommendation": risk_assessment["recommendation"],
        "incident_number": policy_res["incident"].incident_number if policy_res.get("incident") else None,
        "executed_actions": policy_res["executed_actions"]
    }

@router.post("/email", response_model=AnalysisResponse)
def analyze_email(
    req: EmailAnalyzeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    email_res = analyze_email_content(
        sender=req.sender,
        recipient=req.recipient,
        subject=req.subject,
        body_text=req.body_text,
        headers_text=req.headers_text
    )
    
    threat_match = check_threat_intel_match(db, email_res["sender_info"]["domain"])
    thresholds = get_org_thresholds(db, current_user.organization_id)
    
    ml_features = {
        "url_length": 50,
        "domain_entropy": 3.2,
        "subdomain_count": 1,
        "brand_impersonation_score": 80 if any(f["category"] == "IMPERSONATION" for f in email_res["factors"]) else 0,
        "urgency_keyword_count": email_res["urgency_count"],
        "payment_keyword_count": email_res["financial_count"],
        "header_anomaly_flag": 1 if email_res["header_anomaly"] else 0,
        "threat_intel_match_score": threat_match
    }
    
    risk_assessment = evaluate_unified_risk(
        source_type="EMAIL",
        rule_score=email_res["rule_score"],
        factors=email_res["factors"],
        ml_features=ml_features,
        threat_intel_match=threat_match,
        thresholds=thresholds
    )
    
    policy_res = execute_autonomous_policy(
        db=db,
        organization_id=current_user.organization_id,
        source_type="EMAIL",
        title=f"Phishing Email: '{req.subject}' from {req.sender}",
        description=f"Sender: {req.sender}\nSubject: {req.subject}\nBody snippet: {req.body_text[:200]}",
        risk_assessment=risk_assessment,
        submitted_by_id=current_user.id
    )
    
    analysis_record = EmailAnalysis(
        organization_id=current_user.organization_id,
        user_id=current_user.id,
        sender=req.sender,
        recipient=req.recipient,
        subject=req.subject,
        body_text=req.body_text,
        headers_text=req.headers_text,
        phishing_score=risk_assessment["risk_score"],
        fraud_score=email_res["financial_count"] * 25,
        risk_score=risk_assessment["risk_score"],
        severity=risk_assessment["severity"],
        classification=risk_assessment["classification"],
        confidence=risk_assessment["confidence"],
        factors_json=risk_assessment["factors"],
        explanation_json=risk_assessment["explanation"],
        extracted_urls=email_res["extracted_urls"]
    )
    db.add(analysis_record)
    db.commit()
    
    return {
        "analysis_id": analysis_record.id,
        "source_type": "EMAIL",
        "target_summary": f"Email from {req.sender}: '{req.subject}'",
        "risk_score": risk_assessment["risk_score"],
        "severity": risk_assessment["severity"],
        "classification": risk_assessment["classification"],
        "confidence": risk_assessment["confidence"],
        "factors": risk_assessment["factors"],
        "explanation": risk_assessment["explanation"],
        "recommendation": risk_assessment["recommendation"],
        "incident_number": policy_res["incident"].incident_number if policy_res.get("incident") else None,
        "executed_actions": policy_res["executed_actions"]
    }

@router.post("/message", response_model=AnalysisResponse)
def analyze_message(
    req: MessageAnalyzeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    msg_res = analyze_message_fraud(req.message_body, req.channel, req.sender_info)
    thresholds = get_org_thresholds(db, current_user.organization_id)
    
    ml_features = {
        "url_length": 30,
        "domain_entropy": 3.0,
        "subdomain_count": 0,
        "brand_impersonation_score": 50 if msg_res["detected_tactics"] else 0,
        "urgency_keyword_count": len(msg_res["detected_tactics"]),
        "payment_keyword_count": 1 if "INVOICE_FRAUD" in msg_res["detected_tactics"] else 0,
        "header_anomaly_flag": 0,
        "threat_intel_match_score": 0
    }
    
    risk_assessment = evaluate_unified_risk(
        source_type="MESSAGE",
        rule_score=msg_res["rule_score"],
        factors=msg_res["factors"],
        ml_features=ml_features,
        thresholds=thresholds
    )
    
    policy_res = execute_autonomous_policy(
        db=db,
        organization_id=current_user.organization_id,
        source_type="MESSAGE",
        title=f"Fraud Message Alert ({req.channel})",
        description=f"Message body: {req.message_body[:200]}",
        risk_assessment=risk_assessment,
        submitted_by_id=current_user.id
    )
    
    record = MessageAnalysis(
        organization_id=current_user.organization_id,
        user_id=current_user.id,
        channel=req.channel,
        sender_info=req.sender_info,
        message_body=req.message_body,
        risk_score=risk_assessment["risk_score"],
        severity=risk_assessment["severity"],
        classification=risk_assessment["classification"],
        confidence=risk_assessment["confidence"],
        factors_json=risk_assessment["factors"],
        explanation_json=risk_assessment["explanation"]
    )
    db.add(record)
    db.commit()
    
    return {
        "analysis_id": record.id,
        "source_type": "MESSAGE",
        "target_summary": f"SMS/Chat message: '{req.message_body[:60]}...'",
        "risk_score": risk_assessment["risk_score"],
        "severity": risk_assessment["severity"],
        "classification": risk_assessment["classification"],
        "confidence": risk_assessment["confidence"],
        "factors": risk_assessment["factors"],
        "explanation": risk_assessment["explanation"],
        "recommendation": risk_assessment["recommendation"],
        "incident_number": policy_res["incident"].incident_number if policy_res.get("incident") else None,
        "executed_actions": policy_res["executed_actions"]
    }

@router.post("/qr", response_model=AnalysisResponse)
def analyze_qr(
    req: QrAnalyzeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    qr_res = analyze_qr_payload(req.payload_text)
    thresholds = get_org_thresholds(db, current_user.organization_id)
    
    # QR URL ML Pipeline Reuse
    threat_match = 0
    url_len = len(req.payload_text)
    entropy = 2.5
    subdomains = 0
    brand_score = 0
    
    if qr_res.get("url_analysis"):
        u_info = qr_res["url_analysis"]
        url_len = len(u_info["url"])
        entropy = u_info["entropy"]
        subdomains = u_info["subdomain_count"]
        brand_score = u_info["brand_impersonation"]["similarity_score"]
        threat_match = check_threat_intel_match(db, u_info["domain"])
        
    ml_features = {
        "url_length": url_len,
        "domain_entropy": entropy,
        "subdomain_count": subdomains,
        "brand_impersonation_score": brand_score,
        "urgency_keyword_count": 0,
        "payment_keyword_count": 0,
        "header_anomaly_flag": 0,
        "threat_intel_match_score": threat_match
    }
    
    risk_assessment = evaluate_unified_risk(
        source_type="QR",
        rule_score=qr_res["rule_score"],
        factors=qr_res["factors"],
        ml_features=ml_features,
        threat_intel_match=threat_match,
        thresholds=thresholds
    )
    
    policy_res = execute_autonomous_policy(
        db=db,
        organization_id=current_user.organization_id,
        source_type="QR",
        title=f"Quishing QR Code Scan Alert",
        description=f"Decoded payload: {req.payload_text}",
        risk_assessment=risk_assessment,
        submitted_by_id=current_user.id
    )
    
    record = QrAnalysis(
        organization_id=current_user.organization_id,
        user_id=current_user.id,
        decoded_payload=req.payload_text,
        is_url=qr_res["is_url"],
        risk_score=risk_assessment["risk_score"],
        severity=risk_assessment["severity"],
        classification=risk_assessment["classification"],
        confidence=risk_assessment["confidence"],
        factors_json=risk_assessment["factors"],
        explanation_json=risk_assessment["explanation"]
    )
    db.add(record)
    db.commit()
    
    return {
        "analysis_id": record.id,
        "source_type": "QR",
        "target_summary": f"Decoded QR Payload: {req.payload_text}",
        "risk_score": risk_assessment["risk_score"],
        "severity": risk_assessment["severity"],
        "classification": risk_assessment["classification"],
        "confidence": risk_assessment["confidence"],
        "factors": risk_assessment["factors"],
        "explanation": risk_assessment["explanation"],
        "recommendation": risk_assessment["recommendation"],
        "incident_number": policy_res["incident"].incident_number if policy_res.get("incident") else None,
        "executed_actions": policy_res["executed_actions"]
    }

@router.post("/file", response_model=AnalysisResponse)
def analyze_file(
    req: FileAnalyzeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    raw_bytes = b""
    if req.file_base64:
        try:
            # Strip base64 data URL prefix if present
            base64_str = req.file_base64.split(',')[-1]
            raw_bytes = base64.b64decode(base64_str)
        except Exception:
            pass
            
    file_res = analyze_file_metadata(req.filename, req.file_size_bytes, raw_bytes)
    thresholds = get_org_thresholds(db, current_user.organization_id)
    
    ml_features = {
        "url_length": 30,
        "domain_entropy": 3.0,
        "subdomain_count": 0,
        "brand_impersonation_score": 75 if any(f["category"] == "MASQUERADING" for f in file_res["factors"]) else 0,
        "urgency_keyword_count": 0,
        "payment_keyword_count": 0,
        "header_anomaly_flag": 1 if any(f["category"] == "OBFUSCATION" for f in file_res["factors"]) else 0,
        "threat_intel_match_score": 0
    }
    
    risk_assessment = evaluate_unified_risk(
        source_type="FILE",
        rule_score=file_res["rule_score"],
        factors=file_res["factors"],
        ml_features=ml_features,
        thresholds=thresholds
    )
    
    policy_res = execute_autonomous_policy(
        db=db,
        organization_id=current_user.organization_id,
        source_type="FILE",
        title=f"Suspicious Attachment: {req.filename}",
        description=f"Filename: {req.filename}, Size: {req.file_size_bytes} bytes, SHA256: {file_res['file_hash']}",
        risk_assessment=risk_assessment,
        submitted_by_id=current_user.id
    )
    
    record = FileAnalysis(
        organization_id=current_user.organization_id,
        user_id=current_user.id,
        filename=req.filename,
        file_size_bytes=req.file_size_bytes,
        mime_type="application/octet-stream",
        file_hash=file_res["file_hash"],
        risk_score=risk_assessment["risk_score"],
        severity=risk_assessment["severity"],
        classification=risk_assessment["classification"],
        confidence=risk_assessment["confidence"],
        factors_json=risk_assessment["factors"],
        explanation_json=risk_assessment["explanation"]
    )
    db.add(record)
    db.commit()
    
    return {
        "analysis_id": record.id,
        "source_type": "FILE",
        "target_summary": f"Attachment file: '{req.filename}' ({req.file_size_bytes} bytes)",
        "risk_score": risk_assessment["risk_score"],
        "severity": risk_assessment["severity"],
        "classification": risk_assessment["classification"],
        "confidence": risk_assessment["confidence"],
        "factors": risk_assessment["factors"],
        "explanation": risk_assessment["explanation"],
        "recommendation": risk_assessment["recommendation"],
        "incident_number": policy_res["incident"].incident_number if policy_res.get("incident") else None,
        "executed_actions": policy_res["executed_actions"]
    }
