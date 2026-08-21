import React, { useEffect, useState } from 'react';
import { attackPathService } from '../services/api';
import { Network, ArrowRight, ShieldAlert, CheckCircle2, ChevronRight } from 'lucide-react';

export const AttackGraph: React.FC = () => {
  const [data, setData] = useState<any>(null);
  const [selectedNode, setSelectedNode] = useState<any>(null);

  useEffect(() => {
    attackPathService.getGraph()
      .then(res => {
        setData(res);
        if (res.nodes?.length > 0) setSelectedNode(res.nodes[0]);
      })
      .catch(err => console.error('Failed to load attack graph', err));
  }, []);

  if (!data) return <div className="p-8 text-center text-[#75675A] font-sans text-xs">Generating Visual Attack Graph Correlation...</div>;

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Header */}
      <div className="border-b border-[#DED3C5] pb-4 flex flex-col md:flex-row md:items-center justify-between gap-2">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
            <Network className="w-6 h-6 text-[#A96542]" />
            Attack Path Relationship Graph & Threat Correlation
          </h1>
          <p className="text-xs text-[#75675A] mt-1">Multi-Stage Campaign Chain: Phishing Email → Malicious URL → Credential Theft → Account Compromise</p>
        </div>
        <span className="px-3 py-1 bg-[#F0E8D8] border border-[#DED3C5] text-[#A66F4A] rounded text-xs font-mono font-semibold">
          Correlation Active
        </span>
      </div>

      {/* Campaign Banner */}
      <div className="soc-panel p-4 flex items-center justify-between font-mono text-xs">
        <div>
          <span className="text-[#75675A] uppercase block">Correlated Campaign</span>
          <span className="font-semibold text-sm text-[#332A24]">{data.campaign_name}</span>
        </div>
        <span className="px-2.5 py-1 bg-[#DC2626]/10 text-[#DC2626] border border-[#DC2626]/30 rounded font-semibold">
          5 Correlated Stages
        </span>
      </div>

      {/* Visual Attack Path Chain */}
      <div className="soc-panel p-6 space-y-6">
        <h2 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono">Interactive Campaign Sequence (Click Node to Inspect)</h2>
        <div className="flex flex-col lg:flex-row items-center justify-between gap-3 overflow-x-auto py-2">
          {data.nodes?.map((node: any, idx: number) => (
            <React.Fragment key={node.id}>
              <div
                onClick={() => setSelectedNode(node)}
                className={`p-4 rounded-[8px] border cursor-pointer transition w-full lg:w-48 text-center space-y-2 shrink-0 ${
                  selectedNode?.id === node.id
                    ? 'bg-[#F0E2D3] border-[#A96542] shadow-sm scale-105'
                    : 'bg-[#FFFDF8] border-[#DED3C5] hover:bg-[#F1E9DC]'
                }`}
              >
                <div className="flex items-center justify-between text-[11px] font-mono">
                  <span className="font-semibold text-[#A96542]">{node.type}</span>
                  <span className={`font-semibold ${node.severity === 'CRITICAL' ? 'text-[#DC2626]' : 'text-[#A96542]'}`}>{node.risk_score}</span>
                </div>
                <h3 className="text-xs font-semibold text-[#332A24] truncate">{node.label}</h3>
              </div>

              {idx < data.nodes.length - 1 && (
                <ArrowRight className="w-5 h-5 text-[#A96542] shrink-0 hidden lg:block" />
              )}
            </React.Fragment>
          ))}
        </div>
      </div>

      {/* Selected Node Details */}
      {selectedNode && (
        <div className="soc-panel p-6 space-y-3 text-xs font-sans">
          <div className="flex items-center justify-between border-b border-[#DED3C5] pb-3">
            <h3 className="text-base font-semibold text-[#332A24]">{selectedNode.label}</h3>
            <span className={`px-2.5 py-0.5 rounded text-xs font-mono font-semibold ${
              selectedNode.severity === 'CRITICAL' ? 'bg-[#DC2626]/10 text-[#DC2626] border border-[#DC2626]/20' : 'bg-[#16A34A]/10 text-[#16A34A] border border-[#16A34A]/20'
            }`}>
              {selectedNode.severity} (Risk {selectedNode.risk_score}/100)
            </span>
          </div>
          <p className="text-xs text-[#332A24] leading-relaxed">{selectedNode.details}</p>
        </div>
      )}
    </div>
  );
};
