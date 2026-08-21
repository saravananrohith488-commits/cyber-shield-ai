from app.engines.url_engine import analyze_url_static

def analyze_qr_payload(payload_text: str) -> dict:
    factors = []
    rule_score = 0
    payload_clean = payload_text.strip()
    
    is_url = payload_clean.startswith(("http://", "https://", "www."))
    url_analysis = None
    
    if is_url:
        url_analysis = analyze_url_static(payload_clean)
        rule_score = url_analysis["rule_score"]
        factors = url_analysis["factors"]
        factors.insert(0, {
            "name": "QR Code Contains Embedded URL (Quishing)",
            "category": "QR_SCAM",
            "weight": 10,
            "evidence": f"Decoded QR payload directs to web destination: '{payload_clean}'",
            "severity": "MEDIUM"
        })
    else:
        # Text/Contact/Wifi payload
        if "WIFI:" in payload_clean:
            rule_score = 30
            factors.append({
                "name": "QR Code Auto-Connect WiFi Payload",
                "category": "NETWORK_PAYLOAD",
                "weight": 30,
                "evidence": "QR payload configures unverified wireless network connection",
                "severity": "MEDIUM"
            })
        else:
            rule_score = 10
            factors.append({
                "name": "Plain Text QR Payload",
                "category": "TEXT_PAYLOAD",
                "weight": 10,
                "evidence": f"QR code contains static text payload ({len(payload_clean)} characters)",
                "severity": "LOW"
            })
            
    return {
        "decoded_payload": payload_clean,
        "is_url": "YES" if is_url else "NO",
        "url_analysis": url_analysis,
        "rule_score": rule_score,
        "factors": factors
    }
