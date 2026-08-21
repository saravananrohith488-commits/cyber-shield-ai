import React from 'react';
import { Play, ShieldAlert, CheckCircle2, Sliders } from 'lucide-react';

export const Playbooks: React.FC = () => {
  const playbooks = [
    { id: "PB-01", name: "Autonomous Phishing Containment", target: "Critical Phishing URLs (Risk ≥ 90)", status: "AUTOMATED / ACTIVE", actions: ["Isolate payload in sandbox", "Block domain on firewall", "File incident ticket"] },
    { id: "PB-02", name: "CEO Payment BEC Isolation", target: "High Urgency Wire Fraud Emails", status: "AUTOMATED / ACTIVE", actions: ["Flag warning header", "Notify Finance lead", "Escalate to analyst triage"] },
    { id: "PB-03", name: "Quishing & QR Scams Quarantine", target: "Malicious QR Code Payloads", status: "AUTOMATED / ACTIVE", actions: ["Neutralize decoded link", "Add target to Threat Intel"] }
  ];

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      <div className="border-b border-[#DED3C5] pb-4">
        <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
          <Sliders className="w-6 h-6 text-[#A96542]" />
          Automated Defensive Playbooks & Response Workflows
        </h1>
        <p className="text-xs text-[#75675A] mt-1">Pre-Configured Response Routines & Simulated Execution Controls</p>
      </div>

      <div className="grid grid-cols-1 gap-4 font-sans text-xs">
        {playbooks.map((pb) => (
          <div key={pb.id} className="soc-panel p-5 space-y-3">
            <div className="flex items-center justify-between">
              <div>
                <span className="font-mono font-semibold text-[#A96542] text-xs block">{pb.id}</span>
                <h2 className="text-base font-semibold text-[#332A24]">{pb.name}</h2>
                <p className="text-xs text-[#75675A]">Target: {pb.target}</p>
              </div>
              <span className="px-3 py-1 bg-[#F0F7EE] text-[#16A34A] border border-[#CDE5C7] rounded text-xs font-mono font-semibold">
                {pb.status}
              </span>
            </div>
            <div className="pt-3 border-t border-[#DED3C5]">
              <span className="text-xs text-[#75675A] font-medium block mb-1">Configured Response Sequence:</span>
              <div className="flex items-center gap-2 flex-wrap">
                {pb.actions.map((act, idx) => (
                  <span key={idx} className="px-2.5 py-1 bg-[#F1E9DC] text-[#332A24] rounded border border-[#DED3C5] text-[11px] font-mono">
                    {idx + 1}. {act}
                  </span>
                ))}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
