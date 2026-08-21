import React, { useEffect, useState } from 'react';
import { assetService } from '../services/api';
import { HardDrive, Plus, ShieldCheck, AlertTriangle } from 'lucide-react';

export const AssetInventory: React.FC = () => {
  const [assets, setAssets] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    assetService.getAssets()
      .then(res => setAssets(res))
      .catch(err => console.error('Failed to load assets', err))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      <div className="border-b border-[#DED3C5] pb-4 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
            <HardDrive className="w-6 h-6 text-[#A96542]" />
            Organization Asset Inventory & Exposure Surface
          </h1>
          <p className="text-xs text-[#75675A] mt-1">Domains, Cloud Gateways, Public IPs, and Email Systems</p>
        </div>
        <button
          onClick={() => alert('Add Asset Form')}
          className="px-3.5 py-1.5 bg-[#A96542] hover:bg-[#8B5234] text-white font-medium rounded-[6px] text-xs flex items-center gap-2"
        >
          <Plus className="w-4 h-4" /> Register New Asset
        </button>
      </div>

      <div className="soc-panel overflow-hidden text-xs font-sans">
        <div className="overflow-x-auto">
          <table className="w-full text-left">
            <thead className="bg-[#F1E9DC] text-[#332A24] font-semibold border-b border-[#DED3C5]">
              <tr>
                <th className="px-4 py-3 font-mono">Asset ID</th>
                <th className="px-4 py-3">Asset Name</th>
                <th className="px-4 py-3">Type</th>
                <th className="px-4 py-3">Owner / Team</th>
                <th className="px-4 py-3 font-mono">Risk Score</th>
                <th className="px-4 py-3">Status</th>
                <th className="px-4 py-3">Last Scanned</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#DED3C5]">
              {assets.map((ast) => (
                <tr key={ast.id} className="hover:bg-[#F1E5D7] transition">
                  <td className="px-4 py-3 font-mono font-semibold text-[#A96542]">{ast.id}</td>
                  <td className="px-4 py-3 font-semibold text-[#332A24]">{ast.name}</td>
                  <td className="px-4 py-3"><span className="px-2 py-0.5 bg-[#F1E9DC] text-[#A96542] rounded text-[11px] font-mono font-semibold">{ast.asset_type}</span></td>
                  <td className="px-4 py-3 text-[#75675A]">{ast.owner}</td>
                  <td className="px-4 py-3 font-mono font-semibold text-[#DC2626]">{ast.risk_score}/100</td>
                  <td className="px-4 py-3">
                    <span className={`px-2 py-0.5 rounded text-[11px] font-semibold ${ast.status === 'SECURE' ? 'bg-[#16A34A]/10 text-[#16A34A] border border-[#16A34A]/20' : 'bg-[#EA580C]/10 text-[#EA580C] border border-[#EA580C]/20'}`}>
                      {ast.status}
                    </span>
                  </td>
                  <td className="px-4 py-3 text-[#75675A] font-mono">{ast.last_scanned}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
