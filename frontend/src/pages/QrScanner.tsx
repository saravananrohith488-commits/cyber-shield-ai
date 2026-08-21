import React, { useState, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import { analyzerService } from '../services/api';
import { AnalysisResult } from '../types';
import { RiskGauge } from '../components/RiskGauge';
import { QrCode, Search, ShieldAlert, AlertTriangle, ArrowRight, Info } from 'lucide-react';

export const QrScanner: React.FC = () => {
  const location = useLocation();
  const [payload, setPayload] = useState('http://pay-city-parking.online/checkout');
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    if (location.state?.demoPayload) {
      const payloadUrl = location.state.demoPayload;
      setPayload(payloadUrl);
      if (location.state?.autoRun) {
        runScan(payloadUrl);
      }
    }
  }, [location]);

  const runScan = async (targetPayload: string) => {
    setLoading(true);
    setResult(null);
    setError('');
    try {
      const res = await analyzerService.analyzeQr(targetPayload);
      setResult(res);
    } catch (err: any) {
      console.error('QR Scan failed', err);
      setError(err.response?.data?.detail || 'Cannot connect to the CyberShield backend. Please ensure the backend is running.');
    } finally {
      setLoading(false);
    }
  };

  const handleScan = (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    runScan(payload);
  };

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#3F3328]">
      <div className="border-b border-[#E2D5C3] pb-4 flex flex-col md:flex-row md:items-center justify-between gap-2">
        <div>
          <h1 className="text-xl font-extrabold text-[#3F3328] tracking-tight flex items-center gap-2">
            <QrCode className="w-5 h-5 text-[#B47A52]" />
            Module 4: QR Code (Quishing) Payload Scanner
          </h1>
          <p className="text-xs text-[#8B7968] font-mono mt-0.5">Safe QR Payload Inspection + Static Lexical & ML Feature Extraction</p>
        </div>
        <div className="px-2.5 py-1 bg-[#F0E8D8] border border-[#D8C7B3] rounded text-[#A66F4A] font-mono text-xs font-bold">
          Core Engine 4/5
        </div>
      </div>

      <div className="p-3 bg-[#FBF7EF] border border-[#E2D5C3] rounded-xl text-xs text-[#8B7968] font-mono flex items-center gap-2">
        <Info className="w-4 h-4 text-[#B47A52] shrink-0" />
        <span>How this works: Enter the decoded string text or URL contained within a QR code. The system safely evaluates embedded web targets through the full AI risk engine without opening dangerous links.</span>
      </div>

      <form onSubmit={handleScan} className="bg-[#FBF7EF] border border-[#E2D5C3] p-5 rounded-xl space-y-4 font-mono text-xs shadow-sm">
        <div>
          <label className="block text-[#3F3328] mb-1 font-semibold">Decoded QR Text or URL</label>
          <input
            type="text"
            value={payload}
            onChange={(e) => setPayload(e.target.value)}
            placeholder="e.g. http://pay-city-parking.online/checkout or WIFI:S:OfficeGuest;"
            required
            className="w-full p-2.5 bg-[#FFF9F0] border border-[#D8C7B3] rounded-lg text-[#3F3328] focus:outline-none focus:border-[#B47A52]"
          />
        </div>

        <button
          type="submit"
          disabled={loading}
          className="w-full py-2.5 bg-[#B47A52] hover:bg-[#A66F4A] text-white font-semibold rounded-lg transition flex items-center justify-center gap-2 shadow-sm"
        >
          {loading ? <Search className="w-4 h-4 animate-spin" /> : <ArrowRight className="w-4 h-4" />}
          <span>{loading ? 'Analyzing QR Payload...' : 'Analyze QR Code'}</span>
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
                  <span>Autonomous Policy Response Executed</span>
                </div>
                <p className="text-[#3F3328]">Incident Created: <strong>{result.incident_number}</strong></p>
                <p className="text-[#8B7968] text-[11px]">Simulated Actions: {(result.executed_actions || []).join(', ')}</p>
              </div>
            )}
          </div>

          <div className="lg:col-span-2 space-y-6">
            <div className="bg-[#FBF7EF] border border-[#E2D5C3] p-5 rounded-xl space-y-3 font-mono text-xs shadow-sm">
              <h2 className="font-bold text-[#A66F4A] uppercase tracking-wider">Detected QR Threat Factors</h2>
              
              {(!result.factors || result.factors.length === 0) ? (
                <div className="p-4 bg-[#F0F7EE] border border-[#CDE5C7] rounded-lg text-[#16A34A] text-center font-bold">
                  No suspicious URL structures or quishing indicators detected in QR payload. Payload is SAFE.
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
