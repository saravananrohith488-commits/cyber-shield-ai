from datetime import datetime, timedelta
import random
from sqlalchemy.orm import Session
from app.models.policy import ResponsePolicy, ResponseAction
from app.models.incident import Incident, IncidentEvent, IncidentIndicator
from app.models.audit import AuditLog, SystemSetting
from app.models.threat import ThreatIndicator

ACTION_PRIORITY = {
    "CREATE_INCIDENT": 1,
    "SIMULATE_QUARANTINE": 2,
    "SIMULATE_BLOCK": 3,
    "ALERT_ANALYST": 4,
    "NOTIFY_ADMIN": 5,
    "FLAG_INDICATOR": 6
}

def execute_autonomous_policy(
    db: Session,
    organization_id: str,
    source_type: str,
    title: str,
    description: str,
    risk_assessment: dict,
    submitted_by_id: str = None
) -> dict:
    risk_score = risk_assessment["risk_score"]
    severity = risk_assessment["severity"]
    classification = risk_assessment["classification"]
    confidence = risk_assessment["confidence"]
    factors = risk_assessment["factors"]
    
    # 0. Check System Settings
    settings_items = db.query(SystemSetting).filter(SystemSetting.organization_id == organization_id).all()
    settings_dict = {s.setting_key: s.setting_value for s in settings_items}
    
    auto_enabled = settings_dict.get("autonomous_response_enabled", "true").lower() == "true"
    if not auto_enabled:
        # Autonomous engine disabled by Admin setting
        return {
            "incident": None,
            "triggered_policies": [],
            "executed_actions": []
        }
        
    # 1. Check matching active policies
    active_policies = db.query(ResponsePolicy).filter(
        ResponsePolicy.organization_id == organization_id,
        ResponsePolicy.is_enabled == True
    ).all()
    
    triggered_policies = []
    actions_to_execute = set()
    
    for policy in active_policies:
        if policy.min_risk_score <= risk_score <= policy.max_risk_score:
            if not policy.trigger_severities or severity in policy.trigger_severities:
                if not policy.trigger_categories or classification in policy.trigger_categories:
                    triggered_policies.append(policy)
                    for act in (policy.actions or []):
                        actions_to_execute.add(act)
                    
    # Default policy fallback if score >= 50 and no custom policy matched
    if not triggered_policies:
        if risk_score >= 85:
            actions_to_execute.update(["CREATE_INCIDENT", "SIMULATE_QUARANTINE", "ALERT_ANALYST", "FLAG_INDICATOR", "NOTIFY_ADMIN"])
        elif risk_score >= 70:
            actions_to_execute.update(["CREATE_INCIDENT", "ALERT_ANALYST", "FLAG_INDICATOR"])
        elif risk_score >= 50:
            actions_to_execute.update(["CREATE_INCIDENT", "FLAG_INDICATOR"])
            
    # Sort executed actions into stable order
    sorted_actions = sorted(list(actions_to_execute), key=lambda a: ACTION_PRIORITY.get(a, 99))
    
    # 2. Check Deduplication Window (5 Minutes)
    recent_window = datetime.utcnow() - timedelta(minutes=5)
    existing_inc = db.query(Incident).filter(
        Incident.organization_id == organization_id,
        Incident.source_type == source_type,
        Incident.title == title,
        Incident.created_at >= recent_window
    ).first()
    
    incident = existing_inc
    if not incident and ("CREATE_INCIDENT" in actions_to_execute or risk_score >= 50):
        # Generate safe unique incident number
        now_str = datetime.utcnow().strftime('%Y%m%d-%H%M%S')
        rand_num = random.randint(1000, 9999)
        inc_num = f"INC-{now_str}-{rand_num}"
        
        incident = Incident(
            incident_number=inc_num,
            organization_id=organization_id,
            source_type=source_type,
            title=title,
            description=description,
            severity=severity,
            status="TRIAGED" if risk_score >= 85 else "NEW",
            classification=classification,
            risk_score=risk_score,
            confidence=confidence,
            submitted_by_id=submitted_by_id
        )
        db.add(incident)
        db.flush()
        
        # Timeline submission event
        evt_sub = IncidentEvent(
            incident_id=incident.id,
            event_type="SUBMITTED",
            description=f"Suspicious {source_type} submitted for AI risk analysis.",
            actor_name="User / Employee"
        )
        db.add(evt_sub)
        
        # Risk scored event
        evt_risk = IncidentEvent(
            incident_id=incident.id,
            event_type="RISK_SCORED",
            description=f"AI Risk Engine computed score: {risk_score}/100 ({severity} severity, {classification} verdict).",
            actor_name="CyberShield AI Risk Engine",
            metadata_json=risk_assessment.get("explanation")
        )
        db.add(evt_risk)
        
        # Attach indicators
        for f in factors:
            ind_val = f.get("evidence", "")[:255]
            ind_type = f.get("category", "KEYWORD")
            ind = IncidentIndicator(
                incident_id=incident.id,
                indicator_type=ind_type,
                indicator_value=ind_val,
                risk_weight=f.get("weight", 30)
            )
            db.add(ind)
            
    # 3. Execute Autonomous Actions
    executed_action_records = []
    for act_type in sorted_actions:
        exec_details = f"Autonomous Action '{act_type}' executed for {source_type} (Risk: {risk_score}/100)"
        
        if act_type == "SIMULATE_QUARANTINE":
            exec_details = f"[SIMULATION] Quarantined item in SME sandbox buffer. Isolated from employee inbox/browser."
        elif act_type == "SIMULATE_BLOCK":
            exec_details = f"[SIMULATION] Added domain indicators to firewall & proxy blocklist."
        elif act_type == "FLAG_INDICATOR":
            for f in factors:
                if f.get("severity") in ["HIGH", "CRITICAL"]:
                    # Clean extraction of indicator string
                    val = f.get("evidence", "")[:100]
                    existing_ti = db.query(ThreatIndicator).filter(ThreatIndicator.indicator_value == val).first()
                    if not existing_ti:
                        ti = ThreatIndicator(
                            indicator_value=val,
                            type=f.get("category", "DOMAIN"),
                            source="CyberShield Autonomous Agent",
                            severity=f.get("severity", "HIGH"),
                            description=f"Auto-flagged from Incident {incident.incident_number if incident else 'Scan'}"
                        )
                        db.add(ti)
                        
        resp_act = ResponseAction(
            organization_id=organization_id,
            policy_id=triggered_policies[0].id if triggered_policies else None,
            incident_id=incident.id if incident else None,
            action_type=act_type,
            status="SUCCESS",
            execution_details=exec_details
        )
        db.add(resp_act)
        executed_action_records.append(act_type)
        
        if incident:
            evt_act = IncidentEvent(
                incident_id=incident.id,
                event_type="ACTION_EXECUTED",
                description=exec_details,
                actor_name="CyberShield Autonomous Policy Agent"
            )
            db.add(evt_act)
            
    # 4. Audit Log
    audit = AuditLog(
        organization_id=organization_id,
        user_id=submitted_by_id,
        user_email="system@cybershield.local",
        user_role="AUTONOMOUS_AGENT",
        action="ANALYSIS_AND_POLICY_EXECUTION",
        resource=f"{source_type}:{incident.incident_number if incident else 'DIRECT_SCAN'}",
        details=f"Analyzed {source_type}. Risk: {risk_score}/100. Autonomous actions: {', '.join(executed_action_records)}"
    )
    db.add(audit)
    db.commit()
    
    return {
        "incident": incident,
        "triggered_policies": [p.name for p in triggered_policies],
        "executed_actions": executed_action_records
    }
