import uuid
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.security import get_password_hash
from app.engines.file_engine import analyze_file_metadata
from app.engines.url_engine import calculate_shannon_entropy, detect_brand_impersonation

client = TestClient(app)

def test_public_registration_forces_employee_role():
    unique_email = f"attacker_{uuid.uuid4().hex[:6]}@demo.local"
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": unique_email,
            "password": "password123",
            "full_name": "Test Reg User",
            "role": "ADMIN",  # Requesting Admin role
            "organization_name": "Apex Cyber SME Solutions"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["role"] == "EMPLOYEE"  # Must be forced to EMPLOYEE

def test_demo_logins_working():
    res_admin = client.post("/api/v1/auth/demo-login/nithin")
    assert res_admin.status_code == 200
    assert "access_token" in res_admin.json()
    assert res_admin.json()["user"]["email"] == "nithin@demo.local"

    res_analyst = client.post("/api/v1/auth/demo-login/dhakshatha")
    assert res_analyst.status_code == 200
    assert res_analyst.json()["user"]["email"] == "dhakshatha@demo.local"

    res_emp = client.post("/api/v1/auth/demo-login/beneta")
    assert res_emp.status_code == 200
    assert res_emp.json()["user"]["email"] == "beneta@demo.local"

def test_settings_threshold_validation():
    token = client.post("/api/v1/auth/demo-login/nithin").json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Invalid threshold: Critical <= High
    invalid_res = client.post(
        "/api/v1/settings",
        json={
            "critical_threshold": 60,
            "high_threshold": 70,
            "medium_threshold": 50,
            "autonomous_response_enabled": True
        },
        headers=headers
    )
    assert invalid_res.status_code == 400

    # Valid threshold
    valid_res = client.post(
        "/api/v1/settings",
        json={
            "critical_threshold": 92,
            "high_threshold": 75,
            "medium_threshold": 50,
            "autonomous_response_enabled": True
        },
        headers=headers
    )
    assert valid_res.status_code == 200
    assert valid_res.json()["settings"]["critical_threshold"] == "92"

def test_file_bytes_mz_header_detection():
    disguised_bytes = b"MZ\x90\x00\x03\x00\x00\x00"
    res = analyze_file_metadata("invoice.pdf", len(disguised_bytes), disguised_bytes)
    assert res["rule_score"] >= 45
    categories = [f["category"] for f in res["factors"]]
    assert "OBFUSCATION" in categories

def test_shannon_entropy_calculation():
    low_e = calculate_shannon_entropy("google")
    assert low_e < 3.0

    high_e = calculate_shannon_entropy("x8f2k9a1z4m7q3p9")
    assert high_e > 3.5

def test_employee_rbac_restrictions():
    token = client.post("/api/v1/auth/demo-login/beneta").json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    res_stg = client.get("/api/v1/settings", headers=headers)
    assert res_stg.status_code == 403

    res_threat = client.post(
        "/api/v1/threat-intelligence",
        json={"indicator_value": "bad-domain.com", "type": "DOMAIN"},
        headers=headers
    )
    assert res_threat.status_code == 403
