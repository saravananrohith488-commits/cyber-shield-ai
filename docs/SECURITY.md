# CyberShield AI — Security Controls & Safe Simulation

## Defensive Security Design
1. **Zero External Attacks**: CyberShield AI operates purely as a defensive security system. It does not perform offensive scanning, active vulnerability exploits, C2 communication, or credential harvesting.
2. **Safe Simulation**: All autonomous response actions (`SIMULATE_QUARANTINE`, `SIMULATE_BLOCK`) operate strictly on internal application data and demo sandbox states.
3. **Password Security**: Passwords are hashed using direct `bcrypt` salt hashing. Plaintext passwords are never logged or stored.
4. **JWT Authentication & RBAC**: Access tokens are signed using `HS256` with strict role-based access checks (`ADMIN`, `SECURITY_ANALYST`, `EMPLOYEE`).
5. **Multi-Tenant Isolation**: All database queries are filtered by `organization_id`.
6. **File Attachment Safety**: Uploaded attachments undergo static metadata analysis only. Unknown binary files are never executed.
