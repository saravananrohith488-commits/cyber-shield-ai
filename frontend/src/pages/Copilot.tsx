import React, { useState } from 'react';
import { copilotService } from '../services/api';
import { Bot, Send, ShieldAlert, Sparkles, HelpCircle, CheckCircle2, ArrowRight } from 'lucide-react';

export const Copilot: React.FC = () => {
  const [prompt, setPrompt] = useState('Is http://micr0soft-login-portal.security-update.xyz/login.php dangerous?');
  const [response, setResponse] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const presetQueries = [
    'Is http://micr0soft-login-portal.security-update.xyz/login.php dangerous?',
    'Summarize today\'s security activity and incident trends.',
    'What should I do about the CEO payment fraud incident?',
    'Which asset is most vulnerable in our organization?'
  ];

  const handleQuery = async (queryText?: string) => {
    const q = queryText || prompt;
    if (!q.trim()) return;
    setLoading(true);
    setResponse(null);
    try {
      const res = await copilotService.query(q);
      setResponse(res);
    } catch (err) {
      console.error('Copilot query failed', err);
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
            <Bot className="w-6 h-6 text-[#A96542]" />
            AI Security Copilot & Interactive Assistant
          </h1>
          <p className="text-xs text-[#75675A] mt-1">Autonomous Threat Reasoning, Evidence Synthesis & Defensive Action Guidance</p>
        </div>
        <span className="px-3 py-1 bg-[#F0E2D3] border border-[#A96542] text-[#332A24] rounded text-xs font-mono font-semibold">
          AI Copilot Active
        </span>
      </div>

      {/* Preset Queries */}
      <div className="space-y-2">
        <span className="text-xs text-[#75675A] font-medium flex items-center gap-1">
          <Sparkles className="w-3.5 h-3.5 text-[#A96542]" /> Preset Security Prompts:
        </span>
        <div className="flex items-center gap-2 overflow-x-auto pb-1 text-xs">
          {presetQueries.map((pq, idx) => (
            <button
              key={idx}
              onClick={() => { setPrompt(pq); handleQuery(pq); }}
              className="px-3 py-1.5 bg-[#FFFDF8] hover:bg-[#F1E9DC] border border-[#DED3C5] text-[#332A24] rounded-[6px] text-xs font-medium transition shrink-0"
            >
              {pq}
            </button>
          ))}
        </div>
      </div>

      {/* Input Box */}
      <form onSubmit={(e) => { e.preventDefault(); handleQuery(); }} className="soc-panel p-4 flex items-center gap-3">
        <div className="relative flex-1">
          <HelpCircle className="w-4 h-4 text-[#75675A] absolute left-3 top-3" />
          <input
            type="text"
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder="Ask AI Copilot about any URL, domain, IP, or security threat..."
            required
            className="w-full pl-9 pr-4 py-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-xs text-[#332A24] placeholder-[#75675A] focus:outline-none focus:border-[#A96542]"
          />
        </div>
        <button
          type="submit"
          disabled={loading}
          className="px-5 py-2 bg-[#A96542] hover:bg-[#8B5234] text-white text-xs font-semibold rounded-[6px] transition flex items-center gap-2 shrink-0"
        >
          {loading ? <Bot className="w-4 h-4 animate-spin" /> : <Send className="w-4 h-4" />}
          <span>{loading ? 'Reasoning...' : 'Ask Copilot'}</span>
        </button>
      </form>

      {/* Response Display */}
      {response && (
        <div className="soc-panel p-6 space-y-5 text-xs font-sans">
          {/* Finding & Risk */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-[#DED3C5] pb-4">
            <div>
              <span className="text-xs text-[#75675A] uppercase font-semibold font-mono block">AI Copilot Finding</span>
              <h2 className="text-base font-semibold text-[#332A24] mt-0.5">{response.finding}</h2>
            </div>
            <div className="flex items-center gap-3">
              <span className={`px-3 py-1 rounded text-xs font-bold font-mono ${
                response.risk === 'CRITICAL' ? 'bg-[#DC2626]/10 text-[#DC2626] border border-[#DC2626]/30' :
                response.risk === 'HIGH' ? 'bg-[#EA580C]/10 text-[#EA580C] border border-[#EA580C]/30' :
                'bg-[#16A34A]/10 text-[#16A34A] border border-[#16A34A]/30'
              }`}>
                {response.risk} RISK ({response.risk_score}/100)
              </span>
            </div>
          </div>

          {/* Reasoning */}
          <div className="space-y-1.5">
            <span className="text-xs font-semibold text-[#A66F4A] uppercase font-mono">Security Reasoning</span>
            <p className="p-3.5 bg-[#F1E9DC] border border-[#DED3C5] rounded-[6px] text-[#332A24] leading-relaxed">
              {response.reasoning}
            </p>
          </div>

          {/* Evidence */}
          <div className="space-y-2">
            <span className="text-xs font-semibold text-[#A66F4A] uppercase font-mono">Supporting Evidence & Indicators</span>
            <div className="space-y-1.5">
              {response.evidence.map((ev: string, idx: number) => (
                <div key={idx} className="p-2.5 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] flex items-center gap-2.5 text-[#332A24]">
                  <CheckCircle2 className="w-4 h-4 text-[#A96542] shrink-0" />
                  <span>{ev}</span>
                </div>
              ))}
            </div>
          </div>

          {/* Recommended Actions */}
          <div className="space-y-2">
            <span className="text-xs font-semibold text-[#A66F4A] uppercase font-mono">Recommended Defensive Actions</span>
            <div className="space-y-1.5">
              {response.recommended_actions.map((act: string, idx: number) => (
                <div key={idx} className="p-2.5 bg-[#F0E2D3] border border-[#A96542]/40 rounded-[6px] flex items-center justify-between text-[#332A24]">
                  <span>{act}</span>
                  <button className="px-2.5 py-1 bg-[#A96542] hover:bg-[#8B5234] text-white rounded text-[11px] font-medium transition flex items-center gap-1">
                    <span>Execute</span>
                    <ArrowRight className="w-3 h-3" />
                  </button>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
