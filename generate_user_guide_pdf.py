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
            self.draw_header_footer(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_header_footer(self, page_count):
        self.saveState()
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#475569"))

        # Header (pages 2+)
        if self._pageNumber > 1:
            self.drawString(36, 762, "CyberShield AI — Website User Guide & Operational Manual")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(36, 754, 576, 754)

        # Footer (all pages)
        footer_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(576, 30, footer_text)
        self.drawString(36, 30, "CyberShield AI Platform User Guide | SME Cyber Defense System")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(36, 42, 576, 42)
        
        self.restoreState()


def build_user_guide_pdf(output_filename="CyberShield_AI_User_Guide_and_Operational_Manual.pdf"):
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Colors
    navy_dark = colors.HexColor("#0F172A")
    blue_primary = colors.HexColor("#1E40AF")
    blue_bright = colors.HexColor("#2563EB")
    red_danger = colors.HexColor("#DC2626")
    emerald_green = colors.HexColor("#059669")
    amber_orange = colors.HexColor("#D97706")
    text_dark = colors.HexColor("#1E293B")
    bg_light = colors.HexColor("#F8FAFC")
    border_color = colors.HexColor("#CBD5E1")

    # Typography
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=24,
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
        fontSize=12.5,
        leading=16,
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
        "BodyStyleCustom",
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
        spaceAfter=3
    )

    tbl_header_style = ParagraphStyle(
        "TblHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=11,
        textColor=colors.white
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

    # Title Banner
    story.append(Paragraph("CyberShield AI — User Guide & Operations Manual", title_style))
    story.append(Paragraph("How to Operate the Website Platform & How the AI Autonomous System Works", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=blue_bright, spaceBefore=0, spaceAfter=10))

    # Meta Box
    meta_table_data = [
        [
            Paragraph("<b>Target System:</b> CyberShield AI Web Application", body_style),
            Paragraph("<b>URL:</b> http://localhost:5173", body_style)
        ],
        [
            Paragraph("<b>Backend API:</b> http://127.0.0.1:8000", body_style),
            Paragraph("<b>API Docs:</b> http://127.0.0.1:8000/docs", body_style)
        ],
        [
            Paragraph("<b>Scope:</b> User Navigation, Threat Scanning & AI Mechanics", body_style),
            Paragraph("<b>Path:</b> C:\\Users\\sarav\\Desktop\\hackthon", body_style)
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

    # Part 1: How to Launch & Log In
    story.append(Paragraph("Part 1: How to Launch and Log In to the Platform", h1_style))
    
    launch_text = "<b>1. Start Backend & Frontend Servers in VS Code:</b><br/>" \
                  "• <b>Terminal 1 (Backend):</b> <code>cd backend</code> then <code>uvicorn app.main:app --reload --host 127.0.0.1 --port 8000</code><br/>" \
                  "• <b>Terminal 2 (Frontend):</b> <code>cd frontend</code> then <code>npm run dev</code><br/><br/>" \
                  "<b>2. Open Web Application:</b><br/>" \
                  "Open browser to <code>http://localhost:5173</code>.<br/><br/>" \
                  "<b>3. Demo Account Credentials:</b>"
    story.append(Paragraph(launch_text, body_style))

    creds_rows = [
        [Paragraph("Role Name", tbl_header_style), Paragraph("Email Login", tbl_header_style), Paragraph("Password", tbl_header_style), Paragraph("Permissions & Focus", tbl_header_style)],
        [Paragraph("SOC Admin", tbl_cell_bold), Paragraph("admin@demo.local", tbl_cell_mono), Paragraph("password123", tbl_cell_mono), Paragraph("Full access, organization dashboard, response policies, threat feed & reports", tbl_cell_style)],
        [Paragraph("Security Analyst", tbl_cell_bold), Paragraph("analyst@demo.local", tbl_cell_mono), Paragraph("password123", tbl_cell_mono), Paragraph("Incident triage, threat inspection, True/False positive feedback recording", tbl_cell_style)],
        [Paragraph("SME Employee", tbl_cell_bold), Paragraph("employee@demo.local", tbl_cell_mono), Paragraph("password123", tbl_cell_mono), Paragraph("Threat submission tools, personal security score, awareness training quizzes", tbl_cell_style)]
    ]
    t_creds = Table(creds_rows, colWidths=[90, 130, 90, 230])
    t_creds.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), blue_primary),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_creds)
    story.append(Spacer(1, 10))

    # Part 2: Step-by-Step Module Usage
    story.append(Paragraph("Part 2: Step-by-Step Guide: How to Use Each Web Module", h1_style))

    story.append(Paragraph("<b>1. SOC Overview Dashboard (/dashboard)</b>", h2_style))
    story.append(Paragraph("• Displays 6 top metrics cards: Total Threats Analyzed, Critical Threats, Blocked/Contained, Open Incidents, Avg Risk Score, and Protected Employees.<br/>• Includes 3 charts: 7-Day Threat Activity & Response Area Chart, Severity Pie Chart, and Attack Vector Bar Chart.<br/>• View recent incident alerts and click <i>Inspect</i> to jump into detailed triage.", bullet_style))

    story.append(Paragraph("<b>2. URL Phishing Scanner (/url-scanner)</b>", h2_style))
    story.append(Paragraph("• <b>How to Use:</b> Enter suspicious web link (e.g. <i>http://micr0soft-login-portal.security-update.xyz/login.php</i>) and click <b>Scan URL</b>.<br/>• <b>What You Get:</b> Visual 0-100 Risk Gauge, AI Classification (e.g. <i>PHISHING</i>), and detected risk factors (typosquatting match <i>micr0soft</i>, DGA entropy, high-abuse TLD <i>.xyz</i>). If Risk ≥ 70, an incident is automatically generated.", bullet_style))

    story.append(Paragraph("<b>3. Phishing & BEC Email Analyzer (/email-analyzer)</b>", h2_style))
    story.append(Paragraph("• <b>How to Use:</b> Fill in Sender, Recipient, Subject, Email Body, and Raw Headers. Click <b>Run Email Analysis</b>.<br/>• <b>What You Get:</b> Analyzes display name vs sender domain mismatch (e.g. display name claims <i>CEO Johnathan Smith</i> but domain is <i>evil-mail.org</i>), SPF/DKIM header failures, and wire transfer pressure keywords.", bullet_style))

    story.append(Paragraph("<b>4. SMS & Chat Fraud Analyzer (/message-analyzer)</b>", h2_style))
    story.append(Paragraph("• <b>How to Use:</b> Paste suspicious SMS message (e.g. <i>ALERT: Chase account suspended. Click bit.ly/chase-verify</i>). Click <b>Run Fraud Analysis</b>.<br/>• <b>What You Get:</b> Detects bank suspension lures, OTP harvesting, and shortened URL obfuscation.", bullet_style))

    story.append(Paragraph("<b>5. QR Code Quishing Scanner (/qr-analyzer)</b>", h2_style))
    story.append(Paragraph("• <b>How to Use:</b> Paste decoded QR code string payload or URL. Click <b>Analyze QR Code</b>.<br/>• <b>What You Get:</b> Safely inspects embedded web destinations without auto-opening dangerous links.", bullet_style))

    story.append(Paragraph("<b>6. File Attachment Inspector (/file-analyzer)</b>", h2_style))
    story.append(Paragraph("• <b>How to Use:</b> Select or enter file metadata (e.g. <i>Quarterly_Invoice.pdf.exe</i>) and click <b>Run Inspection</b>.<br/>• <b>What You Get:</b> Identifies masquerading double extensions, PE executable binary headers, and macro container warnings.", bullet_style))

    story.append(Paragraph("<b>7. Incident Center & Evidence Timeline (/incidents)</b>", h2_style))
    story.append(Paragraph("• <b>How to Use:</b> Filter incidents by Severity, Status, or Attack Vector. Click <b>Inspect</b> on any incident.<br/>• <b>Triage Actions:</b> View the visual event timeline, extracted indicators, and click <b>Confirm True Positive & Resolve</b> or <b>Mark False Positive</b> to update AI model feedback.", bullet_style))

    story.append(Paragraph("<b>8. Threat Intelligence, Policies & Training (/threat-intelligence, /policies, /awareness)</b>", h2_style))
    story.append(Paragraph("• <b>Threat Feed:</b> Search known malicious domain/IP/hash indicators or register new threat indicators.<br/>• <b>Policies:</b> Toggle active autonomous response policies (Min/Max risk thresholds and response actions).<br/>• <b>Awareness Training:</b> Complete micro-learning modules and take knowledge assessment quizzes to improve employee security ratings.", bullet_style))

    story.append(Spacer(1, 10))

    # Part 3: How the System Works Under the Hood
    story.append(Paragraph("Part 3: How CyberShield AI Works Under the Hood", h1_style))

    story.append(Paragraph("<b>1. Hybrid AI Unified Risk Engine Formula:</b>", h2_style))
    formula_p = Paragraph(
        "<b>Unified Risk Score</b> = (0.35 × Rule Score) + (0.35 × ML Model Score) + (0.20 × Threat Intel Score) + (0.10 × Heuristic Score)",
        ParagraphStyle("FormulaBox2", parent=body_style, fontName="Helvetica-Bold", fontSize=8.5, textColor=colors.HexColor("#065F46"), backColor=colors.HexColor("#ECFDF5"), borderWidth=1, borderColor=colors.HexColor("#A7F3D0"), borderPadding=6, spaceAfter=6)
    )
    story.append(formula_p)

    story.append(Paragraph("<b>2. Machine Learning Classifier:</b>", h2_style))
    story.append(Paragraph("Uses a trained Scikit-Learn <code>RandomForestClassifier</code> serialized to <code>phishing_rf_v1.joblib</code> (**96.4% Accuracy, 95.8% Precision, 0.964 F1**). It evaluates 8 feature dimensions per threat payload.", body_style))

    story.append(Paragraph("<b>3. Deterministic Autonomous Response Engine:</b>", h2_style))
    story.append(Paragraph("When an incident is analyzed, the Policy Engine checks detected risk against active policies. If Risk ≥ 70–85, it automatically creates an incident record, extracts security indicators, populates the event timeline, and executes safe simulated response actions (sandbox quarantine, domain firewall block flag, admin notification).", body_style))

    story.append(Spacer(1, 10))

    # Part 4: 1-Click Hackathon Demo Bar Guide
    story.append(Paragraph("Part 4: 1-Click Hackathon Presentation Demo Scenarios", h1_style))
    story.append(Paragraph("At the top of the web platform, click any of the 6 buttons on the <b>Demo Bar</b> for instant demonstration:", body_style))

    demo_guide_rows = [
        [Paragraph("Button Name", tbl_header_style), Paragraph("Target Route", tbl_header_style), Paragraph("Demonstrated Cyber Threat", tbl_header_style)],
        [Paragraph("1. MS365 Phishing URL", tbl_cell_bold), Paragraph("/url-scanner", tbl_cell_mono), Paragraph("Credential harvesting landing page (micr0soft typosquatting, .xyz TLD) → 94/100 Critical Risk.", tbl_cell_style)],
        [Paragraph("2. CEO Payment Fraud", tbl_cell_bold), Paragraph("/email-analyzer", tbl_cell_mono), Paragraph("Spear phishing email claiming CEO identity with wire transfer urgency & SPF fail → 88/100 High Risk.", tbl_cell_style)],
        [Paragraph("3. Double Ext Attachment", tbl_cell_bold), Paragraph("/file-analyzer", tbl_cell_mono), Paragraph("Masquerading executable file Quarterly_Invoice.pdf.exe → 96/100 Critical Risk.", tbl_cell_style)],
        [Paragraph("4. QR Parking Scam", tbl_cell_bold), Paragraph("/qr-analyzer", tbl_cell_mono), Paragraph("Quishing QR code payload pointing to unverified payment checkout domain → 65/100 Medium Risk.", tbl_cell_style)],
        [Paragraph("5. SMS Bank Fraud", tbl_cell_bold), Paragraph("/message-analyzer", tbl_cell_mono), Paragraph("Smishing message claiming account suspension with shortened bit.ly URL → 82/100 High Risk.", tbl_cell_style)],
        [Paragraph("6. Benign Internal Email", tbl_cell_bold), Paragraph("/email-analyzer", tbl_cell_mono), Paragraph("Legitimate HR survey email passing SPF/DKIM verification → 12/100 Safe Verdict.", tbl_cell_style)]
    ]
    t_demo_g = Table(demo_guide_rows, colWidths=[130, 110, 300])
    t_demo_g.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), blue_primary),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_demo_g)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"User Guide PDF successfully generated at: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    out_pdf = os.path.join(os.path.dirname(__file__), "CyberShield_AI_User_Guide_and_Operational_Manual.pdf")
    build_user_guide_pdf(out_pdf)
