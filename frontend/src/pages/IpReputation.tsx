import React, { useState, useEffect } from 'react';
import { ipReputationService } from '../services/api';
import { Database, Search, ShieldAlert, Globe, Server, AlertTriangle } from 'lucide-react';

export const IpReputation: React.FC = () => {
  const [ip, setIp] = useState('185.220.101.5');
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    runIpScan('185.220.101.5');
  }, []);

  const runIpScan = async (targetIp: string) => {
    setLoading(true);
    try {
      const res = await ipReputationService.analyze(targetIp);
      setResult(res);
    } catch (err) {
      console.error('IP scan failed', err);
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
            <Database className="w-6 h-6 text-[#A96542]" />
            IP Threat Reputation & Geolocation Radar
          </h1>
          <p className="text-xs text-[#75675A] mt-1">ASN Intelligence, ISP Ownership, Geolocation, Abuse Confidence & Threat History</p>
        </div>
        <span className="px-3 py-1 bg-[#F0E8D8] border border-[#DED3C5] text-[#A66F4A] rounded text-xs font-mono font-semibold">
          IP Radar
        </span>
      </div>

      {/* Input */}
      <form onSubmit={(e) => { e.preventDefault(); runIpScan(ip); }} className="soc-panel p-4 flex items-center gap-3">
        <div className="relative flex-1">
          <Database className="w-4 h-4 text-[#75675A] absolute left-3 top-3" />
          <input
            type="text"
            value={ip}
            onChange={(e) => setIp(e.target.value)}
            placeholder="Enter IPv4 Address (e.g. 185.220.101.5)"
            required
            className="w-full pl-9 pr-4 py-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-xs text-[#332A24] font-mono focus:outline-none focus:border-[#A96542]"
          />
        </div>
        <button
          type="submit"
          disabled={loading}
          className="px-5 py-2 bg-[#A96542] hover:bg-[#8B5234] text-white text-xs font-semibold rounded-[6px] transition flex items-center gap-2"
        >
          {loading ? <Search className="w-4 h-4 animate-spin" /> : <Search className="w-4 h-4" />}
          <span>{loading ? 'Analyzing IP...' : 'Lookup IP'}</span>
        </button>
      </form>

      {result && (
        <div className="space-y-6">
          {/* Summary */}
          <div className="soc-panel p-5 flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <span className="text-xs text-[#75675A] font-mono uppercase block">Target IPv4 Address</span>
              <h2 className="text-2xl font-semibold font-mono text-[#332A24]">{result.ip_address}</h2>
              <p className="text-xs text-[#75675A]">{result.isp} ({result.country})</p>
            </div>
            <div className="text-right">
              <span className="text-xs text-[#75675A] font-mono uppercase block">Reputation Score</span>
              <span className={`text-2xl font-semibold font-mono ${result.risk_score >= 70 ? 'text-[#DC2626]' : 'text-[#16A34A]'}`}>
                {result.risk_score} / 100 ({result.severity})
              </span>
            </div>
          </div>

          {/* Details */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-xs font-sans">
            <div className="soc-panel p-5 space-y-3">
              <h3 className="font-semibold text-[#A66F4A] uppercase font-mono border-b border-[#DED3C5] pb-2">Network & Geolocation</h3>
              <div className="space-y-2">
                <div><span className="text-[#75675A] block">ASN Number:</span><span className="font-mono font-semibold text-[#332A24]">{result.asn}</span></div>
                <div><span className="text-[#75675A] block">ISP Name:</span><span className="font-semibold text-[#332A24]">{result.isp}</span></div>
                <div><span className="text-[#75675A] block">Country:</span><span className="font-semibold text-[#332A24]">{result.country}</span></div>
                <div><span className="text-[#75675A] block">Abuse Confidence Score:</span><span className="font-mono font-semibold text-[#DC2626]">{result.abuse_confidence_score}%</span></div>
              </div>
            </div>

            <div className="soc-panel p-5 space-y-3">
              <h3 className="font-semibold text-[#A66F4A] uppercase font-mono border-b border-[#DED3C5] pb-2">Threat Intelligence Correlation</h3>
              <div className="space-y-2">
                <span className="text-[#75675A] block">Threat Categories:</span>
                <div className="flex items-center gap-1.5 flex-wrap">
                  {result.threat_categories?.map((cat: string, idx: number) => (
                    <span key={idx} className="px-2 py-0.5 bg-[#DC2626]/10 text-[#DC2626] border border-[#DC2626]/20 rounded text-[11px] font-mono font-semibold">
                      {cat}
                    </span>
                  ))}
                </div>

                <span className="text-[#75675A] block pt-2">Associated Domains:</span>
                <div className="space-y-1 font-mono text-[11px]">
                  {result.associated_domains?.map((d: string, idx: number) => (
                    <div key={idx} className="p-2 bg-[#F1E9DC] rounded border border-[#DED3C5] text-[#332A24]">
                      {d}
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
