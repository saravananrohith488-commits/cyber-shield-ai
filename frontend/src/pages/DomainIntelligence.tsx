import React, { useState, useEffect } from 'react';
import { domainIntelService } from '../services/api';
import { Globe, Search, ShieldAlert, CheckCircle2, Server, Key, AlertTriangle } from 'lucide-react';

export const DomainIntelligence: React.FC = () => {
  const [domain, setDomain] = useState('micr0soft-login-portal.security-update.xyz');
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    runDomainScan('micr0soft-login-portal.security-update.xyz');
  }, []);

  const runDomainScan = async (targetDomain: string) => {
    setLoading(true);
    try {
      const res = await domainIntelService.analyze(targetDomain);
      setResult(res);
    } catch (err) {
      console.error('Domain analysis failed', err);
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
            <Globe className="w-6 h-6 text-[#A96542]" />
            Domain Intelligence & Typosquatting Investigation
          </h1>
          <p className="text-xs text-[#75675A] mt-1">WHOIS, DNS Records, Shannon Entropy, SSL Validation & Brand Impersonation Scans</p>
        </div>
        <span className="px-3 py-1 bg-[#F0E8D8] border border-[#DED3C5] text-[#A66F4A] rounded text-xs font-mono font-semibold">
          Domain Radar
        </span>
      </div>

      {/* Input */}
      <form onSubmit={(e) => { e.preventDefault(); runDomainScan(domain); }} className="soc-panel p-4 flex items-center gap-3">
        <div className="relative flex-1">
          <Globe className="w-4 h-4 text-[#75675A] absolute left-3 top-3" />
          <input
            type="text"
            value={domain}
            onChange={(e) => setDomain(e.target.value)}
            placeholder="Enter domain to inspect (e.g. micr0soft-login-portal.xyz)"
            required
            className="w-full pl-9 pr-4 py-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-xs text-[#332A24] focus:outline-none focus:border-[#A96542]"
          />
        </div>
        <button
          type="submit"
          disabled={loading}
          className="px-5 py-2 bg-[#A96542] hover:bg-[#8B5234] text-white text-xs font-semibold rounded-[6px] transition flex items-center gap-2"
        >
          {loading ? <Search className="w-4 h-4 animate-spin" /> : <Search className="w-4 h-4" />}
          <span>{loading ? 'Analyzing Domain...' : 'Inspect Domain'}</span>
        </button>
      </form>

      {result && (
        <div className="space-y-6">
          {/* Summary Banner */}
          <div className="soc-panel p-5 flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div className="space-y-1">
              <span className="text-xs text-[#75675A] font-mono uppercase">Domain Name</span>
              <h2 className="text-xl font-semibold font-mono text-[#332A24]">{result.domain}</h2>
              <p className="text-xs text-[#75675A]">Hosting IP: <strong className="text-[#332A24] font-mono">{result.ip_address}</strong> ({result.country})</p>
            </div>
            <div className="text-right space-y-1">
              <span className="text-xs text-[#75675A] font-mono uppercase block">Risk Score</span>
              <span className={`text-2xl font-semibold font-mono ${result.risk_score >= 80 ? 'text-[#DC2626]' : 'text-[#16A34A]'}`}>
                {result.risk_score} / 100 ({result.severity})
              </span>
            </div>
          </div>

          {/* 3-Column Info Cards */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-xs font-sans">
            {/* Card 1: WHOIS & Entropy */}
            <div className="soc-panel p-5 space-y-3">
              <h3 className="font-semibold text-[#A66F4A] uppercase font-mono flex items-center gap-1.5 border-b border-[#DED3C5] pb-2">
                <Server className="w-4 h-4 text-[#A96542]" /> WHOIS & Entropy
              </h3>
              <div className="space-y-2">
                <div>
                  <span className="text-[#75675A] block">Registrar:</span>
                  <span className="text-[#332A24] font-semibold">{result.registrar}</span>
                </div>
                <div>
                  <span className="text-[#75675A] block">Domain Age:</span>
                  <span className="text-[#332A24] font-semibold font-mono">{result.domain_age_days} Days</span>
                </div>
                <div>
                  <span className="text-[#75675A] block">Shannon Entropy:</span>
                  <span className="text-[#A96542] font-semibold font-mono">{result.shannon_entropy} bits/char</span>
                </div>
              </div>
            </div>

            {/* Card 2: DNS & Email Auth */}
            <div className="soc-panel p-5 space-y-3">
              <h3 className="font-semibold text-[#A66F4A] uppercase font-mono flex items-center gap-1.5 border-b border-[#DED3C5] pb-2">
                <Key className="w-4 h-4 text-[#A96542]" /> Email Auth (SPF/DMARC)
              </h3>
              <div className="space-y-2 font-mono text-[11px]">
                <div>
                  <span className="text-[#75675A] block font-sans text-xs">SPF Record:</span>
                  <span className="text-[#DC2626] font-semibold">{result.email_auth?.spf}</span>
                </div>
                <div>
                  <span className="text-[#75675A] block font-sans text-xs">DMARC Policy:</span>
                  <span className="text-[#DC2626] font-semibold">{result.email_auth?.dmarc}</span>
                </div>
              </div>
            </div>

            {/* Card 3: SSL Certificate */}
            <div className="soc-panel p-5 space-y-3">
              <h3 className="font-semibold text-[#A66F4A] uppercase font-mono flex items-center gap-1.5 border-b border-[#DED3C5] pb-2">
                <ShieldAlert className="w-4 h-4 text-[#A96542]" /> SSL Certificate
              </h3>
              <div className="space-y-2">
                <div>
                  <span className="text-[#75675A] block">Certificate Issuer:</span>
                  <span className="text-[#332A24] font-semibold">{result.ssl_certificate?.issuer}</span>
                </div>
                <div>
                  <span className="text-[#75675A] block">SSL Status:</span>
                  <span className="text-[#16A34A] font-semibold">Valid SSL Certificate</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
