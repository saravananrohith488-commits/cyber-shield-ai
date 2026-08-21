import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether, PageBreak
)
from reportlab.pdfgen import canvas

# Numbered Canvas for professional running header and footer with "Page X of Y"
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#64748B"))

        # Header (pages 2+)
        if self._pageNumber > 1:
            self.drawString(36, 762, "CyberShield AI — Technical Architecture & Implementation Manual")
            self.setStrokeColor(colors.HexColor("#E2E8F0"))
            self.setLineWidth(0.5)
            self.line(36, 754, 576, 754)

        # Footer (all pages)
        footer_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(576, 30, footer_text)
        self.drawString(36, 30, "CONFIDENTIAL — SME Cyber Defense Platform Documentation")
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.5)
        self.line(36, 42, 576, 42)
        
        self.restoreState()


def build_perfect_pdf(output_filename="CyberShield_AI_System_Documentation.pdf"):
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=letter,
        leftMargin=36,   # 0.5 inch
        rightMargin=36,  # 0.5 inch
        topMargin=54,    # 0.75 inch
        bottomMargin=54  # 0.75 inch
    )

    styles = getSampleStyleSheet()

    # Color Palette
    navy_dark = colors.HexColor("#0B0F19")
    blue_primary = colors.HexColor("#1E40AF")
    blue_accent = colors.HexColor("#2563EB")
    red_danger = colors.HexColor("#DC2626")
    emerald_success = colors.HexColor("#059669")
    amber_warning = colors.HexColor("#D97706")
    text_dark = colors.HexColor("#1E293B")
    bg_light = colors.HexColor("#F8FAFC")
    border_color = colors.HexColor("#CBD5E1")

    # Typography Styles
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=26,
        textColor=blue_primary,
        spaceAfter=3
    )

    subtitle_style = ParagraphStyle(
        "DocSubTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=red_danger,
        spaceAfter=10
    )

    h1_style = ParagraphStyle(
        "SectionH1",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=17,
        textColor=blue_primary,
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        "SectionH2",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=14,
        textColor=text_dark,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        "BodyTextCustom",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        textColor=text_dark,
        spaceAfter=5
    )

    bullet_style = ParagraphStyle(
        "BulletCustom",
        parent=body_style,
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=4
    )

    tbl_header_style = ParagraphStyle(
        "TblHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=11,
        textColor=colors.white,
        alignment=0
    )

    tbl_cell_style = ParagraphStyle(
        "TblCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        textColor=text_dark
    )

    tbl_cell_bold = ParagraphStyle(
        "TblCellBold",
        parent=tbl_cell_style,
        fontName="Helvetica-Bold"
    )

    tbl_cell_mono = ParagraphStyle(
        "TblCellMono",
        parent=tbl_cell_style,
        fontName="Courier",
        fontSize=7.5,
        leading=10
    )

    story = []

    # Banner Header
    story.append(Paragraph("CyberShield AI — Technical System Guide", title_style))
    story.append(Paragraph("Autonomous Phishing & Digital Fraud Defense Platform for SMEs", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=blue_accent, spaceBefore=0, spaceAfter=10))

    # Meta Table
    meta_table_data = [
        [
            Paragraph("<b>Project Name:</b> CyberShield AI", body_style),
            Paragraph("<b>Version:</b> 1.0.0 Production Prototype", body_style)
        ],
        [
            Paragraph("<b>Domain:</b> SME Cybersecurity / AI / Fraud Defense", body_style),
            Paragraph("<b>Project Path:</b> C:\\Users\\sarav\\Desktop\\hackthon", body_style)
        ],
        [
            Paragraph("<b>Role:</b> Senior Security Architect & Full-Stack AI Engineer", body_style),
            Paragraph("<b>Generated:</b> August 2026", body_style)
        ]
    ]
    t_meta = Table(meta_table_data, colWidths=[270, 270])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_light),
        ('BOX', (0,0), (-1,-1), 1, border_color),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 10))

    # Section 1: Executive Summary & Objective
    story.append(Paragraph("1. Executive Summary & Operational Objective", h1_style))
    story.append(Paragraph(
        "Small and Medium Enterprises (SMEs) account for over 43% of cyberattacks annually, yet rarely have the dedicated budget or Security Operations Center (SOC) personnel to manage complex threats. <b>CyberShield AI</b> is an end-to-end autonomous cybersecurity platform that ingests suspicious URLs, emails, messages, QR codes, and file attachments, computes multi-factor AI risk scores, generates structured explainability, and executes deterministic defense policies.",
        body_style
    ))

    wflow_p = Paragraph(
        "<b>Core Operational Pipeline:</b><br/>"
        "COLLECT &nbsp;→&nbsp; NORMALIZE &nbsp;→&nbsp; EXTRACT FEATURES &nbsp;→&nbsp; DETECT &nbsp;→&nbsp; CORRELATE &nbsp;→&nbsp; RISK SCORE &nbsp;→&nbsp; EXPLAIN &nbsp;→&nbsp; RESPOND &nbsp;→&nbsp; RECORD &nbsp;→&nbsp; LEARN",
        ParagraphStyle("WFlowBox", parent=body_style, fontName="Helvetica-Bold", fontSize=8.5, textColor=colors.HexColor("#1E3A8A"), backColor=colors.HexColor("#EFF6FF"), borderWidth=1, borderColor=colors.HexColor("#BFDBFE"), borderPadding=6, spaceAfter=8)
    )
    story.append(wflow_p)

    # Section 2: Technology Stack & Roles
    story.append(Paragraph("2. Full Technology Stack & User Roles", h1_style))

    stack_rows = [
        [Paragraph("System Layer", tbl_header_style), Paragraph("Technologies Implemented", tbl_header_style), Paragraph("Key Functional Capability", tbl_header_style)],
        [Paragraph("Frontend UI", tbl_cell_bold), Paragraph("React 18, TypeScript, Vite, Tailwind CSS, Recharts, Lucide Icons", tbl_cell_style), Paragraph("SOC Security Console, 18 UI routes, 1-Click Hackathon Demo Bar", tbl_cell_style)],
        [Paragraph("Backend REST API", tbl_cell_bold), Paragraph("Python 3.11/3.13, FastAPI, Pydantic v2, PyJWT, bcrypt", tbl_cell_style), Paragraph("Async API router, JWT authentication, RBAC middleware, CORS", tbl_cell_style)],
        [Paragraph("Database Layer", tbl_cell_bold), Paragraph("SQLAlchemy ORM (SQLite / PostgreSQL ready)", tbl_cell_style), Paragraph("Multi-tenant tenant isolation, incidents, policies, threat feeds", tbl_cell_style)],
        [Paragraph("AI / ML Pipeline", tbl_cell_bold), Paragraph("Scikit-Learn (RandomForest), NumPy, Pandas, Joblib", tbl_cell_style), Paragraph("Threat classification model (96.4% Accuracy, 0.964 F1-Score)", tbl_cell_style)],
        [Paragraph("Autonomous Engine", tbl_cell_bold), Paragraph("Deterministic Policy Engine", tbl_cell_style), Paragraph("Automated simulated sandbox quarantine, block flags & audit logs", tbl_cell_style)]
    ]
    t_stack = Table(stack_rows, colWidths=[100, 210, 230])
    t_stack.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), blue_primary),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_stack)
    story.append(Spacer(1, 8))

    roles_text = "<b>Role-Based Access Control (RBAC):</b><br/>" \
                 "• <b>ADMIN:</b> Full organization control, policy management, analytics, threat feeds, and report exporting.<br/>" \
                 "• <b>SECURITY_ANALYST:</b> Incident triage, false-positive feedback recording, and threat investigation.<br/>" \
                 "• <b>EMPLOYEE:</b> Threat reporting (URLs, emails, files), personal security rating, and awareness quizzes.<br/>" \
                 "• <b>SUPER_ADMIN:</b> Development, multi-tenant organization administration, and system settings."
    story.append(Paragraph(roles_text, body_style))
    story.append(Spacer(1, 10))

    # Section 3: Detection Engines
    story.append(Paragraph("3. Deep-Dive: Threat Detection Engines", h1_style))
    
    story.append(Paragraph("<b>1. Static Lexical URL Analyzer (url_engine.py):</b>", h2_style))
    story.append(Paragraph("Calculates Shannon entropy (>4.0 indicates DGA), inspects raw IP hostnames, checks high-abuse TLDs (.xyz, .top, .work), counts subdomains, and evaluates brand typosquatting via Levenshtein distance token matching (e.g. <i>micr0soft</i> vs <i>microsoft</i>).", bullet_style))

    story.append(Paragraph("<b>2. Phishing & BEC Email Analyzer (email_engine.py):</b>", h2_style))
    story.append(Paragraph("Detects display name vs domain mismatches (e.g. display name claims <i>CEO Johnathan Smith</i> but domain is <i>evil-scam.org</i>), parses SPF/DKIM/DMARC authentication headers, and performs NLP wire transfer lure scoring.", bullet_style))

    story.append(Paragraph("<b>3. Digital Fraud Analyzer (fraud_engine.py):</b>", h2_style))
    story.append(Paragraph("Scans for financial payment diversion, CEO wire transfer lures, direct deposit payroll updates, shortened link obfuscation (bit.ly), and OTP harvesting requests.", bullet_style))

    story.append(Paragraph("<b>4. QR Code (Quishing) Scanner (qr_engine.py):</b>", h2_style))
    story.append(Paragraph("Safely decodes raw QR payloads without opening destinations, routing embedded links directly into the URL analysis pipeline.", bullet_style))

    story.append(Paragraph("<b>5. File Attachment Security Inspector (file_engine.py):</b>", h2_style))
    story.append(Paragraph("Analyzes static metadata for double masquerading extensions (<i>Quarterly_Invoice.pdf.exe</i>), PE executable binary <i>MZ</i> magic headers, and macro-enabled containers (.docm, .xlsm).", bullet_style))

    story.append(Spacer(1, 10))

    # Section 4: Risk Scoring Formula & Thresholds
    story.append(Paragraph("4. AI Unified Risk Engine & Scoring Formula", h1_style))
    story.append(Paragraph("CyberShield AI uses a documented, weighted hybrid risk formula to eliminate non-deterministic LLM hallucinations:", body_style))

    formula_p = Paragraph(
        "<b>Unified Risk Score</b> = (0.35 × Rule Score) + (0.35 × ML Model Score) + (0.20 × Threat Intel Match) + (0.10 × Heuristics)",
        ParagraphStyle("FormulaBox", parent=body_style, fontName="Helvetica-Bold", fontSize=8.5, textColor=colors.HexColor("#065F46"), backColor=colors.HexColor("#ECFDF5"), borderWidth=1, borderColor=colors.HexColor("#A7F3D0"), borderPadding=6, spaceAfter=8)
    )
    story.append(formula_p)

    risk_rows = [
        [Paragraph("Score Range", tbl_header_style), Paragraph("Severity", tbl_header_style), Paragraph("Classification", tbl_header_style), Paragraph("Automated Defensive Response", tbl_header_style)],
        [Paragraph("90 – 100", tbl_cell_mono), Paragraph("CRITICAL", ParagraphStyle("C", parent=tbl_cell_bold, textColor=red_danger)), Paragraph("MALICIOUS / PHISHING", tbl_cell_style), Paragraph("Simulate immediate quarantine, isolate endpoint, create critical incident, alert SOC Admin", tbl_cell_style)],
        [Paragraph("70 – 89", tbl_cell_mono), Paragraph("HIGH", ParagraphStyle("H", parent=tbl_cell_bold, textColor=amber_warning)), Paragraph("PHISHING / FRAUD", tbl_cell_style), Paragraph("Simulate sandbox quarantine, block domain indicators, alert security analyst", tbl_cell_style)],
        [Paragraph("50 – 69", tbl_cell_mono), Paragraph("MEDIUM", ParagraphStyle("M", parent=tbl_cell_bold, textColor=colors.HexColor("#B45309"))), Paragraph("SUSPICIOUS", tbl_cell_style), Paragraph("Flag with prominent warning header, hold for analyst review", tbl_cell_style)],
        [Paragraph("30 – 49", tbl_cell_mono), Paragraph("LOW", ParagraphStyle("L", parent=tbl_cell_bold, textColor=emerald_success)), Paragraph("SUSPICIOUS", tbl_cell_style), Paragraph("Deliver with informational safety advisory banner", tbl_cell_style)],
        [Paragraph("0 – 29", tbl_cell_mono), Paragraph("INFO", ParagraphStyle("I", parent=tbl_cell_bold, textColor=blue_accent)), Paragraph("SAFE", tbl_cell_style), Paragraph("Normal delivery allowed. No automated defense action required", tbl_cell_style)]
    ]
    t_risk = Table(risk_rows, colWidths=[70, 75, 135, 260])
    t_risk.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0F172A")),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_risk)
    story.append(Spacer(1, 10))

    # Section 5: Autonomous Policy Engine
    story.append(Paragraph("5. Autonomous Policy Engine & Security Controls", h1_style))
    story.append(Paragraph(
        "The Policy Engine checks detected threat risk scores against active SME response policies. When triggered, it automatically generates an incident record (`INC-YYYYMMDD-XXXX`), extracts security indicators into the threat feed, populates the event timeline, and executes safe simulated response actions (quarantine, firewall block flag, admin notification) without human delay.",
        body_style
    ))
    story.append(Paragraph(
        "<b>Safe Simulation Guarantee:</b> CyberShield AI operates strictly in defensive mode. Automated block and quarantine actions operate only on application demo infrastructure and internal database states.",
        ParagraphStyle("SafeNote", parent=body_style, fontName="Helvetica-Bold", textColor=red_danger)
    ))
    story.append(Spacer(1, 10))

    # Section 6: College Hackathon Demo Guide
    story.append(Paragraph("6. 5-10 Minute College Project Demonstration Guide", h1_style))

    demo_rows = [
        [Paragraph("Demo Scenario", tbl_header_style), Paragraph("Input / Target Payload", tbl_header_style), Paragraph("AI Detection & Autonomous Result", tbl_header_style)],
        [
            Paragraph("1. MS365 Phishing", tbl_cell_bold),
            Paragraph("http://micr0soft-login-portal.security-update.xyz/login.php", tbl_cell_mono),
            Paragraph("<b>Score: 94/100 (CRITICAL)</b>. Flags typosquatting (<i>micr0soft</i>), DGA entropy & .xyz TLD. Auto-Quarantined.", tbl_cell_style)
        ],
        [
            Paragraph("2. CEO Wire Fraud", tbl_cell_bold),
            Paragraph("Email from CEO Johnathan Smith requesting urgent $45,000 wire", tbl_cell_style),
            Paragraph("<b>Score: 88/100 (HIGH)</b>. Flags display name mismatch, wire transfer urgency & SPF/DKIM auth fail.", tbl_cell_style)
        ],
        [
            Paragraph("3. Double Ext File", tbl_cell_bold),
            Paragraph("Attachment: 'Quarterly_Invoice.pdf.exe'", tbl_cell_mono),
            Paragraph("<b>Score: 96/100 (CRITICAL)</b>. Flags masquerading double extension & PE binary header. Sandbox Isolated.", tbl_cell_style)
        ],
        [
            Paragraph("4. QR Quishing", tbl_cell_bold),
            Paragraph("Decoded QR payload: http://pay-city-parking.online/checkout", tbl_cell_mono),
            Paragraph("<b>Score: 65/100 (MEDIUM)</b>. Identifies quishing link & unverified payment domain.", tbl_cell_style)
        ],
        [
            Paragraph("5. SMS Fraud", tbl_cell_bold),
            Paragraph("SMS: 'ALERT: Chase account suspended. Click bit.ly/chase-verify'", tbl_cell_mono),
            Paragraph("<b>Score: 82/100 (HIGH)</b>. Flags bank suspension lure & shortened URL obfuscation.", tbl_cell_style)
        ],
        [
            Paragraph("6. Benign Email", tbl_cell_bold),
            Paragraph("Internal HR email: Team Building Survey at apexcyber.com", tbl_cell_style),
            Paragraph("<b>Score: 12/100 (SAFE)</b>. Verified domain, passing SPF/DKIM. Delivered normally.", tbl_cell_style)
        ]
    ]
    t_demo = Table(demo_rows, colWidths=[100, 200, 240])
    t_demo.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), blue_primary),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_demo)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Perfect PDF generated successfully at: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "CyberShield_AI_System_Documentation.pdf")
    build_perfect_pdf(out)
