# CyberShield AI — 5-10 Minute College Hackathon Demo Flow

## Recommended Demonstration Script

### Step 1: Login & SOC Overview (1 min)
1. Open `http://localhost:5173`.
2. Click **"SOC Admin"** quick login button.
3. Show the **SOC Dashboard**: Point out the 6 key metrics cards (Total Threats, Critical Threats, Blocked/Contained, Open Incidents, Avg Risk Score, Protected Users).
4. Highlight the **Threat Trend Area Chart** and **Severity Distribution Pie Chart**.

### Step 2: 1-Click Demo Scenario 1 — Microsoft Phishing URL (1.5 mins)
1. Click **"1. MS365 Phishing URL"** on the top Demo Scenario Bar.
2. Click **"Scan URL"**.
3. Point out:
   - **Risk Gauge**: Score **94/100 (CRITICAL THREAT)**
   - **Detected Factors**: Brand Impersonation (`micr0soft`), High Entropy, Suspicious TLD (`.xyz`)
   - **Autonomous Policy Response**: Incident created (`INC-20260820-...`), Domain added to blocklist, Simulated Sandbox Quarantine triggered.

### Step 3: Incident Details & Timeline (1.5 mins)
1. Click **"Inspect"** on the created incident.
2. Show the **Autonomous Event Timeline**:
   - `21:01:00` — Submitted
   - `21:01:02` — AI Risk Engine Computed Score 94/100
   - `21:01:05` — Autonomous Policy Agent Quarantined Payload
3. Show **SOC Analyst Triage**: Click **"Confirm True Positive & Resolve"** or **"Mark False Positive"** to show AI feedback loop.

### Step 4: Demo Scenario 2 — CEO Payment Fraud Email (1.5 mins)
1. Click **"2. CEO Payment Fraud"** on the top Demo Scenario Bar.
2. Click **"Run CyberShield Email Security Analysis"**.
3. Point out:
   - Display name vs domain mismatch (`CEO Johnathan Smith` vs `evil-scam-mail.org`)
   - Urgency & Wire Transfer NLP flags
   - SPF/DKIM/DMARC header authentication failure.

### Step 5: Threat Intelligence & Reports (1 min)
1. Navigate to **Threat Intelligence**: Show live malicious domain database.
2. Navigate to **Executive Reports**: Show downloadable PDF/Print report for SME executives.
