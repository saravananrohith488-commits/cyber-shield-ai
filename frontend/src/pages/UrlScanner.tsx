import React, { useState, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import { analyzerService } from '../services/api';
import { AnalysisResult } from '../types';
import { RiskGauge } from '../components/RiskGauge';
import { Globe, Search, ShieldAlert, AlertTriangle, ArrowRight, Info } from 'lucide-react';

export const UrlScanner: React.FC = () => {
  const location = useLocation();
  const [url, setUrl] = useState('http://micr0soft-login-portal.security-update.xyz/login.php');
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    if (location.state?.demoPayload) {
      const payloadUrl = location.state.demoPayload;
      setUrl(payloadUrl);
      if (location.state?.autoRun) {
        runScan(payloadUrl);
      }
    }
  }, [location]);

  const runScan = async (targetUrl: string) => {
    setLoading(true);
    setResult(null);
    setError('');
    try {
      const res = await analyzerService.analyzeUrl(targetUrl);
      setResult(res);
    } catch (err: any) {
      console.error('URL Scan failed', err);
      setError(err.response?.data?.detail || 'URL analysis failed. Ensure backend server is running.');
    } finally {
      setLoading(false);
    }
  };

  const handleScan = (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    runScan(url);
  };

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#3F3328]">
      <div className="border-b border-[#E2D5C3] pb-4 flex flex-col md:flex-row md:items-center justify-between gap-2">
        <div>
          <h1 className="text-xl font-extrabold text-[#3F3328] tracking-tight flex items-center gap-2">
            <Globe className="w-5 h-5 text-[#B47A52]" />
            Module 1: Autonomous URL Phishing Scanner
          </h1>
          <p className="text-xs text-[#8B7968] font-mono mt-0.5">Static Lexical Analysis + DGA Entropy + Brand Impersonation + AI Model</p>
        </div>
        <div className="px-2.5 py-1 bg-[#F0E8D8] border border-[#D8C7B3] rounded text-[#A66F4A] font-mono text-xs font-bold">
          Core Engine 1/5
        </div>
      </div>

      <div className="p-3 bg-[#FBF7EF] border border-[#E2D5C3] rounded-xl text-xs text-[#8B7968] font-mono flex items-center gap-2">
        <Info className="w-4 h-4 text-[#B47A52] shrink-0" />
        <span>How this works: Analyzes suspicious web links for DGA character randomness, typosquatting brand distance (e.g. micr0soft), and suspicious TLDs.</span>
      </div>

      {/* Input Box */}
      <form onSubmit={handleScan} className="bg-[#FBF7EF] border border-[#E2D5C3] p-4 rounded-xl flex items-center gap-3 font-mono text-xs shadow-sm">
        <div className="relative flex-1">
          <Globe className="w-4 h-4 text-[#8B7968] absolute left-3 top-3" />
          <input
            type="text"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
            placeholder="Enter suspicious URL (e.g. http://micr0soft-login-verify.xyz/auth)"
            required
            className="w-full pl-9 pr-4 py-2 bg-[#FFF9F0] border border-[#D8C7B3] rounded-lg text-[#3F3328] placeholder-[#8B7968] focus:outline-none focus:border-[#B47A52]"
          />
        </div>
        <button
          type="submit"
          disabled={loading}
          className="px-5 py-2 bg-[#B47A52] hover:bg-[#A66F4A] text-white font-semibold rounded-lg transition flex items-center gap-2 shrink-0 shadow-sm"
        >
          {loading ? <Search className="w-4 h-4 animate-spin" /> : <ArrowRight className="w-4 h-4" />}
          <span>{loading ? 'Analyzing...' : 'Scan URL'}</span>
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

            {result.incident_number && (
              <div className="bg-[#DC2626]/10 border border-[#DC2626]/30 p-4 rounded-xl text-xs space-y-1 font-mono">
                <div className="flex items-center gap-2 font-bold text-[#DC2626]">
                  <ShieldAlert className="w-4 h-4" />
                  <span>Autonomous Policy Response Triggered</span>
                </div>
                <p className="text-[#3F3328]">Incident Created: <strong>{result.incident_number}</strong></p>
                <p className="text-[#8B7968] text-[11px]">Simulated Actions: {(result.executed_actions || []).join(', ')}</p>
              </div>
            )}
          </div>

          <div className="lg:col-span-2 space-y-6">
            <div className="bg-[#FBF7EF] border border-[#E2D5C3] p-5 rounded-xl space-y-3 font-mono text-xs shadow-sm">
              <h2 className="font-bold text-[#A66F4A] uppercase tracking-wider">AI Verdict & Recommended Action</h2>
              <div className="p-3 bg-[#F0E8D8] rounded border border-[#D8C7B3]">
                <p className="text-[#3F3328] font-medium">{result.explanation?.recommendation || result.recommendation}</p>
              </div>
            </div>

            <div className="bg-[#FBF7EF] border border-[#E2D5C3] p-5 rounded-xl space-y-3 font-mono text-xs shadow-sm">
              <h2 className="font-bold text-[#A66F4A] uppercase tracking-wider">Detected Risk Factors</h2>
              
              {(!result.factors || result.factors.length === 0) ? (
                <div className="p-4 bg-[#F0F7EE] border border-[#CDE5C7] rounded-lg text-[#16A34A] text-center font-bold">
                  No critical threat indicators or anomaly patterns detected. Content is SAFE.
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
