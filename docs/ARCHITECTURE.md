# CyberShield AI — Architecture Documentation

## 1. System Overview
CyberShield AI is designed as a modular, high-throughput autonomous cybersecurity platform tailored for Small and Medium Enterprises (SMEs).

```
                    USERS (Admin / Analyst / Employee)
                                   |
                                   v
             React + TypeScript + Tailwind CSS Frontend
                                   |
                                   v
                 FastAPI Backend REST API (JWT & RBAC)
                                   |
       +---------------------------+---------------------------+
       |                           |                           |
       v                           v                           v
  Auth & Users               Detection Engines          Incident Management
(Admin/Analyst/Emp)       (URL, Email, Fraud, QR, File)        & Audit Logs
                                   |
                                   v
                           AI Hybrid Risk Engine
                     (Rules + ML Model + Threat Intel)
                                   |
                                   v
                       Structured Explainability
                                   |
                                   v
                    Deterministic Policy Engine
                (Quarantine, Block, Alert, Escalate)
                                   |
                                   v
                  SQLAlchemy Database (PostgreSQL/SQLite)
```

## 2. Core Detection Pipelines
- **Static Lexical URL Analyzer**: Calculates Shannon entropy, extracts subdomains, inspects IP hostnames, checks suspicious TLDs, and computes Levenshtein distance for brand impersonation.
- **Email Analyzer**: Evaluates display name vs sender domain mismatches, parses SPF/DKIM/DMARC headers, extracts embedded URLs, and performs urgency NLP.
- **Digital Fraud Engine**: Detects CEO wire transfer lures, payment diversion, bank detail alteration, and OTP harvesting.
- **File Metadata Analyzer**: Identifies double extensions (`invoice.pdf.exe`), PE `MZ` binary signatures, and macro containers.
- **Unified Risk Engine**: Combines Rule Score (35%), Scikit-Learn RandomForest Model Score (35%), Threat Intel Correlation (20%), and Heuristics (10%) into a 0–100 risk score with structured factors and confidence levels.
- **Deterministic Policy Engine**: Evaluates risk score against active SME response policies and executes simulated sandbox quarantine, domain block flags, and audit event logs.
