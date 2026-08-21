import React, { useState, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import { analyzerService } from '../services/api';
import { AnalysisResult } from '../types';
import { RiskGauge } from '../components/RiskGauge';
import { Mail, Search, ShieldAlert, AlertTriangle, ArrowRight, Info, CheckCircle2 } from 'lucide-react';

export const EmailAnalyzer: React.FC = () => {
  const location = useLocation();
  const [sender, setSender] = useState('CEO Johnathan Smith <john@evil-scam-mail.org>');
  const [recipient, setRecipient] = useState('david.miller@sme-corp.com');
  const [subject, setSubject] = useState('URGENT: Immediate $45,000 Wire Transfer Request');
  const [bodyText, setBodyText] = useState('David, please process an urgent wire transfer of $45,000 to our new vendor immediately. I am currently in confidential meetings so do not call me. Verify details via reply email only.');
  const [headersText, setHeadersText] = useState('Authentication-Results: spf=fail (sender IP 185.220.101.5); dkim=fail; dmarc=fail');
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    if (location.state?.demoPayload) {
      if (location.state.demoPayload === 'benign') {
        const bSender = 'HR Department <hr@apexcyber.com>';
        const bRecip = 'beneta@demo.local';
        const bSubj = 'Quarterly Team Building Survey';
        const bBody = 'Hi Team, please take 5 minutes to complete our quarterly team feedback survey at https://apexcyber.com/survey.';
        const bHeaders = 'Authentication-Results: spf=pass; dkim=pass; dmarc=pass';
        setSender(bSender);
        setRecipient(bRecip);
        setSubject(bSubj);
        setBodyText(bBody);
        setHeadersText(bHeaders);

        if (location.state?.autoRun) {
          runAnalysis(bSender, bRecip, bSubj, bBody, bHeaders);
        }
      } else {
        const mSender = 'CEO Johnathan Smith <john@evil-scam-mail.org>';
        const mRecip = 'david.miller@sme-corp.com';
        const mSubj = 'URGENT: Immediate $45,000 Wire Transfer Request';
        const mBody = 'David, please process an urgent wire transfer of $45,000 to our new vendor immediately. I am currently in confidential meetings so do not call me. Verify details via reply email only.';
        const mHeaders = 'Authentication-Results: spf=fail (sender IP 185.220.101.5); dkim=fail; dmarc=fail';
        setSender(mSender);
        setRecipient(mRecip);
        setSubject(mSubj);
        setBodyText(mBody);
        setHeadersText(mHeaders);

        if (location.state?.autoRun) {
          runAnalysis(mSender, mRecip, mSubj, mBody, mHeaders);
        }
      }
    }
  }, [location]);

  const runAnalysis = async (snd: string, rcp: string, sbj: string, bdy: string, hdrs: string) => {
    setLoading(true);
    setResult(null);
    setError('');
    try {
      const res = await analyzerService.analyzeEmail({
        sender: snd,
        recipient: rcp,
        subject: sbj,
        body_text: bdy,
        headers_text: hdrs
      });
      setResult(res);
    } catch (err: any) {
      console.error('Email Analysis failed', err);
      setError(err.response?.data?.detail || 'Email analysis failed. Ensure backend server is running.');
    } finally {
      setLoading(false);
    }
  };

  const handleAnalyze = (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    runAnalysis(sender, recipient, subject, bodyText, headersText);
  };

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#3F3328]">
      <div className="border-b border-[#E2D5C3] pb-4 flex flex-col md:flex-row md:items-center justify-between gap-2">
        <div>
          <h1 className="text-xl font-extrabold text-[#3F3328] tracking-tight flex items-center gap-2">
            <Mail className="w-5 h-5 text-[#B47A52]" />
            Module 2: Phishing & Business Email Compromise (BEC) Analyzer
          </h1>
          <p className="text-xs text-[#8B7968] font-mono mt-0.5">Sender Impersonation + Urgency/Fraud NLP + Link Extraction + Email Auth Headers (SPF/DKIM/DMARC)</p>
        </div>
        <div className="px-2.5 py-1 bg-[#F0E8D8] border border-[#D8C7B3] rounded text-[#A66F4A] font-mono text-xs font-bold">
          Core Engine 2/5
        </div>
      </div>

      <div className="p-3 bg-[#FBF7EF] border border-[#E2D5C3] rounded-xl text-xs text-[#8B7968] font-mono flex items-center gap-2">
        <Info className="w-4 h-4 text-[#B47A52] shrink-0" />
        <span>How this works: Inspects email display names versus sender domains, verifies SPF/DKIM headers, and scores wire transfer pressure. Email Analyzer powers 2 demo scenarios (CEO Payment Fraud vs Benign Internal Email).</span>
      </div>

      <form onSubmit={handleAnalyze} className="bg-[#FBF7EF] border border-[#E2D5C3] p-5 rounded-xl space-y-4 font-mono text-xs shadow-sm">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-[#3F3328] mb-1 font-semibold">From / Sender</label>
            <input
              type="text"
              value={sender}
              onChange={(e) => setSender(e.target.value)}
              className="w-full p-2 bg-[#FFF9F0] border border-[#D8C7B3] rounded text-[#3F3328] focus:outline-none focus:border-[#B47A52]"
            />
          </div>
          <div>
            <label className="block text-[#3F3328] mb-1 font-semibold">To / Recipient</label>
            <input
              type="text"
              value={recipient}
              onChange={(e) => setRecipient(e.target.value)}
              className="w-full p-2 bg-[#FFF9F0] border border-[#D8C7B3] rounded text-[#3F3328] focus:outline-none focus:border-[#B47A52]"
            />
          </div>
        </div>

        <div>
          <label className="block text-[#3F3328] mb-1 font-semibold">Email Subject</label>
          <input
            type="text"
            value={subject}
            onChange={(e) => setSubject(e.target.value)}
            className="w-full p-2 bg-[#FFF9F0] border border-[#D8C7B3] rounded text-[#3F3328] focus:outline-none focus:border-[#B47A52]"
          />
        </div>

        <div>
          <label className="block text-[#3F3328] mb-1 font-semibold">Email Body Content</label>
          <textarea
            value={bodyText}
            onChange={(e) => setBodyText(e.target.value)}
            rows={4}
            className="w-full p-2 bg-[#FFF9F0] border border-[#D8C7B3] rounded text-[#3F3328] focus:outline-none focus:border-[#B47A52] font-sans"
          ></textarea>
        </div>

        <div>
          <label className="block text-[#3F3328] mb-1 font-semibold">Raw Headers (Optional SPF/DKIM/DMARC)</label>
          <input
            type="text"
            value={headersText}
            onChange={(e) => setHeadersText(e.target.value)}
            className="w-full p-2 bg-[#FFF9F0] border border-[#D8C7B3] rounded text-[#3F3328] focus:outline-none focus:border-[#B47A52]"
          />
        </div>

        <button
          type="submit"
          disabled={loading}
          className="w-full py-2.5 bg-[#B47A52] hover:bg-[#A66F4A] text-white font-semibold rounded-lg transition flex items-center justify-center gap-2 shadow-sm"
        >
          {loading ? <Search className="w-4 h-4 animate-spin" /> : <ArrowRight className="w-4 h-4" />}
          <span>{loading ? 'Analyzing Email Content...' : 'Run CyberShield Email Security Analysis'}</span>
        </button>
      </form>

      {error && (
        <div className="p-4 bg-[#DC2626]/10 border border-[#DC2626]/30 rounded-xl text-[#DC2626] text-xs font-mono">
          {error}
        </div>
      )}

      {/* Results */}
      {result && (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="space-y-6">
            <RiskGauge
              score={result.risk_score}
              confidence={result.confidence}
              classification={result.classification}
            />

            {result.incident_number ? (
              <div className="bg-[#DC2626]/10 border border-[#DC2626]/30 p-4 rounded-xl text-xs space-y-1 font-mono">
                <div className="flex items-center gap-2 font-bold text-[#DC2626]">
                  <ShieldAlert className="w-4 h-4" />
                  <span>Autonomous Policy Response Executed</span>
                </div>
                <p className="text-[#3F3328]">Incident Created: <strong>{result.incident_number}</strong></p>
                <p className="text-[#8B7968] text-[11px]">Simulated Actions: {(result.executed_actions || []).join(', ')}</p>
              </div>
            ) : result.risk_score < 30 ? (
              <div className="bg-[#F0F7EE] border border-[#CDE5C7] p-4 rounded-xl text-xs space-y-1 font-mono">
                <div className="flex items-center gap-2 font-bold text-[#16A34A]">
                  <CheckCircle2 className="w-4 h-4" />
                  <span>Verified Safe Email Content</span>
                </div>
                <p className="text-[#3F3328]">Passing SPF/DKIM authentication. Zero threat indicators matched.</p>
              </div>
            ) : null}
          </div>

          <div className="lg:col-span-2 space-y-6">
            <div className="bg-[#FBF7EF] border border-[#E2D5C3] p-5 rounded-xl space-y-3 font-mono text-xs shadow-sm">
              <h2 className="font-bold text-[#A66F4A] uppercase tracking-wider">Detected Email Threat Factors</h2>
              
              {(!result.factors || result.factors.length === 0) ? (
                <div className="p-4 bg-[#F0F7EE] border border-[#CDE5C7] rounded-lg text-[#16A34A] text-center font-bold">
                  No phishing headers, sender impersonation, or financial pressure lures detected. Email is SAFE.
                </div>
              ) : (
                <div className="space-y-2">
                  {result.factors.map((f, idx) => (
                    <div key={idx} className="p-3 bg-[#F0E8D8] border border-[#D8C7B3] rounded-lg flex items-start gap-3">
                      <AlertTriangle className="w-4 h-4 text-[#D97706] shrink-0 mt-0.5" />
                      <div className="space-y-1 flex-1">
                        <div className="flex items-center justify-between font-semibold text-[#3F3328]">
                          <span>{f.name}</span>
                          <span className="text-[#DC2626] text-[11px]">+{f.weight} Risk</span>
                        </div>
                        <p className="text-[#8B7968] text-[11px]">{f.evidence}</p>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
