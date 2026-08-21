import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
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
        self.setFillColor(colors.HexColor("#75675A"))

        # Header (pages 2+)
        if self._pageNumber > 1:
            self.drawString(36, 762, "CyberShield AI — Autonomous AI Platform Upgrade & Feature Guide")
            self.setStrokeColor(colors.HexColor("#DED3C5"))
            self.setLineWidth(0.5)
            self.line(36, 754, 576, 754)

        # Footer (all pages)
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#75675A"))
        self.drawString(36, 30, "CONFIDENTIAL — CYBERSHIELD AI SME AUTONOMOUS DEFENSE PLATFORM")
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(576, 30, page_str)
        self.setStrokeColor(colors.HexColor("#DED3C5"))
        self.setLineWidth(0.5)
        self.line(36, 42, 576, 42)
        self.restoreState()

def build_pdf():
    pdf_filename = r"C:\Users\sarav\Desktop\hackthon\CyberShield_AI_Autonomous_Platform_Upgrade_Guide.pdf"
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor("#332A24"),
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#A96542"),
        spaceAfter=15
    )

    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#332A24"),
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#332A24"),
        spaceAfter=6
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor("#332A24")
    )

    table_cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor("#332A24")
    )

    story = []

    # Title & Banner
    story.append(Paragraph("CyberShield AI — Platform Upgrade & Feature Manual", title_style))
    story.append(Paragraph("Autonomous AI Cybersecurity & Digital Fraud Defense Platform for SMEs", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#A96542"), spaceAfter=12))

    # Executive Overview
    story.append(Paragraph("1. Executive Overview & Platform Evolution", h1_style))
    overview_text = (
        "CyberShield AI has evolved from a collection of standalone security scanners into a unified "
        "<b>Autonomous AI Cybersecurity & Digital Fraud Defense Platform</b>. The platform protects SMEs against "
        "email phishing, Business Email Compromise (BEC) wire fraud, smishing SMS fraud, QR quishing, and malicious file attachments. "
        "It follows a complete security lifecycle: <b>DETECT &rarr; ANALYZE &rarr; CORRELATE &rarr; INVESTIGATE &rarr; RISK SCORE &rarr; RESPOND &rarr; LEARN &rarr; IMPROVE</b>."
    )
    story.append(Paragraph(overview_text, body_style))
    story.append(Spacer(1, 8))

    # Extended Information Architecture
    story.append(Paragraph("2. Upgraded Information Architecture & Navigational Structure", h1_style))
    story.append(Paragraph("The platform navigation is structured into 5 cohesive SOC operational categories:", body_style))

    ia_data = [
        [Paragraph("Category", table_header_style), Paragraph("Modules & Navigation Routes", table_header_style), Paragraph("Primary Operational Purpose", table_header_style)],
        [
            Paragraph("<b>SOC & CORE DETECTION</b>", table_cell_style),
            Paragraph("Dashboard, Incident Center, URL Scanner, Email Analyzer, SMS/Fraud Analyzer, QR Code Analyzer, Attachment Scanner, Domain Intelligence, IP Reputation, IOC Analyzer", table_cell_style),
            Paragraph("Core threat vector detection, multi-input scanning, and primary incident triage.", table_cell_style)
        ],
        [
            Paragraph("<b>AI & THREAT INTELLIGENCE</b>", table_cell_style),
            Paragraph("AI Security Copilot, Threat Intelligence, Attack Path Graph, Autonomous Response Policies", table_cell_style),
            Paragraph("Interactive AI reasoning, threat correlation, attack graph visualization, and policy toggles.", table_cell_style)
        ],
        [
            Paragraph("<b>INCIDENT RESPONSE</b>", table_cell_style),
            Paragraph("Evidence Vault, Automated Playbooks", table_cell_style),
            Paragraph("Cryptographically hashed evidence audit logs and automated response playbook execution.", table_cell_style)
        ],
        [
            Paragraph("<b>ORGANIZATION SECURITY</b>", table_cell_style),
            Paragraph("Security Posture Scorecard, Asset Inventory, Employee Self-Service Portal, Awareness Training & Quizzes", table_cell_style),
            Paragraph("SME posture health scoring, asset management, and employee cyber champion training.", table_cell_style)
        ],
        [
            Paragraph("<b>REPORTING & GOVERNANCE</b>", table_cell_style),
            Paragraph("AI Model Analytics, Executive Reports, Audit Logs, Risk Engine Settings", table_cell_style),
            Paragraph("Random Forest ML metric tracking, executive PDF reports, and system risk threshold management.", table_cell_style)
        ]
    ]

    ia_table = Table(ia_data, colWidths=[120, 260, 160])
    ia_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F1E9DC")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#DED3C5")),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(ia_table)
    story.append(Spacer(1, 12))

    # New Extended Platform Features
    story.append(Paragraph("3. Complete Summary of Upgraded Platform Features", h1_style))

    features_data = [
        [Paragraph("Upgraded Module", table_header_style), Paragraph("Route", table_header_style), Paragraph("Key Capabilities & Technical Novelty", table_header_style)],
        [
            Paragraph("<b>AI Security Copilot</b>", table_cell_style),
            Paragraph("/copilot", table_cell_style),
            Paragraph("Interactive AI assistant answering natural language questions. Provides Finding, Risk Rating, Evidence, Reasoning, Recommended Actions, and Related Threats.", table_cell_style)
        ],
        [
            Paragraph("<b>Domain Intelligence</b>", table_cell_style),
            Paragraph("/domain-intelligence", table_cell_style),
            Paragraph("WHOIS domain age, Shannon entropy calculation, DNS A/MX/NS records, SPF/DKIM/DMARC status, SSL validation, and typosquatting edit distance.", table_cell_style)
        ],
        [
            Paragraph("<b>IP Reputation Radar</b>", table_cell_style),
            Paragraph("/ip-reputation", table_cell_style),
            Paragraph("IP abuse score, ASN ownership, hosting provider, country geolocation, threat categories, associated domains, and historical incidents.", table_cell_style)
        ],
        [
            Paragraph("<b>Unified IOC Analyzer</b>", table_cell_style),
            Paragraph("/ioc-analyzer", table_cell_style),
            Paragraph("Auto-detects IOC type (IPv4, Domain, URL, Hash, Email) using regex pattern matching and performs appropriate threat analysis.", table_cell_style)
        ],
        [
            Paragraph("<b>Attack Path Graph</b>", table_cell_style),
            Paragraph("/attack-graph", table_cell_style),
            Paragraph("Interactive visual correlation graph connecting Phishing Email &rarr; Malicious URL &rarr; Credential Theft &rarr; Compromised Account.", table_cell_style)
        ],
        [
            Paragraph("<b>Asset Inventory</b>", table_cell_style),
            Paragraph("/assets", table_cell_style),
            Paragraph("Tracks primary domains, cloud instances, public IPs, and email gateways with risk ratings, owner teams, and last scan dates.", table_cell_style)
        ],
        [
            Paragraph("<b>Security Posture</b>", table_cell_style),
            Paragraph("/posture", table_cell_style),
            Paragraph("Multi-category organization health score (78/100) across Identity, Email, Network, Endpoints, and Applications.", table_cell_style)
        ],
        [
            Paragraph("<b>Evidence Vault</b>", table_cell_style),
            Paragraph("/evidence-vault", table_cell_style),
            Paragraph("Cryptographically hashed digital evidence vault displaying SHA256 integrity check status and incident source details.", table_cell_style)
        ],
        [
            Paragraph("<b>Automated Playbooks</b>", table_cell_style),
            Paragraph("/playbooks", table_cell_style),
            Paragraph("Configured response routines (Autonomous Phishing Containment, CEO BEC Isolation) with safe execution controls.", table_cell_style)
        ]
    ]

    feat_table = Table(features_data, colWidths=[110, 90, 340])
    feat_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F1E9DC")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#DED3C5")),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(feat_table)
    story.append(Spacer(1, 12))

    # Machine Learning Specifications
    story.append(Paragraph("4. Machine Learning Architecture & Feature Importance", h1_style))
    ml_text = (
        "CyberShield AI uses a <b>Scikit-Learn RandomForestClassifier</b> (100 Decision Trees, max depth 10) "
        "serialized as <code>phishing_rf_v1.joblib</code>. It evaluates an 8-dimensional feature vector in under <b>3 milliseconds</b>:<br/>"
        "1. <b>Brand Impersonation (28.5% Weight)</b>: Levenshtein distance against known enterprise brands.<br/>"
        "2. <b>Domain Shannon Entropy (22.0% Weight)</b>: Algorithmic randomness calculation.<br/>"
        "3. <b>Threat Intel Match (18.0% Weight)</b>: Cross-reference with global malicious feed.<br/>"
        "4. <b>Urgency & Wire NLP (14.5% Weight)</b>: Frequency count of high-pressure BEC phrases.<br/>"
        "5. <b>SPF/DKIM Header Failure (10.0% Weight)</b>: Email authentication failure flag.<br/>"
        "6. <b>Subdomain & URL Length (7.0% Weight)</b>: Character length and subdomain nesting depth."
    )
    story.append(Paragraph(ml_text, body_style))
    story.append(Spacer(1, 12))

    # Role Permissions Matrix
    story.append(Paragraph("5. 3-Role SME Governance Permissions Matrix", h1_style))
    rbac_data = [
        [Paragraph("Feature Area", table_header_style), Paragraph("Admin (Nithin)", table_header_style), Paragraph("Security Analyst (Dhakshatha)", table_header_style), Paragraph("Employee (Beneta)", table_header_style)],
        [Paragraph("Scanners (URL, Email, SMS, QR, File)", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Full Access", table_cell_style)],
        [Paragraph("Employee Hub & Quizzes", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Full Access", table_cell_style)],
        [Paragraph("AI Security Copilot", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Full Access", table_cell_style)],
        [Paragraph("Incident Center & Triage", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Restricted", table_cell_style)],
        [Paragraph("Threat Intelligence Registration", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Restricted", table_cell_style)],
        [Paragraph("Autonomous Policy Toggles", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Restricted", table_cell_style)],
        [Paragraph("Risk Threshold Settings", table_cell_style), Paragraph("Full Access", table_cell_style), Paragraph("Restricted", table_cell_style), Paragraph("Restricted", table_cell_style)]
    ]

    rbac_table = Table(rbac_data, colWidths=[150, 130, 130, 130])
    rbac_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F1E9DC")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#DED3C5")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(rbac_table)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully generated: {pdf_filename}")

if __name__ == "__main__":
    build_pdf()
