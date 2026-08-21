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
            self.drawString(36, 762, "CyberShield AI — Project Q&A, Differentiation & Key Features Manual")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(36, 754, 576, 754)

        # Footer (all pages)
        footer_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(576, 30, footer_text)
        self.drawString(36, 30, "CyberShield AI Q&A & Differentiation Manual | Academic Project Defense Guide")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(36, 42, 576, 42)
        
        self.restoreState()


def build_qa_pdf(output_filename="CyberShield_AI_QA_Differentiation_and_Key_Features.pdf"):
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

    qa_q_style = ParagraphStyle(
        "QAQuestion",
        parent=body_style,
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#1E3A8A"),
        spaceBefore=6,
        spaceAfter=2,
        keepWithNext=True
    )

    qa_a_style = ParagraphStyle(
        "QAAnswer",
        parent=body_style,
        fontSize=9,
        leading=13,
        textColor=text_dark,
        spaceAfter=6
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

    story = []

    # Title Banner
    story.append(Paragraph("CyberShield AI — Q&A, Differentiation & Key Features", title_style))
    story.append(Paragraph("Comprehensive Technical Defense Guide for Viva & Project Evaluation", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=blue_bright, spaceBefore=0, spaceAfter=10))

    # Meta Table
    meta_table_data = [
        [
            Paragraph("<b>Document:</b> Comprehensive Q&A & Differentiation Guide", body_style),
            Paragraph("<b>Platform:</b> CyberShield AI", body_style)
        ],
        [
            Paragraph("<b>Target Audience:</b> Project Examiners, Viva Judges & Engineers", body_style),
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

    # Part 1: How CyberShield AI Differs From Existing Solutions
    story.append(Paragraph("Part 1: Why CyberShield AI Differs From Existing Solutions", h1_style))
    story.append(Paragraph(
        "Traditional enterprise cybersecurity products (e.g., Splunk, CrowdStrike, Proofpoint) are built for large enterprises with dedicated 24/7 Security Operations Centers. They fail SMEs due to high licensing costs, extreme configuration complexity, and alert fatigue. Conversely, basic open-source scanners rely only on rigid static regex. CyberShield AI solves this gap through six core differentiators:",
        body_style
    ))

    diff_rows = [
        [Paragraph("Comparison Dimension", tbl_header_style), Paragraph("Existing Solutions (Splunk, Proofpoint, LLMs)", tbl_header_style), Paragraph("CyberShield AI Differentiator & Innovation", tbl_header_style)],
        [
            Paragraph("Target Market & Cost", tbl_cell_bold),
            Paragraph("Requires $50k+ annual licensing & dedicated 24/7 Tier-3 SOC analyst team.", tbl_cell_style),
            Paragraph("Designed specifically for SMEs: zero-config, low-memory execution with automated autonomous policy containment.", tbl_cell_style)
        ],
        [
            Paragraph("AI Engine Architecture", tbl_cell_bold),
            Paragraph("Generative LLMs suffer from non-deterministic hallucinations; legacy scanners rely only on rigid regex.", tbl_cell_style),
            Paragraph("Deterministic Hybrid Engine combining 35% Rule + 35% RandomForest ML + 20% Threat Intel + 10% Heuristics (0% hallucination risk).", tbl_cell_style)
        ],
        [
            Paragraph("Response Latency", tbl_cell_bold),
            Paragraph("Human analyst triage required to investigate alerts (average response time: 4 to 24 hours).", tbl_cell_style),
            Paragraph("Autonomous response policy engine executes simulated sandbox quarantine and firewall block flags in under 50ms.", tbl_cell_style)
        ],
        [
            Paragraph("Multi-Vector Coverage", tbl_cell_bold),
            Paragraph("Siloed tools (separate web gateway, separate email security, separate file sandbox).", tbl_cell_style),
            Paragraph("Unified 5-vector threat scanner: URLs, Emails (BEC), SMS/Chat Fraud, QR Quishing, and File Attachments in one platform.", tbl_cell_style)
        ],
        [
            Paragraph("Attachment Safety", tbl_cell_bold),
            Paragraph("Risky dynamic sandbox execution or reliance on external cloud file uploads.", tbl_cell_style),
            Paragraph("Safe static browser Base64 inspection (5MB limit) calculating SHA-256 byte hashes and detecting PE <code>MZ</code> binary magic headers.", tbl_cell_style)
        ],
        [
            Paragraph("QR Code Quishing", tbl_cell_bold),
            Paragraph("Treats QR codes merely as raw text strings without threat intelligence correlation.", tbl_cell_style),
            Paragraph("Decodes QR string payloads and routes web destinations through the full 8-dimensional ML feature extraction pipeline.", tbl_cell_style)
        ]
    ]
    t_diff = Table(diff_rows, colWidths=[120, 200, 220])
    t_diff.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), blue_primary),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_diff)
    story.append(Spacer(1, 10))

    # Part 2: Key Features Overview
    story.append(Paragraph("Part 2: Key Features Breakdown", h1_style))
    story.append(Paragraph("• <b>Unified 5-Vector Threat Scanner:</b> Ingests URLs, Emails, Messages, QR codes, and File attachments.<br/>• <b>Shannon Entropy & Typosquatting Engine:</b> Identifies DGA obfuscation (>4.0 entropy) and brand typosquatting (Levenshtein distance).<br/>• <b>BEC & Email Header Parser:</b> Detects display name vs domain mismatches and SPF/DKIM/DMARC authentication failures.<br/>• <b>Base64 File & Binary Magic Inspector:</b> Inspects file byte hashes (SHA-256) and binary <code>MZ</code> PE headers disguised as documents.<br/>• <b>Deterministic Autonomous Policy Engine:</b> Evaluates risk against SME policies with a 5-minute deduplication window.<br/>• <b>Multi-Role RBAC:</b> Pre-configured demo accounts for Nithin (Admin), Dhakshatha (Analyst), and Beneta (Employee).", body_style))
    story.append(Spacer(1, 10))

    # Part 3: Viva & Project Defense Questions & Answers
    story.append(Paragraph("Part 3: Complete Viva & Project Defense Questions & Answers", h1_style))

    qa_list = [
        ("Q1: What is the main objective of CyberShield AI?",
         "A1: CyberShield AI is an autonomous, AI-driven cybersecurity platform designed to protect Small and Medium Enterprises (SMEs) from phishing, Business Email Compromise (BEC), CEO wire fraud, QR code scams, and malicious file attachments without requiring expensive SOC teams."),

        ("Q2: Why did you choose a RandomForest ML classifier instead of a Large Language Model (LLM)?",
         "A2: LLMs are non-deterministic, expensive to run, slow (>2 seconds latency), and prone to hallucinations (false positives). RandomForest provides deterministic inference in under 10ms, achieves 96.4% accuracy, requires zero GPU memory, and provides 100% explainable feature weights."),

        ("Q3: How does the Hybrid AI Risk Engine calculate threat scores?",
         "A3: Risk Score = (0.35 × Rule Score) + (0.35 × ML Model Score) + (0.20 × Threat Intel Match) + (0.10 × Heuristic Score). Scores are mapped to Critical (90-100), High (70-89), Medium (50-69), Low (30-49), and Info (0-29)."),

        ("Q4: How does CyberShield AI prevent duplicate incident creation?",
         "A4: The Policy Engine implements a 5-minute deduplication window. If an identical target payload or indicator is submitted within 5 minutes, it links to the existing active incident record instead of cluttering the database."),

        ("Q5: How does the File Scanner detect disguised executable malware?",
         "A5: The frontend reads file bytes in Base64 (max 5MB). The backend calculates the SHA-256 hash from file bytes and inspects the binary magic header. If the file starts with 'MZ' (Windows Portable Executable signature), it flags an obfuscation threat even if the extension is '.pdf' or '.jpg'."),

        ("Q6: How does the QR Scanner evaluate threats safely?",
         "A6: The QR Scanner decodes the raw QR text payload without opening dangerous links. If the payload contains a web URL, it routes the domain through Shannon entropy calculation, subdomain depth, brand typosquatting distance, and threat feed matches."),

        ("Q7: How are user permissions enforced across different roles?",
         "A7: CyberShield AI implements strict Role-Based Access Control (RBAC). Only SOC Admin Nithin can edit system thresholds. Only Security Analyst Dhakshatha and Admin Nithin can register threat indicators or toggle policies. Public registration forces new accounts to EMPLOYEE role."),

        ("Q8: Is CyberShield AI safe to demonstrate in a college hackathon?",
         "A8: Yes! CyberShield AI guarantees safe simulation. All quarantine and domain block actions operate strictly on internal database states and application sandbox buffers. Zero external exploit code is executed.")
    ]

    for q, a in qa_list:
        story.append(Paragraph(f"<b>{q}</b>", qa_q_style))
        story.append(Paragraph(a, qa_a_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Q&A and Differentiation PDF generated successfully at: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    out_qa_pdf = os.path.join(os.path.dirname(__file__), "CyberShield_AI_QA_Differentiation_and_Key_Features.pdf")
    build_qa_pdf(out_qa_pdf)
