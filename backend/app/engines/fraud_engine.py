import re
from typing import List

FRAUD_PATTERNS = {
    "CEO_FRAUD": [
        r"wire transfer", r"urgent transfer", r"confidential request",
        r"out of office", r"gift card", r"don't call me", r"acquisition"
    ],
    "INVOICE_FRAUD": [
        r"updated bank details", r"new bank account", r"invoice attached",
        r"past due", r"wire immediately", r"swift code", r"iban"
    ],
    "OTP_HARVESTING": [
        r"verification code", r"one time password", r"otp", r"send me the code",
        r"2fa code", r"security code"
    ],
    "PAYROLL_FRAUD": [
        r"direct deposit", r"update payroll", r"bank change", r"paycheck"
    ],
    "BANK_ACCOUNT_SCAM": [
        r"account suspended", r"unusual activity", r"restore access",
        r"account blocked", r"verify your account"
    ]
}

URGENCY_PATTERNS = [
    r"urgent", r"immediately", r"act now", r"today", r"as soon as possible"
]

def analyze_message_fraud(message_body: str, channel: str = "SMS", sender_info: str = "") -> dict:
    text_lower = message_body.lower()
    factors = []
    rule_score = 0
    detected_tactics = []
    
    for tactic, patterns in FRAUD_PATTERNS.items():
        matches = [p for p in patterns if re.search(r'\b' + p + r'\b', text_lower)]
        if matches:
            detected_tactics.append(tactic)
            weight = 30 if tactic in ["CEO_FRAUD", "INVOICE_FRAUD"] else 25
            rule_score += weight
            
            factors.append({
                "name": f"Digital Fraud Pattern: {tactic.replace('_', ' ')}",
                "category": "DIGITAL_FRAUD",
                "weight": weight,
                "evidence": f"Detected fraud phrase indicators: {', '.join(matches)}",
                "severity": "HIGH"
            })

    # A message may be a scam even when it does not contain a named fraud
    # tactic.  Record pressure language separately so users can see why it
    # raised the score.
    urgency_matches = [p for p in URGENCY_PATTERNS if re.search(r'\b' + p + r'\b', text_lower)]
    if urgency_matches:
        rule_score += 15
        factors.append({
            "name": "Urgency / Pressure Language",
            "category": "SOCIAL_ENGINEERING",
            "weight": 15,
            "evidence": f"Message pressures the recipient to act quickly: {', '.join(urgency_matches)}",
            "severity": "MEDIUM"
        })
            
    # Check for shortener URLs or links in SMS
    if re.search(r'https?://(bit\.ly|tinyurl|t\.co|goo\.gl|cutt\.ly)', text_lower):
        rule_score += 25
        factors.append({
            "name": "Shortened / Obfuscated Link in Message",
            "category": "OBFUSCATION",
            "weight": 25,
            "evidence": "Message contains URL shortener domain commonly used to hide malicious phishing landing pages",
            "severity": "HIGH"
        })
        
    rule_score = min(100, rule_score)
    
    return {
        "channel": channel,
        "sender_info": sender_info,
        "detected_tactics": detected_tactics,
        "rule_score": rule_score,
        "factors": factors
    }
