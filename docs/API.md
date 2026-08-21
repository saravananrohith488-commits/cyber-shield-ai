# CyberShield AI — API Documentation

Interactive OpenAPI documentation is available live at `http://localhost:8000/docs`.

## Key Endpoints

### Authentication
- `POST /api/v1/auth/login` - Authenticate user & get JWT token
- `POST /api/v1/auth/demo-login/{role}` - Quick hackathon role switcher (`admin`, `analyst`, `employee`)
- `GET /api/v1/auth/me` - Get current authenticated user details

### Threat Analyzers
- `POST /api/v1/analyze/url` - Scan URL for phishing, brand impersonation & DGA entropy
- `POST /api/v1/analyze/email` - Analyze email headers, body text, urgency & links
- `POST /api/v1/analyze/message` - Detect SMS/Chat digital fraud & smishing
- `POST /api/v1/analyze/qr` - Decode & analyze QR code web destinations
- `POST /api/v1/analyze/file` - Safe static file attachment & double-extension analysis

### Incident Management
- `GET /api/v1/incidents` - List filterable incidents
- `GET /api/v1/incidents/{id}` - Detailed incident view with timeline & indicators
- `PATCH /api/v1/incidents/{id}` - Update incident status, triage feedback (True/False Positive)

### Dashboard & Intelligence
- `GET /api/v1/dashboard/summary` - SOC dashboard metrics, severity pie & trend charts
- `GET /api/v1/threat-intelligence` - Search threat indicators feed
- `POST /api/v1/threat-intelligence` - Add new malicious domain/IP/hash indicator
- `GET /api/v1/policies` - List active autonomous response policies
- `GET /api/v1/reports/summary` - Generate executive summary report
- `GET /api/v1/audit-logs` - Query immutable security audit trail
