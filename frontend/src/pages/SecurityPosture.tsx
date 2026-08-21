import React, { useEffect, useState } from 'react';
import { assetService } from '../services/api';
import { ShieldCheck, AlertCircle, ArrowUpRight } from 'lucide-react';

export const SecurityPosture: React.FC = () => {
  const [posture, setPosture] = useState<any>(null);

  useEffect(() => {
    assetService.getPosture()
      .then(res => setPosture(res))
      .catch(err => console.error('Failed to load posture', err));
  }, []);

  if (!posture) return <div className="p-8 text-center text-[#75675A] font-sans text-xs">Evaluating Security Posture Score...</div>;

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      <div className="border-b border-[#DED3C5] pb-4 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
            <ShieldCheck className="w-6 h-6 text-[#A96542]" />
            Organization Security Posture Scorecard
          </h1>
          <p className="text-xs text-[#75675A] mt-1">Multi-Category Security Score Across Identity, Email, Network, Endpoints & Cloud</p>
        </div>
      </div>

      {/* Overall Score */}
      <div className="soc-panel p-6 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <span className="text-xs text-[#75675A] font-mono uppercase block">Overall Security Health</span>
          <h2 className="text-3xl font-semibold font-mono text-[#332A24] mt-1">{posture.overall_score} / 100</h2>
          <p className="text-xs text-[#16A34A] font-semibold mt-0.5">{posture.status}</p>
        </div>
        <div className="p-4 bg-[#F0E2D3] border border-[#A96542]/40 rounded-[6px] max-w-sm text-xs text-[#332A24]">
          <span className="font-semibold block text-[#A66F4A] uppercase font-mono">Executive Summary</span>
          <span>Perimeter email & web defenses are effective. 8 active response policies are enforcing protection.</span>
        </div>
      </div>

      {/* Category Breakdown */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-xs font-sans">
        {posture.categories?.map((cat: any, idx: number) => (
          <div key={idx} className="soc-panel p-5 space-y-3">
            <div className="flex items-center justify-between border-b border-[#DED3C5] pb-2">
              <h3 className="font-semibold text-[#332A24] text-sm">{cat.category}</h3>
              <span className="font-mono font-semibold text-sm text-[#A96542]">{cat.score} / 100</span>
            </div>
            <div>
              <span className="text-[#75675A] block">Top Recommendation:</span>
              <p className="text-[#332A24] font-medium mt-0.5">{cat.recommendation}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
