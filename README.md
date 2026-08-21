# CyberShield AI — Autonomous Phishing & Digital Fraud Defense for SMEs

> **Tagline:** "Autonomous Phishing & Digital Fraud Defense for SMEs"  
> **Academic Prototype & Production-Quality SOC Platform**

---

## 1. Executive Summary & Problem Statement

Small and Medium Enterprises (SMEs) are targeted in **over 43% of cyberattacks**, yet rarely possess dedicated Security Operations Center (SOC) teams or expensive enterprise SIEM licenses. Attackers exploit this gap using credential harvesting landing pages, spear phishing, CEO wire transfer fraud, QR code scams ("quishing"), and malicious double-extension attachments.

**CyberShield AI** bridges this gap by providing an automated, AI-driven defensive security platform designed for SMEs. It accepts suspicious URLs, emails, messages, QR codes, and attachments, extracts security indicators, computes a 0–100 unified risk score, provides structured explainability, and executes deterministic autonomous response policies (simulated sandbox quarantine, domain block flags, analyst triage alerts).

---

## 2. Core Features & Capabilities

- 🛡️ **Autonomous Policy Engine**: Deterministic rules that automatically trigger sandbox quarantine, block flags, and SOC alerts.
- 🌐 **Static & ML URL Scanner**: Shannon entropy, subdomains, IP hostnames, suspicious TLDs, and Levenshtein brand impersonation.
- 📧 **Phishing & BEC Email Analyzer**: Display name vs domain mismatch, SPF/DKIM/DMARC header verification, and urgency NLP.
- 💬 **SMS / Chat Fraud Analyzer**: Detects OTP harvesting, bank account suspension lures, and shortened link obfuscation.
- 📱 **QR Code (Quishing) Scanner**: Safely decodes QR payload and evaluates embedded web destinations using full ML pipeline.
- 📎 **File Attachment Scanner**: Base64 file reader with 5MB max size limit, SHA-256 hash calculation from file bytes, and binary `MZ` PE executable header inspection.
- 🧠 **Explainable AI Engine**: Combines Rule Engine (35%), Scikit-Learn RandomForest Model (35%), Threat Feed (20%), and Heuristics (10%) with 0–100 confidence scores.
- 📊 **SOC Security Dashboard**: Live database metrics, 7-day threat trend area chart, severity pie chart, attack vector distribution, and recent alert tables.
- 📜 **Audit Trail & Reports**: Full action logging and 1-click Executive Security Report generation.
- 🎯 **1-Click Hackathon Demo Bar**: 6 pre-built demo scenarios for instant, visually impressive college project demonstrations.

---

## 3. Technology Stack

- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS, Recharts, Lucide Icons, Axios, React Router.
- **Backend**: Python 3.11/3.13, FastAPI, Pydantic v2, SQLAlchemy ORM, PyJWT, bcrypt.
- **Database**: SQLite (zero-config local default) / PostgreSQL compatible.
- **Machine Learning**: Scikit-Learn (RandomForestClassifier trained on synthetic cybersecurity dataset), NumPy, Pandas, Joblib.
- **Containerization**: Docker, Docker Compose.
- **Testing**: pytest, FastAPI TestClient.

---

## 4. Quick Start & Local Run Instructions

### Step 1: Clone / Navigate to Directory
```bash
cd C:\Users\sarav\Desktop\hackthon
```

### Step 2: Backend Setup & Seed Database
```bash
cd backend
pip install -r requirements.txt
python seed_data.py
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
> API will run at `http://127.0.0.1:8000`.  
> OpenAPI Docs available at `http://127.0.0.1:8000/docs`.

### Step 3: Frontend Setup & Start Dev Server
```bash
cd ../frontend
npm install
npm run dev
```
> Frontend will run at `http://localhost:5173`.

---

## 5. Demo Accounts

| User Name | Role | Email | Password | Access Level |
| :--- | :--- | :--- | :--- | :--- |
| **Nithin** | **SOC Admin** | `nithin@demo.local` | `password123` | Full Organization, Policy & System Settings Access |
| **Dhakshatha** | **Security Analyst** | `dhakshatha@demo.local` | `password123` | Incident Triage, Policy Toggles & Threat Intelligence |
| **Beneta** | **SME Employee** | `beneta@demo.local` | `password123` | Threat Submission & Employee Security Hub |
| **System Admin** | **Super Admin** | `superadmin@demo.local` | `password123` | Multi-Tenant Administration |

*(Note: The login page includes 1-click quick login buttons for Nithin, Dhakshatha, and Beneta.)*

---

## 6. Running Tests

```bash
cd backend
pytest
```
All 12 unit, authorization, settings validation, Base64 file scanning, and API tests will execute.

---

## 7. License & Safety Statement

CyberShield AI is an academic cybersecurity prototype. All automated response actions operate in safe simulation mode on internal application data. It does not perform active external network attacks or exploit automation.
