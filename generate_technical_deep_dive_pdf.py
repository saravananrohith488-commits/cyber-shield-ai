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
            self.drawString(36, 762, "CyberShield AI — Codebase Technical Function Architecture Manual")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(36, 754, 576, 754)

        # Footer (all pages)
        footer_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(576, 30, footer_text)
        self.drawString(36, 30, "CONFIDENTIAL — Complete Technical Function & Algorithmic Reference")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(36, 42, 576, 42)
        
        self.restoreState()


def build_technical_pdf(output_filename="CyberShield_AI_Technical_Function_Architecture_Manual.pdf"):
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
    navy_dark = colors.HexColor("#0B0F19")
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
        fontSize=12,
        leading=15,
        textColor=blue_primary,
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        "SectionH2",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=13,
        textColor=text_dark,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        "BodyStyleCustom",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=12,
        textColor=text_dark,
        spaceAfter=5
    )

    code_block_style = ParagraphStyle(
        "CodeBlock",
        parent=body_style,
        fontName="Courier",
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#0F172A"),
        backColor=colors.HexColor("#F1F5F9"),
        borderWidth=0.5,
        borderColor=colors.HexColor("#CBD5E1"),
        borderPadding=5,
        spaceAfter=6
    )

    tbl_header_style = ParagraphStyle(
        "TblHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=10,
        textColor=colors.white
    )

    tbl_cell_style = ParagraphStyle(
        "TblCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.5,
        leading=10,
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
    story.append(Paragraph("CyberShield AI — Technical Function Architecture Manual", title_style))
    story.append(Paragraph("Deep Technical Codebase Reference & Algorithmic Breakdown", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=blue_bright, spaceBefore=0, spaceAfter=10))

    # Document Header Table
    meta_table_data = [
        [
            Paragraph("<b>Document:</b> Technical Function Deep-Dive Manual", body_style),
            Paragraph("<b>Target Base:</b> C:\\Users\\sarav\\Desktop\\hackthon", body_style)
        ],
        [
            Paragraph("<b>Backend Engine:</b> Python 3.11 / FastAPI / SQLAlchemy", body_style),
            Paragraph("<b>Frontend UI:</b> React 18 / TypeScript / Vite / Tailwind", body_style)
        ],
        [
            Paragraph("<b>ML Model:</b> RandomForest (Scikit-Learn)", body_style),
            Paragraph("<b>Auth Protocol:</b> JWT HS256 + bcrypt direct salt", body_style)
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

    # Section 1: Security & Authentication Functions
    story.append(Paragraph("1. Core Security & Authentication Functions (app/core/security.py)", h1_style))
    
    story.append(Paragraph("<b>Function: <code>get_password_hash(password: str) -> str</code></b>", h2_style))
    story.append(Paragraph("• <b>Technical Implementation:</b> Takes plain-text password string, encodes to UTF-8 bytes, generates a secure random salt using <code>bcrypt.gensalt()</code>, and hashes it via <code>bcrypt.hashpw()</code>. Returns stored UTF-8 hash string.", body_style))
    story.append(Paragraph("<code>def get_password_hash(password: str) -> str:<br/>&nbsp;&nbsp;&nbsp;&nbsp;pwd_bytes = password.encode('utf-8')<br/>&nbsp;&nbsp;&nbsp;&nbsp;salt = bcrypt.gensalt()<br/>&nbsp;&nbsp;&nbsp;&nbsp;return bcrypt.hashpw(pwd_bytes, salt).decode('utf-8')</code>", code_block_style))

    story.append(Paragraph("<b>Function: <code>verify_password(plain_password: str, hashed_password: str) -> bool</code></b>", h2_style))
    story.append(Paragraph("• <b>Technical Implementation:</b> Compares plain-text password input against saved hash via <code>bcrypt.checkpw()</code>. Protects against timing side-channel attacks.", body_style))

    story.append(Paragraph("<b>Function: <code>create_access_token(subject, role, organization_id, expires_delta) -> str</code></b>", h2_style))
    story.append(Paragraph("• <b>Technical Implementation:</b> Builds payload dictionary containing expiration (<code>exp</code>), user ID (<code>sub</code>), role (<code>role</code>), and organization ID (<code>org_id</code>). Encodes signed JWT token using <code>HS256</code> algorithm and secret key.", body_style))
    story.append(Spacer(1, 8))

    # Section 2: URL Analysis Engine Functions
    story.append(Paragraph("2. Static Lexical URL Analysis Engine (app/engines/url_engine.py)", h1_style))

    story.append(Paragraph("<b>Function: <code>calculate_shannon_entropy(text: str) -> float</code></b>", h2_style))
    story.append(Paragraph("• <b>Algorithmic Math:</b> Computes Shannon information entropy \( H(X) = -\sum P(x_i) \log_2 P(x_i) \) to measure character randomness. High entropy (>4.0) flags Domain Generation Algorithms (DGA) or obfuscated hostname strings.", body_style))
    story.append(Paragraph("<code>def calculate_shannon_entropy(text: str) -> float:<br/>&nbsp;&nbsp;&nbsp;&nbsp;prob = [float(text.count(c)) / len(text) for c in dict.fromkeys(list(text))]<br/>&nbsp;&nbsp;&nbsp;&nbsp;return round(- sum([p * math.log(p) / math.log(2.0) for p in prob]), 3)</code>", code_block_style))

    story.append(Paragraph("<b>Function: <code>levenshtein_distance(s1: str, s2: str) -> int</code></b>", h2_style))
    story.append(Paragraph("• <b>Algorithmic Math:</b> Calculates dynamic programming edit distance matrix (insertions, deletions, substitutions) between string tokens to identify typosquatting.", body_style))

    story.append(Paragraph("<b>Function: <code>detect_brand_impersonation(domain: str) -> dict</code></b>", h2_style))
    story.append(Paragraph("• <b>Technical Implementation:</b> Splits domain into tokens by dot/hyphen/underscore. Normalizes character substitutions (0→o, 1→l, 3→e, @→a), checks against protected brand dictionary (`microsoft`, `paypal`, `google`), computes similarity percentage, and flags look-alike domains.", body_style))

    story.append(Paragraph("<b>Function: <code>analyze_url_static(url: str) -> dict</code></b>", h2_style))
    story.append(Paragraph("• <b>Technical Implementation:</b> Parses URL scheme, hostname, path, and query parameters. Evaluates 9 risk dimensions: (1) Excessive length >80, (2) Raw IP hostname, (3) Subdomain count ≥2, (4) Shannon entropy >4.0, (5) Suspicious TLD (.xyz, .top), (6) Brand impersonation, (7) Credential keywords in path, (8) Unencrypted HTTP, (9) Punycode obfuscation.", body_style))
    story.append(Spacer(1, 8))

    # Section 3: Email, Fraud & QR Engine Functions
    story.append(Paragraph("3. Email, Fraud & QR Threat Engine Functions", h1_style))

    story.append(Paragraph("<b>Engine: <code>email_engine.py</code></b>", h2_style))
    story.append(Paragraph("• <code>parse_sender(sender_str)</code>: Extracts display name and email domain.<br/>• <code>analyze_email_content(...)</code>: Evaluates display name vs domain mismatch (detecting CEO impersonation when display name claims CEO but sender domain is external), parses SPF/DKIM/DMARC headers, scores urgency & financial wire transfer keywords, and routes embedded URLs into <code>analyze_url_static</code>.", body_style))

    story.append(Paragraph("<b>Engine: <code>fraud_engine.py</code></b>", h2_style))
    story.append(Paragraph("• <code>analyze_message_fraud(message_body, channel, sender_info)</code>: Regex pattern matching against CEO fraud lures, direct deposit payroll updates, bank account suspension lures, OTP harvesting, and URL shorteners (`bit.ly`).", body_style))

    story.append(Paragraph("<b>Engine: <code>qr_engine.py</code></b>", h2_style))
    story.append(Paragraph("• <code>analyze_qr_payload(payload_text)</code>: Decodes raw QR string payloads, checks for WiFi auto-connect structures or embedded URLs, and routes web targets into the static URL scanner.", body_style))

    story.append(Paragraph("<b>Engine: <code>file_engine.py</code></b>", h2_style))
    story.append(Paragraph("• <code>analyze_file_metadata(filename, file_size_bytes, file_bytes)</code>: Computes SHA256 hash signature, checks masquerading double extensions (`invoice.pdf.exe`), inspects PE binary header (`MZ` magic bytes), and flags macro-enabled office containers (.docm, .xlsm).", body_style))

    story.append(Spacer(1, 8))

    # Section 4: AI Unified Risk Engine & Policy Execution
    story.append(Paragraph("4. AI Unified Risk Engine & Autonomous Policy Execution Functions", h1_style))

    story.append(Paragraph("<b>Function: <code>predict_threat_probability(features: dict) -> dict</code> (app/ml/predictor.py)</b>", h2_style))
    story.append(Paragraph("• <b>Technical Implementation:</b> Transforms feature dict into 8-dimensional NumPy array vector: <code>[url_length, domain_entropy, subdomain_count, brand_impersonation_score, urgency_keyword_count, payment_keyword_count, header_anomaly_flag, threat_intel_match_score]</code>. Passes vector through serialized RandomForestClassifier (<code>clf.predict_proba</code>) to return ML probability score.", body_style))

    story.append(Paragraph("<b>Function: <code>evaluate_unified_risk(...) -> dict</code> (app/engines/risk_engine.py)</b>", h2_style))
    story.append(Paragraph("• <b>Technical Implementation:</b> Calculates weighted score:<br/>"
                           "<code>final_score = round(0.35 * rule_score + 0.35 * ml_score + 0.20 * threat_intel_match + 0.10 * heuristic_score)</code><br/>"
                           "Computes confidence percentage based on indicator convergence, severity (`CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, `INFO`), verdict classification (`SAFE`, `SUSPICIOUS`, `PHISHING`, `FRAUD`, `MALICIOUS`), and generates top reasons explainability list.", body_style))

    story.append(Paragraph("<b>Function: <code>execute_autonomous_policy(...) -> dict</code> (app/engines/policy_engine.py)</b>", h2_style))
    story.append(Paragraph("• <b>Technical Implementation:</b> Queries active <code>ResponsePolicy</code> records matching organization and risk threshold. Automatically creates <code>Incident</code> database entity, attaches extracted <code>IncidentIndicator</code> records, records <code>IncidentEvent</code> timeline events, feeds high-severity indicators into <code>ThreatIndicator</code> database, and executes simulated <code>ResponseAction</code> records.", body_style))

    story.append(Spacer(1, 8))

    # Section 5: Summary Table of Codebase Functions
    story.append(Paragraph("5. Architectural Master Function Index", h1_style))

    func_rows = [
        [Paragraph("Module / File", tbl_header_style), Paragraph("Function Name", tbl_header_style), Paragraph("Input Parameters", tbl_header_style), Paragraph("Output & Technical Purpose", tbl_header_style)],
        [Paragraph("app/core/security.py", tbl_cell_mono), Paragraph("get_password_hash", tbl_cell_bold), Paragraph("password: str", tbl_cell_style), Paragraph("Returns bcrypt salt hash string", tbl_cell_style)],
        [Paragraph("app/core/security.py", tbl_cell_mono), Paragraph("create_access_token", tbl_cell_bold), Paragraph("sub, role, org_id, exp", tbl_cell_style), Paragraph("Encodes HS256 JWT token string", tbl_cell_style)],
        [Paragraph("app/engines/url_engine.py", tbl_cell_mono), Paragraph("calculate_shannon_entropy", tbl_cell_bold), Paragraph("text: str", tbl_cell_style), Paragraph("Returns float entropy score (0.0-8.0)", tbl_cell_style)],
        [Paragraph("app/engines/url_engine.py", tbl_cell_mono), Paragraph("levenshtein_distance", tbl_cell_bold), Paragraph("s1: str, s2: str", tbl_cell_style), Paragraph("Returns int edit distance", tbl_cell_style)],
        [Paragraph("app/engines/url_engine.py", tbl_cell_mono), Paragraph("detect_brand_impersonation", tbl_cell_bold), Paragraph("domain: str", tbl_cell_style), Paragraph("Returns dict with similarity % and brand", tbl_cell_style)],
        [Paragraph("app/engines/url_engine.py", tbl_cell_mono), Paragraph("analyze_url_static", tbl_cell_bold), Paragraph("url: str", tbl_cell_style), Paragraph("Returns dict with 9 risk factors & rule score", tbl_cell_style)],
        [Paragraph("app/engines/email_engine.py", tbl_cell_mono), Paragraph("analyze_email_content", tbl_cell_bold), Paragraph("sender, recip, subj, body, headers", tbl_cell_style), Paragraph("Returns dict with BEC & header factors", tbl_cell_style)],
        [Paragraph("app/engines/fraud_engine.py", tbl_cell_mono), Paragraph("analyze_message_fraud", tbl_cell_bold), Paragraph("message_body, channel, sender", tbl_cell_style), Paragraph("Returns dict with digital fraud tactics", tbl_cell_style)],
        [Paragraph("app/engines/file_engine.py", tbl_cell_mono), Paragraph("analyze_file_metadata", tbl_cell_bold), Paragraph("filename, size, file_bytes", tbl_cell_style), Paragraph("Returns dict with double ext & PE flags", tbl_cell_style)],
        [Paragraph("app/ml/predictor.py", tbl_cell_mono), Paragraph("predict_threat_probability", tbl_cell_bold), Paragraph("features: dict", tbl_cell_style), Paragraph("Runs RandomForest inference, returns score 0-100", tbl_cell_style)],
        [Paragraph("app/engines/risk_engine.py", tbl_cell_mono), Paragraph("evaluate_unified_risk", tbl_cell_bold), Paragraph("source, rule, factors, ml, threat", tbl_cell_style), Paragraph("Computes weighted risk score, severity & explainability", tbl_cell_style)],
        [Paragraph("app/engines/policy_engine.py", tbl_cell_mono), Paragraph("execute_autonomous_policy", tbl_cell_bold), Paragraph("db, org_id, source, title, risk", tbl_cell_style), Paragraph("Executes policy rules, creates incident & response logs", tbl_cell_style)]
    ]
    t_func = Table(func_rows, colWidths=[110, 120, 110, 200])
    t_func.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), blue_primary),
        ('GRID', (0,0), (-1,-1), 0.5, border_color),
        ('PADDING', (0,0), (-1,-1), 3.5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_func)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Technical Function Architecture Manual PDF successfully generated at: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    out_tech_pdf = os.path.join(os.path.dirname(__file__), "CyberShield_AI_Technical_Function_Architecture_Manual.pdf")
    build_technical_pdf(out_tech_pdf)
