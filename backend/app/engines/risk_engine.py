from typing import List, Dict, Any
from app.ml.predictor import predict_threat_probability

def calculate_severity(risk_score: int, thresholds: Dict[str, int] = None) -> str:
    if not thresholds:
        thresholds = {"critical": 90, "high": 70, "medium": 50}
        
    crit = thresholds.get("critical", 90)
    high = thresholds.get("high", 70)
    med = thresholds.get("medium", 50)
    
    if risk_score >= crit:
        return "CRITICAL"
    elif risk_score >= high:
        return "HIGH"
    elif risk_score >= med:
        return "MEDIUM"
    elif risk_score >= 30:
        return "LOW"
    else:
        return "INFO"

def calculate_classification(risk_score: int, source_type: str, factors: List[Dict[str, Any]]) -> str:
    if risk_score < 30:
        return "SAFE"
    elif risk_score < 50:
        return "SUSPICIOUS"
    
    categories = [f.get("category", "") for f in factors]
    if "DIGITAL_FRAUD" in categories or "FRAUD_INDICATOR" in categories:
        return "FRAUD"
    elif "EXECUTABLE_PAYLOAD" in categories or "MACRO_THREAT" in categories:
        return "MALICIOUS"
    else:
        return "PHISHING"

def evaluate_unified_risk(
    source_type: str,
    rule_score: int,
    factors: List[Dict[str, Any]],
    ml_features: Dict[str, Any],
    threat_intel_match: int = 0,
    thresholds: Dict[str, int] = None
) -> Dict[str, Any]:
    # 1. ML Model Score
    ml_res = predict_threat_probability(ml_features)
    ml_score = ml_res["ml_risk_score"]
    
    # 2. Transparent, evidence-first scoring.
    # The displayed factor weights form ``rule_score``.  The ML model and a
    # verified threat-intelligence hit refine that evidence, rather than
    # counting the number of factors a second time.
    evidence_component = round(rule_score * 0.75)
    ml_component = round(ml_score * 0.15)
    threat_intel_component = round(threat_intel_match * 0.10)
    weighted_score = evidence_component + ml_component + threat_intel_component

    # A critical, directly observed indicator (for example a disguised PE
    # executable) must not be diluted below a high-risk result by the model.
    critical_threshold = thresholds.get("critical", 90) if thresholds else 90
    high_threshold = thresholds.get("high", 70) if thresholds else 70
    if any(f.get("severity") == "CRITICAL" for f in factors):
        weighted_score = max(weighted_score, critical_threshold)
    elif sum(1 for f in factors if f.get("severity") == "HIGH") >= 2:
        weighted_score = max(weighted_score, high_threshold)
    elif threat_intel_match >= 90:
        weighted_score = max(weighted_score, high_threshold)

    final_risk_score = round(min(100, max(0, weighted_score)))
    severity = calculate_severity(final_risk_score, thresholds)
    classification = calculate_classification(final_risk_score, source_type, factors)
    
    # Confidence calculation based on indicator convergence
    indicator_convergence = sum(1 for f in factors if f.get("severity") in ["HIGH", "CRITICAL"])
    confidence = min(98, round(70 + indicator_convergence * 8 + (ml_res["probability"] * 15)))
    
    sorted_factors = sorted(factors, key=lambda x: x.get("weight", 0), reverse=True)
    top_reasons = [f["evidence"] for f in sorted_factors[:4]]
    if not top_reasons:
        top_reasons = ["No critical threat indicators or anomaly patterns detected."]
        
    crit_val = thresholds.get("critical", 90) if thresholds else 90
    high_val = thresholds.get("high", 70) if thresholds else 70
    
    if final_risk_score >= crit_val:
        recommendation = "CRITICAL: Immediately isolate endpoint, block domain/IP in firewall, quarantine message, and escalate to SOC Analyst."
    elif final_risk_score >= high_val:
        recommendation = "HIGH RISK: Quarantine content, alert security team, and block associated domain indicators."
    elif final_risk_score >= 50:
        recommendation = "MEDIUM RISK: Flag with prominent user warning header, hold for analyst review."
    elif final_risk_score >= 30:
        recommendation = "LOW RISK: Deliver with caution advisory banner."
    else:
        recommendation = "SAFE: Normal delivery allowed. No automated defense action required."
        
    explanation = {
        "verdict": f"Likely {classification.lower()}" if final_risk_score >= 50 else "Safe / Low Risk",
        "risk_score": final_risk_score,
        "confidence_percentage": confidence,
        "score_breakdown": {
            "rule_score": rule_score,
            "evidence_component": evidence_component,
            "ml_model_score": ml_score,
            "ml_component": ml_component,
            "threat_intel_score": threat_intel_match,
            "threat_intel_component": threat_intel_component
        },
        "top_reasons": top_reasons,
        "detected_factors": sorted_factors,
        "recommendation": recommendation,
        "ml_metadata": {
            "model_version": ml_res["model_version"],
            "metrics": ml_res["model_metrics"]
        }
    }
    
    return {
        "risk_score": final_risk_score,
        "severity": severity,
        "classification": classification,
        "confidence": confidence,
        "factors": sorted_factors,
        "explanation": explanation,
        "recommendation": recommendation
    }
