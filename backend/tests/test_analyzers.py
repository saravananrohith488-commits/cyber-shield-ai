from app.engines.url_engine import analyze_url_static
from app.engines.email_engine import analyze_email_content
from app.engines.fraud_engine import analyze_message_fraud
from app.engines.file_engine import analyze_file_metadata

def test_url_analyzer_phishing():
    url = "http://micr0soft-login-verify.security-check.xyz/login.php"
    res = analyze_url_static(url)
    assert res["rule_score"] >= 70
    assert len(res["factors"]) >= 2
    assert res["brand_impersonation"]["is_impersonation"] is True

def test_email_analyzer_spear_phishing():
    res = analyze_email_content(
        sender="CEO John Smith <scammer@external-mail.org>",
        recipient="finance@sme-corp.com",
        subject="URGENT: Immediate Wire Transfer Needed",
        body_text="Please process urgent wire transfer of $50,000 to new account immediately. Do not call me as I am in meetings."
    )
    assert res["rule_score"] >= 70
    assert res["urgency_count"] >= 1
    assert res["financial_count"] >= 1

def test_file_double_extension():
    res = analyze_file_metadata("Company_Bonus_List.pdf.exe", 102400)
    assert res["rule_score"] >= 70
    assert any(f["category"] == "MASQUERADING" for f in res["factors"])

def test_bank_suspension_sms_is_high_risk():
    res = analyze_message_fraud(
        "Your account is suspended. Click http://bit.ly/chase-verify-now immediately to restore access.",
        "SMS",
        "VM-BANKSEC"
    )
    assert res["rule_score"] >= 60
    assert len(res["factors"]) >= 3
