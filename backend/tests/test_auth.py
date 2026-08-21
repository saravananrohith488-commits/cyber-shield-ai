from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"

def test_demo_login_admin():
    response = client.post("/api/v1/auth/demo-login/admin")
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["user"]["role"] in ["ADMIN", "SUPER_ADMIN"]

def test_invalid_login():
    response = client.post("/api/v1/auth/login", json={"email": "wrong@demo.local", "password": "badpassword"})
    assert response.status_code == 401
