import re
import math
from urllib.parse import urlparse

PROTECTED_BRANDS = [
    "microsoft", "office365", "outlook", "google", "gmail",
    "paypal", "apple", "amazon", "chase", "wellsfargo",
    "bankofamerica", "netflix", "meta", "facebook", "linkedin", "docusign"
]

SUSPICIOUS_TLDS = [
    ".xyz", ".top", ".work", ".click", ".gq", ".ml", ".cf", ".tk",
    ".icu", ".support", ".rest", ".racing", ".monster", ".security"
]

CREDENTIAL_KEYWORDS = [
    "login", "signin", "verify", "account", "update", "secure",
    "password", "auth", "credential", "wallet", "banking", "confirm"
]

def calculate_shannon_entropy(text: str) -> float:
    if not text:
        return 0.0
    prob = [float(text.count(c)) / len(text) for c in dict.fromkeys(list(text))]
    entropy = - sum([p * math.log(p) / math.log(2.0) for p in prob])
    return round(entropy, 3)

def levenshtein_distance(s1: str, s2: str) -> int:
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)
    
    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
        
    return previous_row[-1]

def detect_brand_impersonation(domain: str) -> dict:
    domain_clean = domain.lower()
    # Split domain into tokens by dot, hyphen, underscore
    tokens = re.split(r'[\.\-_]', domain_clean)
    
    highest_similarity = 0
    matched_brand = None
    
    for token in tokens:
        if not token or len(token) < 4:
            continue
            
        for brand in PROTECTED_BRANDS:
            if token == brand:
                continue
                
            # Check character substitutions (e.g. 0 for o, 1 for i, 3 for e)
            normalized_token = token.replace('0', 'o').replace('1', 'l').replace('3', 'e').replace('@', 'a')
            if normalized_token == brand or brand in normalized_token:
                highest_similarity = 95
                matched_brand = brand
                break
                
            dist = levenshtein_distance(token, brand)
            if dist <= 2 and len(brand) >= 5:
                similarity = round((1 - dist / max(len(token), len(brand))) * 100)
                if similarity > highest_similarity:
                    highest_similarity = similarity
                    matched_brand = brand
                    
        if highest_similarity >= 90:
            break
            
    return {
        "is_impersonation": highest_similarity >= 70,
        "matched_brand": matched_brand,
        "similarity_score": highest_similarity
    }

def analyze_url_static(url: str) -> dict:
    if not url.startswith(("http://", "https://")):
        url = "http://" + url
        
    parsed = urlparse(url)
    domain = parsed.netloc.split(':')[0]
    path = parsed.path
    
    factors = []
    rule_score = 0
    
    # 1. URL Length
    url_length = len(url)
    if url_length > 80:
        rule_score += 15
        factors.append({
            "name": "Excessive URL Length",
            "category": "URL_STRUCTURE",
            "weight": 15,
            "evidence": f"URL length is {url_length} characters (typical threshold <= 75)",
            "severity": "MEDIUM"
        })
        
    # 2. IP Address Hostname
    is_ip = bool(re.match(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$", domain))
    if is_ip:
        rule_score += 35
        factors.append({
            "name": "IP Address Hostname",
            "category": "NETWORK",
            "weight": 35,
            "evidence": f"URL uses raw IP address '{domain}' instead of a registered domain name",
            "severity": "HIGH"
        })
        
    # 3. Subdomains
    subdomains = domain.split('.')
    subdomain_count = max(0, len(subdomains) - 2)
    if subdomain_count >= 2:
        weight = 20 if subdomain_count >= 3 else 10
        rule_score += weight
        factors.append({
            "name": "Excessive Subdomains",
            "category": "DOMAIN_STRUCTURE",
            "weight": weight,
            "evidence": f"Detected {len(subdomains)} domain segments ({subdomain_count} subdomains)",
            "severity": "MEDIUM"
        })
        
    # 4. Domain Entropy
    entropy = calculate_shannon_entropy(domain)
    if entropy > 4.0:
        rule_score += 20
        factors.append({
            "name": "High Domain Entropy (Randomness)",
            "category": "OBFUSCATION",
            "weight": 20,
            "evidence": f"Domain Shannon entropy is {entropy:.2f} (indicates algorithmic domain generation / DGA)",
            "severity": "HIGH"
        })
        
    # 5. Suspicious TLD
    matched_tld = next((tld for tld in SUSPICIOUS_TLDS if domain.endswith(tld)), None)
    if matched_tld:
        rule_score += 25
        factors.append({
            "name": "High-Risk Top-Level Domain (TLD)",
            "category": "REPUTATION",
            "weight": 25,
            "evidence": f"Domain uses high-abuse TLD '{matched_tld}' commonly associated with phishing",
            "severity": "HIGH"
        })
        
    # 6. Brand Impersonation
    brand_res = detect_brand_impersonation(domain)
    if brand_res["is_impersonation"]:
        rule_score += 40
        factors.append({
            "name": "Brand Impersonation / Look-alike Domain",
            "category": "SOCIAL_ENGINEERING",
            "weight": 40,
            "evidence": f"Domain '{domain}' closely mimics legitimate brand '{brand_res['matched_brand'].capitalize()}' ({brand_res['similarity_score']}% similarity match)",
            "severity": "CRITICAL"
        })
        
    # 7. Credential Keywords
    found_keywords = [kw for kw in CREDENTIAL_KEYWORDS if kw in (domain + path).lower()]
    if found_keywords:
        rule_score += 20
        factors.append({
            "name": "Credential Harvesting Keywords",
            "category": "PHISHING_TACTIC",
            "weight": 20,
            "evidence": f"URL path/domain contains credential-related keywords: {', '.join(found_keywords)}",
            "severity": "HIGH"
        })
        
    # 8. HTTPS Check
    is_https = parsed.scheme == "https"
    if not is_https:
        rule_score += 10
        factors.append({
            "name": "Unencrypted HTTP Connection",
            "category": "TRANSPORT_SECURITY",
            "weight": 10,
            "evidence": "URL relies on unencrypted HTTP protocol",
            "severity": "LOW"
        })
        
    rule_score = min(100, rule_score)
    
    return {
        "url": url,
        "domain": domain,
        "subdomain_count": subdomain_count,
        "entropy": entropy,
        "is_https": is_https,
        "rule_score": rule_score,
        "brand_impersonation": brand_res,
        "factors": factors
    }
