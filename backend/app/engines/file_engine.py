import os
import hashlib

DANGEROUS_EXTENSIONS = [
    ".exe", ".scr", ".bat", ".cmd", ".vbs", ".js", ".ps1",
    ".jar", ".msi", ".hta", ".pif", ".cpl"
]

MACRO_EXTENSIONS = [
    ".docm", ".xlsm", ".pptm", ".dotm", ".xltm"
]

SUSPICIOUS_DOUBLE_EXTENSIONS = [
    ".pdf.exe", ".doc.exe", ".xlsx.exe", ".jpg.exe", ".pdf.scr", ".doc.vbs", ".zip.exe"
]

def analyze_file_metadata(filename: str, file_size_bytes: int, file_bytes: bytes = b"") -> dict:
    factors = []
    rule_score = 0
    filename_lower = filename.lower()
    
    # Calculate SHA256 hash from actual file bytes if provided
    if file_bytes:
        file_hash = hashlib.sha256(file_bytes).hexdigest()
    else:
        file_hash = hashlib.sha256(filename.encode()).hexdigest()
        
    # 1. Double extension check
    has_double_ext = any(filename_lower.endswith(ext) for ext in SUSPICIOUS_DOUBLE_EXTENSIONS) or (filename_lower.count('.') > 1 and any(filename_lower.endswith(de) for de in DANGEROUS_EXTENSIONS))
    if has_double_ext:
        rule_score += 50
        factors.append({
            "name": "Suspicious Double File Extension",
            "category": "MASQUERADING",
            "weight": 50,
            "evidence": f"Filename '{filename}' uses masquerading double extension to disguise an executable binary as a document",
            "severity": "CRITICAL"
        })
        
    # 2. Dangerous Executable Extension
    _, ext = os.path.splitext(filename_lower)
    if ext in DANGEROUS_EXTENSIONS:
        rule_score += 40
        factors.append({
            "name": "Executable Attachment File Format",
            "category": "EXECUTABLE_PAYLOAD",
            "weight": 40,
            "evidence": f"Attachment extension '{ext}' is an executable code container",
            "severity": "CRITICAL"
        })
        
    # 3. Macro-Enabled Document
    if ext in MACRO_EXTENSIONS:
        rule_score += 30
        factors.append({
            "name": "Macro-Enabled Office Document",
            "category": "MACRO_THREAT",
            "weight": 30,
            "evidence": f"File extension '{ext}' supports embedded VBA script execution",
            "severity": "HIGH"
        })
        
    # 4. Binary Magic Byte Signature Check (MZ header for PE Windows executables)
    if file_bytes and file_bytes.startswith(b"MZ"):
        weight = 45 if ext not in DANGEROUS_EXTENSIONS else 20
        rule_score += weight
        factors.append({
            "name": "Binary Magic Byte Signature (MZ Windows Executable)",
            "category": "OBFUSCATION",
            "weight": weight,
            "evidence": f"File binary magic header contains 'MZ' (Windows Portable Executable binary){' despite non-executable file extension' if ext not in DANGEROUS_EXTENSIONS else ''}",
            "severity": "CRITICAL"
        })
        
    rule_score = min(100, rule_score)
    
    return {
        "filename": filename,
        "extension": ext,
        "file_size_bytes": file_size_bytes,
        "file_hash": file_hash,
        "rule_score": rule_score,
        "factors": factors
    }
