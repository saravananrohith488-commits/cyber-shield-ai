import React, { useState } from 'react';
import { iocService } from '../services/api';
import { ShieldCheck, Search, Cpu, CheckCircle2, ArrowRight } from 'lucide-react';

export const IocAnalyzer: React.FC = () => {
  const [ioc, setIoc] = useState('8.8.8.8');
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const sampleIocs = [
    '8.8.8.8',
    '185.220.101.5',
    'micr0soft-login-portal.security-update.xyz',
    'http://pay-city-parking.online/checkout',
    'john@evil-scam-mail.org',
    'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
  ];

  const runIocScan = async (targetIoc?: string) => {
    const queryVal = targetIoc || ioc;
    if (!queryVal.trim()) return;
    setLoading(true);
    try {
      const res = await iocService.analyze(queryVal);
      setResult(res);
    } catch (err) {
      console.error('IOC analysis failed', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Header */}
      <div className="border-b border-[#DED3C5] pb-4 flex flex-col md:flex-row md:items-center justify-between gap-2">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
            <Cpu className="w-6 h-6 text-[#A96542]" />
            Unified Auto-Detecting IOC Analyzer
          </h1>
          <p className="text-xs text-[#75675A] mt-1">Automatic Indicator Recognition for IPv4, Domains, URLs, SHA256 Hashes, and Email Addresses</p>
        </div>
        <span className="px-3 py-1 bg-[#F0E8D8] border border-[#DED3C5] text-[#A66F4A] rounded text-xs font-mono font-semibold">
          Auto IOC Engine
        </span>
      </div>

      {/* Preset IOC Buttons */}
      <div className="space-y-2">
        <span className="text-xs text-[#75675A] font-medium">Sample Test IOCs:</span>
        <div className="flex items-center gap-2 overflow-x-auto pb-1 text-xs">
          {sampleIocs.map((si, idx) => (
            <button
              key={idx}
              onClick={() => { setIoc(si); runIocScan(si); }}
              className="px-2.5 py-1 bg-[#FFFDF8] hover:bg-[#F1E9DC] border border-[#DED3C5] text-[#332A24] rounded-[6px] text-xs font-mono transition shrink-0"
            >
              {si}
            </button>
          ))}
        </div>
      </div>

      {/* Input Form */}
      <form onSubmit={(e) => { e.preventDefault(); runIocScan(); }} className="soc-panel p-4 flex items-center gap-3">
        <div className="relative flex-1">
          <Search className="w-4 h-4 text-[#75675A] absolute left-3 top-3" />
          <input
            type="text"
            value={ioc}
            onChange={(e) => setIoc(e.target.value)}
            placeholder="Enter any IPv4, Domain, URL, Hash, or Email address..."
            required
            className="w-full pl-9 pr-4 py-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-xs text-[#332A24] font-mono focus:outline-none focus:border-[#A96542]"
          />
        </div>
        <button
          type="submit"
          disabled={loading}
          className="px-5 py-2 bg-[#A96542] hover:bg-[#8B5234] text-white text-xs font-semibold rounded-[6px] transition flex items-center gap-2"
        >
          {loading ? <Cpu className="w-4 h-4 animate-spin" /> : <ArrowRight className="w-4 h-4" />}
          <span>{loading ? 'Analyzing IOC...' : 'Run Auto Analysis'}</span>
        </button>
      </form>

      {/* Results */}
      {result && (
        <div className="soc-panel p-6 space-y-5 text-xs font-sans">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-[#DED3C5] pb-4">
            <div>
              <div className="flex items-center gap-2">
                <span className="text-xs text-[#75675A] font-mono uppercase">Auto-Detected Type:</span>
                <span className="px-2 py-0.5 bg-[#F0E8D8] text-[#A96542] rounded text-xs font-mono font-bold">{result.detected_type}</span>
              </div>
              <h2 className="text-xl font-semibold font-mono text-[#332A24] mt-1">{result.ioc_value}</h2>
            </div>
            <div className="text-right">
              <span className="text-xs text-[#75675A] font-mono uppercase block">Risk Score</span>
              <span className={`text-2xl font-semibold font-mono ${result.risk_score >= 80 ? 'text-[#DC2626]' : 'text-[#16A34A]'}`}>
                {result.risk_score} / 100 ({result.severity})
              </span>
            </div>
          </div>

          <div className="space-y-2">
            <span className="text-xs font-semibold text-[#A66F4A] uppercase font-mono">Matched Threat Indicators</span>
            <div className="space-y-1.5">
              {result.threat_indicators?.map((ind: string, idx: number) => (
                <div key={idx} className="p-2.5 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] flex items-center gap-2 text-[#332A24]">
                  <CheckCircle2 className="w-4 h-4 text-[#A96542] shrink-0" />
                  <span>{ind}</span>
                </div>
              ))}
            </div>
          </div>

          <div className="p-4 bg-[#F0E2D3] border border-[#A96542]/40 rounded-[6px]">
            <span className="text-xs font-semibold text-[#A66F4A] uppercase font-mono block">Recommended Defense Action</span>
            <p className="text-xs text-[#332A24] font-medium mt-1">{result.recommended_action}</p>
          </div>
        </div>
      )}
    </div>
  );
};
