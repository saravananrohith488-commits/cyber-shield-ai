import re
from typing import List, Optional
from app.engines.url_engine import analyze_url_static

URGENCY_PATTERNS = [
    r"urgent", r"immediately", r"action required", r"account suspended",
    r"verify now", r"password expires", r"unauthorized login", r"security alert",
    r"wire transfer", r"invoice past due", r"bank details", r"gift card", r"payroll"
]

FINANCIAL_PATTERNS = [
    r"invoice", r"payment", r"bank transfer", r"routing number", r"wire",
    r"gift cards", r"purchase order", r"overdue", r"remittance", r"bitcoin"
]

def extract_urls(text: str) -> List[str]:
    url_pattern = r'https?://[^\s<>"]+|www\.[^\s<>"]+'
    return re.findall(url_pattern, text)

def parse_sender(sender_str: str) -> dict:
    # Example: "CEO John <john@scam-mail.org>" or "john@scam-mail.org"
    match = re.match(r'^(.*?)\s*<([^>]+)>$', sender_str.strip())
    if match:
        display_name = match.group(1).strip('"\' ')
        email_addr = match.group(2).strip()
    else:
        display_name = ""
        email_addr = sender_str.strip()
        
    parts = email_addr.split('@')
    domain = parts[1].lower() if len(parts) > 1 else email_addr.lower()
    return {
        "display_name": display_name,
        "email": email_addr,
        "domain": domain
    }

def analyze_email_content(
    sender: str,
    recipient: str,
    subject: str,
    body_text: str,
    headers_text: Optional[str] = None
) -> dict:
    sender_info = parse_sender(sender)
    factors = []
    rule_score = 0
    
    # 1. Sender vs Display Name Impersonation
    disp_name = sender_info["display_name"].lower()
    sender_domain = sender_info["domain"]
    
    if disp_name and any(brand in disp_name for brand in ["microsoft", "google", "paypal", "it support", "ceo", "finance", "admin"]):
        if not any(brand in sender_domain for brand in ["microsoft.com", "google.com", "paypal.com"]):
            rule_score += 35
            factors.append({
                "name": "Display Name vs Domain Mismatch",
                "category": "IMPERSONATION",
                "weight": 35,
                "evidence": f"Display name claims identity '{sender_info['display_name']}' but actual sender domain is external '{sender_domain}'",
                "severity": "CRITICAL"
            })
            
    # 2. Urgency & Pressure Tactics
    found_urgency = [p for p in URGENCY_PATTERNS if re.search(r'\b' + p + r'\b', (subject + " " + body_text).lower())]
    if found_urgency:
        rule_score += 25
        factors.append({
            "name": "Urgency & Psychological Pressure",
            "category": "SOCIAL_ENGINEERING",
            "weight": 25,
            "evidence": f"Email text employs urgent pressure tactics: {', '.join(found_urgency)}",
            "severity": "HIGH"
        })
        
    # 3. Financial / Wire Transfer Request
    found_financial = [p for p in FINANCIAL_PATTERNS if re.search(r'\b' + p + r'\b', (subject + " " + body_text).lower())]
    if found_financial:
        rule_score += 20
        factors.append({
            "name": "Financial / Payment Request Signals",
            "category": "FRAUD_INDICATOR",
            "weight": 20,
            "evidence": f"Email content contains sensitive financial keywords: {', '.join(found_financial)}",
            "severity": "HIGH"
        })
        
    # 4. Embedded URL Extraction & Risk Analysis
    extracted = extract_urls(body_text)
    url_results = []
    max_url_risk = 0
    
    for link in extracted[:5]:  # Analyze top 5 links
        res = analyze_url_static(link)
        url_results.append(res)
        if res["rule_score"] > max_url_risk:
            max_url_risk = res["rule_score"]
            
    if max_url_risk >= 70:
        rule_score += 35
        factors.append({
            "name": "High-Risk Malicious Link Embedded",
            "category": "MALICIOUS_LINK",
            "weight": 35,
            "evidence": f"Email contains embedded link with high risk score ({max_url_risk}/100)",
            "severity": "CRITICAL"
        })
    elif len(extracted) > 0 and max_url_risk < 70:
        rule_score += 10
        
    # 5. Header Analysis (SPF, DKIM, DMARC parsing if provided)
    header_anomaly = False
    if headers_text:
        headers_lower = headers_text.lower()
        spf_fail = "spf=fail" in headers_lower or "spf=softfail" in headers_lower
        dkim_fail = "dkim=fail" in headers_lower
        dmarc_fail = "dmarc=fail" in headers_lower
        
        if spf_fail or dkim_fail or dmarc_fail:
            header_anomaly = True
            rule_score += 30
            failed_checks = []
            if spf_fail: failed_checks.append("SPF")
            if dkim_fail: failed_checks.append("DKIM")
            if dmarc_fail: failed_checks.append("DMARC")
            
            factors.append({
                "name": "Email Authentication Failure",
                "category": "HEADER_AUTHENTICATION",
                "weight": 30,
                "evidence": f"Failed email authentication protocols: {', '.join(failed_checks)}",
                "severity": "HIGH"
            })
            
    rule_score = min(100, rule_score)
    
    return {
        "sender_info": sender_info,
        "recipient": recipient,
        "subject": subject,
        "extracted_urls": url_results,
        "header_anomaly": header_anomaly,
        "urgency_count": len(found_urgency),
        "financial_count": len(found_financial),
        "rule_score": rule_score,
        "factors": factors
    }
