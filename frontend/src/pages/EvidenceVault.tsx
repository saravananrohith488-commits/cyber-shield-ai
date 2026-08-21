import React from 'react';
import { Lock, FileCode, CheckCircle2 } from 'lucide-react';

export const EvidenceVault: React.FC = () => {
  const evidenceList = [
    { id: "EV-901", incidentId: "INC-2026-8801", type: "URL Payload Log", hash: "a8f9c73d12...49e01", integrity: "VERIFIED", source: "URL Scanner Engine" },
    { id: "EV-902", incidentId: "INC-2026-8802", type: "Email Header Dump (SPF Fail)", hash: "b4e1d90c51...18f3a", integrity: "VERIFIED", source: "Email Analyzer" },
    { id: "EV-903", incidentId: "INC-2026-8803", type: "Double Ext Executable Metadata", hash: "e3b0c44298...852b855", integrity: "VERIFIED", source: "Attachment Scanner" }
  ];

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      <div className="border-b border-[#DED3C5] pb-4">
        <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
          <Lock className="w-6 h-6 text-[#A96542]" />
          Digital Forensic Evidence Vault & Integrity Logs
        </h1>
        <p className="text-xs text-[#75675A] mt-1">Cryptographically Hashed Forensic Artifacts & Audit Proof</p>
      </div>

      <div className="soc-panel overflow-hidden text-xs font-sans">
        <div className="overflow-x-auto">
          <table className="w-full text-left">
            <thead className="bg-[#F1E9DC] text-[#332A24] font-semibold border-b border-[#DED3C5]">
              <tr>
                <th className="px-4 py-3 font-mono">Evidence ID</th>
                <th className="px-4 py-3 font-mono">Incident ID</th>
                <th className="px-4 py-3">Artifact Type</th>
                <th className="px-4 py-3 font-mono">SHA256 Hash</th>
                <th className="px-4 py-3">Source Engine</th>
                <th className="px-4 py-3">Integrity</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#DED3C5]">
              {evidenceList.map((ev) => (
                <tr key={ev.id} className="hover:bg-[#F1E5D7] transition">
                  <td className="px-4 py-3 font-mono font-semibold text-[#A96542]">{ev.id}</td>
                  <td className="px-4 py-3 font-mono text-[#332A24]">{ev.incidentId}</td>
                  <td className="px-4 py-3 font-semibold text-[#332A24]">{ev.type}</td>
                  <td className="px-4 py-3 font-mono text-[#75675A]">{ev.hash}</td>
                  <td className="px-4 py-3 text-[#75675A]">{ev.source}</td>
                  <td className="px-4 py-3">
                    <span className="px-2 py-0.5 bg-[#F0F7EE] text-[#16A34A] border border-[#CDE5C7] rounded text-[11px] font-mono font-semibold">
                      {ev.integrity}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
