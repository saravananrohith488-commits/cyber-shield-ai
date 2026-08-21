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
            self.drawString(36, 762, "CyberShield AI — 10-Minute College Project Presentation & Defense Script")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(36, 754, 576, 754)

        # Footer (all pages)
        footer_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(576, 30, footer_text)
        self.drawString(36, 30, "CyberShield AI Presentation Script | Word-for-Word 10-Minute Hackathon Pitch")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(36, 42, 576, 42)
        
        self.restoreState()


def build_speech_pdf(output_filename="CyberShield_AI_10_Minute_Presentation_Speech.pdf"):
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
        leading=13.5,
        textColor=text_dark,
        spaceAfter=6
    )

    speech_box = ParagraphStyle(
        "SpeechBox",
        parent=body_style,
        fontName="Helvetica-Oblique",
        fontSize=9,
        leading=13.5,
        textColor=colors.HexColor("#0F172A"),
        backColor=colors.HexColor("#F8FAFC"),
        borderWidth=0.5,
        borderColor=colors.HexColor("#CBD5E1"),
        borderPadding=6,
        spaceAfter=8
    )

    time_cue_style = ParagraphStyle(
        "TimeCue",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=13,
        textColor=colors.white,
        spaceBefore=8,
        spaceAfter=4
    )

    story = []

    # Title Banner
    story.append(Paragraph("CyberShield AI — 10-Minute Presentation & Defense Speech Script", title_style))
    story.append(Paragraph("Word-for-Word Timed Speech Script for College Project Presentation & Hackathon Pitch", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=blue_bright, spaceBefore=0, spaceAfter=10))

    # Meta Table
    meta_table_data = [
        [
            Paragraph("<b>Target Presentation:</b> 10-Minute Final Defense / Pitch", body_style),
            Paragraph("<b>Project Name:</b> CyberShield AI", body_style)
        ],
        [
            Paragraph("<b>Demo Roles:</b> Nithin (Admin), Dhakshatha (Analyst), Beneta (Employee)", body_style),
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

    # Speech Sections
    speech_sections = [
        ("MINUTE 0:00 – 1:00: The Opening Hook & SME Cybersecurity Crisis",
         blue_primary,
         "\"Respected Judges, Evaluators, and Fellow Engineers, good morning! Imagine a small financial firm of 25 employees. One morning, an employee receives an email claiming to be from the CEO requesting an urgent $45,000 wire transfer for a vendor invoice. At the same time, another employee receives an invoice attachment named 'Quarterly_Invoice.pdf.exe'. Within minutes, the business suffers catastrophic credential theft and financial loss.<br/><br/>"
         "This is the reality for Small and Medium Enterprises (SMEs) today. SMEs account for over 43% of cyberattacks, yet over 80% cannot afford traditional enterprise SIEM platforms like Splunk or CrowdStrike. Today, we are proud to present <b>CyberShield AI — Autonomous Phishing & Digital Fraud Defense for SMEs</b>, a platform engineered to provide enterprise-grade, automated cyber defense without expensive infrastructure.\""),

        ("MINUTE 1:00 – 2:30: High-Level System Architecture & Technology Stack",
         navy_dark,
         "\"CyberShield AI is built on a modern, decoupled architecture designed for sub-50-millisecond execution. On the frontend, we use React 18, TypeScript, and Tailwind CSS to deliver an intuitive, dark-themed SOC Console. On the backend, we use Python FastAPI with asynchronous Starlette routing, giving us 3x faster execution than traditional frameworks.<br/><br/>"
         "Our storage layer uses SQLAlchemy ORM supporting instant zero-configuration SQLite for demonstrations while remaining 100% compatible with production PostgreSQL. Security is enforced using direct bcrypt salt hashing and stateless PyJWT tokens signed with HS256 algorithm and 8-hour access session expiration.\""),

        ("MINUTE 2:30 – 4:30: Live Multi-Vector Scanner Demonstration",
         blue_bright,
         "\"Let us demonstrate our 5 threat analyzers live! First, our <b>URL Phishing Scanner</b>: When a user enters a suspicious domain like <i>micr0soft-login-portal.security-update.xyz</i>, our engine calculates mathematical Shannon entropy. An entropy score above 4.0 detects random DGA obfuscation, while our Levenshtein distance algorithm identifies brand typosquatting on <i>micr0soft</i>.<br/><br/>"
         "Second, our <b>Email BEC Analyzer</b>: It detects display name versus sender domain mismatches, parses SPF/DKIM/DMARC authentication headers, and flags wire transfer urgency keywords.<br/><br/>"
         "Third, our <b>File Attachment Inspector</b>: The browser reads file bytes in Base64 with a 5MB safety limit, calculates exact SHA-256 byte hashes, and inspects binary <code>MZ</code> magic headers, exposing executable malware disguised as documents. Finally, our <b>QR Code Scanner</b> decodes QR text payloads and routes web destinations into our machine learning feature pipeline.\""),

        ("MINUTE 4:30 – 6:30: AI Unified Risk Engine & Autonomous Policy Containment",
         emerald_green,
         "\"Now, how does our AI make decisions? To eliminate non-deterministic LLM hallucinations, CyberShield AI implements a weighted hybrid scoring formula:<br/>"
         "<i>Unified Risk Score = (0.35 × Rule Score) + (0.35 × ML Model Score) + (0.20 × Threat Intel Match) + (0.10 × Heuristics)</i>.<br/><br/>"
         "Our machine learning model is a 100-tree Scikit-Learn <code>RandomForestClassifier</code> achieving <b>96.4% Accuracy</b>. Once a risk score exceeds defined thresholds—for example, 90 for Critical—our <b>Autonomous Policy Engine</b> takes action in under 50 milliseconds! It creates a unique microsecond incident record, quarantines the payload in a sandbox buffer, adds domain block flags, and alerts analysts without waiting for human intervention.\""),

        ("MINUTE 6:30 – 8:00: Multi-Tiered Named RBAC Matrix & Role Demonstration",
         amber_orange,
         "\"CyberShield AI enforces strict Role-Based Access Control across three pre-configured demo users:<br/>"
         "1. <b>Nithin (SOC Admin):</b> Has full control over organization settings, adjusting Critical/High risk thresholds and toggling the autonomous response engine.<br/>"
         "2. <b>Dhakshatha (Security Analyst):</b> Manages incident triage, triages evidence event timelines, and registers clean indicator values into the threat intelligence feed.<br/>"
         "3. <b>Beneta (SME Employee):</b> Uses the Employee Security Hub to submit suspicious threats, track personal security ratings, and complete awareness training quizzes.<br/><br/>"
         "Public registration strictly forces all new accounts to EMPLOYEE role only, preventing privilege escalation attacks.\""),

        ("MINUTE 8:00 – 10:00: Key Novelties, Conclusion & Open for Q&A",
         red_danger,
         "\"In summary, CyberShield AI delivers six core novelties: (1) Zero-hallucination hybrid AI risk scoring, (2) Sub-50ms autonomous policy response, (3) Safe static browser Base64 file & binary magic header inspection, (4) QR quishing ML pipeline integration, (5) 5-minute incident deduplication, and (6) Safe simulation guarantees.<br/><br/>"
         "Our codebase is verified with 13 out of 13 backend Pytest tests passing cleanly and zero TypeScript compilation errors. Thank you for your time and attention! We are now open for your questions.\"")
    ]

    for title, color_bg, speech_text in speech_sections:
        # Section Header
        t_header = Table([[Paragraph(f"<b>{title}</b>", time_cue_style)]], colWidths=[540])
        t_header.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), color_bg),
            ('PADDING', (0,0), (-1,-1), 5),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        story.append(t_header)
        story.append(Spacer(1, 4))
        story.append(Paragraph(speech_text, speech_box))
        story.append(Spacer(1, 6))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"10-Minute Presentation Speech PDF generated successfully at: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    out_sp_pdf = os.path.join(os.path.dirname(__file__), "CyberShield_AI_10_Minute_Presentation_Speech.pdf")
    build_speech_pdf(out_sp_pdf)
