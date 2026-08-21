# CyberShield AI — Database Documentation

CyberShield AI uses SQLAlchemy ORM supporting SQLite (for instant local zero-config demonstration) and PostgreSQL.

## Entity Relationship Summary
- **Organization**: Scope root for multi-tenant isolation.
- **User**: System users with RBAC roles (`SUPER_ADMIN`, `ADMIN`, `SECURITY_ANALYST`, `EMPLOYEE`).
- **Incident**: Incident master record (`incident_number`, `source_type`, `risk_score`, `severity`, `status`, `classification`).
- **IncidentEvent**: Event timeline for incidents (`SUBMITTED`, `RISK_SCORED`, `ACTION_EXECUTED`, `STATUS_CHANGED`).
- **IncidentIndicator**: Extracted security indicators per incident (Domains, IPs, Keywords, Hashes).
- **ThreatIndicator**: Global/Org threat intelligence feed entries.
- **ResponsePolicy**: Deterministic autonomous response rules (`min_risk_score`, `actions`).
- **ResponseAction**: Execution log for automated policy responses.
- **AuditLog**: Security audit logging with timestamp, user role, resource, and IP address.
