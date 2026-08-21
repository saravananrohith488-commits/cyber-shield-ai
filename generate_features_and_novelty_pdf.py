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
            self.drawString(36, 762, "CyberShield AI — Platform Features, Novelty & Complete Role Options Guide")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(36, 754, 576, 754)

        # Footer (all pages)
        footer_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(576, 30, footer_text)
        self.drawString(36, 30, "CyberShield AI — Complete System & Role Access Manual | Academic Prototype")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(36, 42, 576, 42)
        
        self.restoreState()


def build_novelty_pdf(output_filename="CyberShield_AI_Features_and_Novelty_Guide.pdf"):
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
        spaceAfter=4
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
    story.append(Paragraph("CyberShield AI — System Features, Novelty & Complete Role Options Guide", title_style))
    story.append(Paragraph("Detailed Explanation of System Capabilities and Options Accessible by Admin, Analyst & Employee", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=blue_bright, spaceBefore=0, spaceAfter=10))

    # Meta Table
    meta_table_data = [
        [
            Paragraph("<b>Project:</b> CyberShield AI", body_style),
            Paragraph("<b>Domain:</b> SME Cybersecurity / AI Fraud Defense", body_style)
        ],
        [
            Paragraph("<b>Demo Users:</b> Nithin (Admin), Dhakshatha (Analyst), Beneta (Employee)", body_style),
            Paragraph("<b>Path:</b> C:\\Users\\sarav\\Desktop\\hackthon", body_style)
        ]
    ]
    t_meta = Table(meta_table_data, colWidths=[270, 270])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_light),
        ('BOX', (0,0), (-1,-1), 1, border_color),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 10))

    # Part 1: Core Novelties & Technical Innovations
    story.append(Paragraph("Part 1: Key Technical Novelties & System Breakthroughs", h1_style))
    
    novelty_box = Paragraph(
        "<b>1. Deterministic Hybrid AI Risk Engine (No LLM Hallucinations):</b><br/>"
        "Combines a deterministic 4-part weighted formula: <i>(0.35 × Rule Score) + (0.35 × ML Model) + (0.20 × Threat Intel) + (0.10 × Heuristics)</i>.<br/><br/>"
        "<b>2. Binary 'MZ' Header & Masquerading File Inspector:</b><br/>"
        "Inspects uploaded file bytes directly via browser Base64, computing exact SHA-256 hashes and detecting Windows Portable Executable (<code>MZ</code>) magic headers disguised with document extensions (e.g. <i>Quarterly_Invoice.pdf.exe</i>).<br/><br/>"
        "<b>3. QR Code Quishing ML Feature Pipeline Reuse:</b><br/>"
        "Decodes QR code text strings without opening dangerous links, extracting domain entropy, subdomain counts, brand typosquatting similarity, and threat feed matches directly into a 100-tree RandomForest ML classifier.<br/><br/>"
        "<b>4. Autonomous Policy Execution with 5-Minute Deduplication:</b><br/>"
        "Triggers automated sandbox quarantine and block flags in under 50ms while utilizing microsecond timestamp sequence generators and 5-minute deduplication windows to prevent alert fatigue.<br/><br/>"
        "<b>5. Multi-Tiered Role-Based Access Control (RBAC):</b><br/>"
        "Features pre-seeded named user roles for <b>Nithin (SOC Admin)</b>, <b>Dhakshatha (Security Analyst)</b>, and <b>Beneta (Employee)</b>, with strict public registration limits forcing new accounts to <code>EMPLOYEE</code> role only.<br/><br/>"
        "<b>6. Safe Simulation Guarantee:</b><br/>"
        "All containment actions (sandbox quarantine, domain block flags) operate safely within application demo states, ensuring zero external network exploit code execution.",
        ParagraphStyle("NoveltyBox", parent=body_style, fontName="Helvetica", fontSize=8.5, leading=12.5, textColor=colors.HexColor("#0F172A"), backColor=colors.HexColor("#F1F5F9"), borderWidth=1, borderColor=colors.HexColor("#CBD5E1"), borderPadding=8, spaceAfter=10)
    )
    story.append(novelty_box)

    # Part 2: Complete Explanation of Accessible Options by User Role
    story.append(Paragraph("Part 2: Complete Breakdown of Options Accessible by Each Role", h1_style))

    # SOC Admin
    story.append(Paragraph("<b>A. SOC Admin Role (Nithin — <code>nithin@demo.local</code>) — Full Control</b>", h2_style))
    admin_options = [
        [Paragraph("Accessible Option / Page", tbl_header_style), Paragraph("Allowed Actions & Technical Capability", tbl_header_style)],
        [Paragraph("1. System Settings (/settings)", tbl_cell_bold), Paragraph("Exclusive Admin access. Modify Risk Thresholds (Critical, High, Medium) with strict validation (Critical > High > Medium). Toggle global Autonomous Response Switch and Simulated Sandbox Isolation.", tbl_cell_style)],
        [Paragraph("2. SOC Dashboard (/dashboard)", tbl_cell_bold), Paragraph("Full organization security visibility. View live threat metrics cards, 7-day threat trend area chart, severity pie distribution, attack vector breakdown, and recent incidents.", tbl_cell_style)],
        [Paragraph("3. Response Policies (/policies)", tbl_cell_bold), Paragraph("Full access to view, create, edit, and toggle autonomous response rules (min/max risk thresholds, trigger severities, and executed actions).", tbl_cell_style)],
        [Paragraph("4. Threat Intelligence (/threat-intelligence)", tbl_cell_bold), Paragraph("Full access to view, search, and register clean indicator values (domains, IPs, emails, hashes) into the organization threat feed.", tbl_cell_style)],
        [Paragraph("5. Incident Management (/incidents)", tbl_cell_bold), Paragraph("Full access to view, filter, assign, and inspect all organizational security incidents and event timelines.", tbl_cell_style)],
        [Paragraph("6. Executive Reports (/reports)", tbl_cell_bold), Paragraph("Generate and export 1-click printable executive security summary reports for management.", tbl_cell_style)],
        [Paragraph("7. Audit Trail (/audit-logs)", tbl_cell_bold), Paragraph("Full access to search and inspect organization audit log history.", tbl_cell_style)]
    ]
    t_admin = Table(admin_options, colWidths=[160, 380])
    t_admin.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), blue_primary),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_admin)
    story.append(Spacer(1, 8))

    # Security Analyst
    story.append(Paragraph("<b>B. Security Analyst Role (Dhakshatha — <code>dhakshatha@demo.local</code>) — Operations & Triage</b>", h2_style))
    analyst_options = [
        [Paragraph("Accessible Option / Page", tbl_header_style), Paragraph("Allowed Actions & Technical Capability", tbl_header_style)],
        [Paragraph("1. Incident Triage (/incidents/:id)", tbl_cell_bold), Paragraph("Full triage control. Inspect incident evidence timelines, extracted indicators, and click <i>Confirm True Positive & Resolve</i> or <i>Mark False Positive</i> to update AI feedback.", tbl_cell_style)],
        [Paragraph("2. Threat Intelligence (/threat-intelligence)", tbl_cell_bold), Paragraph("View, search, and click <i>Register New Indicator</i> to add clean domain, IP, or hash indicators to the threat database.", tbl_cell_style)],
        [Paragraph("3. Response Policies (/policies)", tbl_cell_bold), Paragraph("View active policies and click toggle buttons to enable or disable specific policy execution rules.", tbl_cell_style)],
        [Paragraph("4. Threat Scanners (/url-scanner, etc.)", tbl_cell_bold), Paragraph("Full operational access to test URLs, Emails, Messages, QR codes, and File attachments.", tbl_cell_style)],
        [Paragraph("5. Restricted Options", tbl_cell_bold), Paragraph("Cannot access or modify System Settings (/settings). Displays warning banner if attempted.", tbl_cell_style)]
    ]
    t_analyst = Table(analyst_options, colWidths=[160, 380])
    t_analyst.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0F172A")),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_analyst)
    story.append(Spacer(1, 8))

    # SME Employee
    story.append(Paragraph("<b>C. SME Employee Role (Beneta — <code>beneta@demo.local</code>) — End-User Defense</b>", h2_style))
    employee_options = [
        [Paragraph("Accessible Option / Page", tbl_header_style), Paragraph("Allowed Actions & Technical Capability", tbl_header_style)],
        [Paragraph("1. Employee Hub (/employees)", tbl_cell_bold), Paragraph("Personal security dashboard displaying Beneta's security rating (<i>A+ Cyber Champion</i>), reported threat count, available training modules, and submission list with direct <i>View</i> links.", tbl_cell_style)],
        [Paragraph("2. Threat Scanners (/url-scanner, etc.)", tbl_cell_bold), Paragraph("Full access to report suspicious links, check phishing emails, inspect attachments (Base64 file reader with 5MB limit), and scan QR quishing payloads.", tbl_cell_style)],
        [Paragraph("3. Security Awareness (/awareness)", tbl_cell_bold), Paragraph("Complete micro-learning training modules and take interactive security quizzes.", tbl_cell_style)],
        [Paragraph("4. Restricted Options", tbl_cell_bold), Paragraph("Restricted from System Settings (/settings), adding threat indicators, creating/toggling response policies, or changing incident triage statuses. Restricted buttons are hidden or disabled with clear permission error messages.", tbl_cell_style)]
    ]
    t_employee = Table(employee_options, colWidths=[160, 380])
    t_employee.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), emerald_green),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_employee)
    story.append(Spacer(1, 10))

    # Part 3: Complete Platform Feature Matrix
    story.append(Paragraph("Part 3: Complete Platform Feature Matrix", h1_style))

    feat_rows = [
        [Paragraph("Module / Feature", tbl_header_style), Paragraph("Technical Mechanism", tbl_header_style), Paragraph("SME Defensive Benefit", tbl_header_style)],
        [
            Paragraph("URL Phishing Scanner", tbl_cell_bold),
            Paragraph("Shannon entropy (>4.0 DGA), IP host detection, .xyz TLD matching, Levenshtein brand distance (<i>micr0soft</i>).", tbl_cell_style),
            Paragraph("Blocks fake credential harvesting landing pages before employees enter corporate passwords.", tbl_cell_style)
        ],
        [
            Paragraph("BEC & Email Analyzer", tbl_cell_bold),
            Paragraph("Display name vs domain mismatch, SPF/DKIM/DMARC header parsing, wire transfer urgency NLP keywords.", tbl_cell_style),
            Paragraph("Prevents Business Email Compromise (BEC) and unauthorized CEO payment diversion.", tbl_cell_style)
        ],
        [
            Paragraph("SMS / Chat Fraud Scanner", tbl_cell_bold),
            Paragraph("Bank account suspension regex matching, shortened link obfuscation (bit.ly), OTP harvesting lures.", tbl_cell_style),
            Paragraph("Intercepts smishing attacks targeting SME financial accounts.", tbl_cell_style)
        ],
        [
            Paragraph("QR Quishing Inspector", tbl_cell_bold),
            Paragraph("Safe QR payload decoding, static URL lexical parsing, RandomForest ML feature vector evaluation.", tbl_cell_style),
            Paragraph("Protects employees from malicious QR codes on physical posters or digital invoices.", tbl_cell_style)
        ],
        [
            Paragraph("File Attachment Inspector", tbl_cell_bold),
            Paragraph("Browser Base64 reader (5MB limit), SHA-256 byte hashing, PE <i>MZ</i> binary header detection.", tbl_cell_style),
            Paragraph("Identifies disguised executable malware disguised as PDF or Office attachments.", tbl_cell_style)
        ],
        [
            Paragraph("SOC Security Dashboard", tbl_cell_bold),
            Paragraph("Live database aggregation, 7-day threat trend area chart, severity pie distribution, recent alerts table.", tbl_cell_style),
            Paragraph("Provides 100% real-time visibility into organization cyber threat posture.", tbl_cell_style)
        ],
        [
            Paragraph("Autonomous Policy Engine", tbl_cell_bold),
            Paragraph("Deterministic threshold matching, trigger category filters, stable action ordering, deduplication.", tbl_cell_style),
            Paragraph("Quarantines threats automatically in under 50ms without waiting for human analyst triage.", tbl_cell_style)
        ]
    ]
    t_feat = Table(feat_rows, colWidths=[120, 210, 210])
    t_feat.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), blue_primary),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_feat)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Comprehensive Features, Novelty & Role Options PDF generated successfully at: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    out_nov_pdf = os.path.join(os.path.dirname(__file__), "CyberShield_AI_Features_and_Novelty_Guide.pdf")
    build_novelty_pdf(out_nov_pdf)
