import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { threatService } from '../services/api';
import { ThreatIndicator, SeverityLevel } from '../types';
import { Database, Plus, Search, ShieldAlert } from 'lucide-react';

export const ThreatIntel: React.FC = () => {
  const { isAnalyst, user } = useAuth();
  const [indicators, setIndicators] = useState<ThreatIndicator[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [error, setError] = useState('');

  const [newValue, setNewValue] = useState('');
  const [newType, setNewType] = useState('DOMAIN');
  const [newSev, setNewSev] = useState<SeverityLevel>('HIGH');
  const [newDesc, setNewDesc] = useState('');
  const [showAddForm, setShowAddForm] = useState(false);

  useEffect(() => {
    fetchThreats();
  }, []);

  const fetchThreats = async () => {
    setLoading(true);
    try {
      const data = await threatService.getIndicators();
      setIndicators(data);
    } catch (err) {
      console.error('Failed to load threat intelligence feed', err);
      setError('Could not connect to backend server.');
    } finally {
      setLoading(false);
    }
  };

  const handleAddIndicator = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isAnalyst) {
      alert('You do not have permission to add threat indicators. Only Security Analysts (Dhakshatha) and Admins (Nithin) can modify threat intelligence.');
      return;
    }
    try {
      const added = await threatService.addIndicator({
        indicator_value: newValue,
        type: newType,
        severity: newSev,
        description: newDesc,
        confidence_score: 90
      });
      setIndicators([added, ...indicators]);
      setNewValue('');
      setNewDesc('');
      setShowAddForm(false);
    } catch (err: any) {
      alert(err.response?.data?.detail || 'Failed to register threat indicator.');
    }
  };

  const filtered = indicators.filter(i => 
    !search || i.indicator_value.toLowerCase().includes(search.toLowerCase()) || i.description?.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Page Header */}
      <div className="border-b border-[#DED3C5] pb-4 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
            <Database className="w-5 h-5 text-[#A96542]" />
            Threat Intelligence Feed & Database
          </h1>
          <p className="text-xs text-[#75675A] mt-1">Known Malicious Domains, IPs, Email Accounts, and File Hashes</p>
        </div>

        {isAnalyst && (
          <button
            onClick={() => setShowAddForm(!showAddForm)}
            className="px-3.5 py-1.5 bg-[#A96542] hover:bg-[#8B5234] text-white font-medium rounded-[6px] text-xs flex items-center gap-2 transition"
          >
            <Plus className="w-4 h-4" /> {showAddForm ? 'Cancel Registration' : 'Register New Indicator'}
          </button>
        )}
      </div>

      {!isAnalyst && (
        <div className="p-4 bg-[#D97706]/10 border border-[#D97706]/30 rounded-[8px] text-[#332A24] text-xs font-sans flex items-center gap-3">
          <ShieldAlert className="w-5 h-5 shrink-0 text-[#D97706]" />
          <div>
            <p className="font-semibold text-[#332A24]">Restricted Analyst / Admin Panel</p>
            <p className="text-[#75675A]">Logged in as {user?.full_name} ({user?.role}). Only Security Analysts (Dhakshatha) and Admins (Nithin) can register threat indicators.</p>
          </div>
        </div>
      )}

      {showAddForm && isAnalyst && (
        <form onSubmit={handleAddIndicator} className="p-5 soc-panel space-y-4 text-xs font-sans">
          <h2 className="font-semibold text-[#332A24] text-sm border-b border-[#DED3C5] pb-2">Register New Threat Indicator</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-[#75675A] mb-1 font-medium">Indicator Type</label>
              <select value={newType} onChange={e => setNewType(e.target.value)} className="w-full p-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24]">
                <option value="DOMAIN">DOMAIN</option>
                <option value="IP">IP</option>
                <option value="EMAIL">EMAIL</option>
                <option value="HASH">HASH</option>
                <option value="URL">URL</option>
              </select>
            </div>

            <div>
              <label className="block text-[#75675A] mb-1 font-medium">Clean Indicator Value</label>
              <input
                type="text"
                value={newValue}
                onChange={e => setNewValue(e.target.value)}
                placeholder="e.g. micr0soft-login-verify.com"
                required
                className="w-full p-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24] font-mono"
              />
            </div>

            <div>
              <label className="block text-[#75675A] mb-1 font-medium">Severity Rating</label>
              <select value={newSev} onChange={e => setNewSev(e.target.value as SeverityLevel)} className="w-full p-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24]">
                <option value="CRITICAL">CRITICAL</option>
                <option value="HIGH">HIGH</option>
                <option value="MEDIUM">MEDIUM</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-[#75675A] mb-1 font-medium">Threat Description / Context</label>
            <input
              type="text"
              value={newDesc}
              onChange={e => setNewDesc(e.target.value)}
              placeholder="e.g. Active credential harvesting domain targeting M365 users"
              className="w-full p-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24]"
            />
          </div>

          <button type="submit" className="px-4 py-2 bg-[#16A34A] hover:bg-[#15803D] text-white font-semibold rounded-[6px]">
            Save Indicator to Threat Database
          </button>
        </form>
      )}

      {/* Filter */}
      <div className="relative text-xs font-sans">
        <Search className="w-4 h-4 text-[#75675A] absolute left-3 top-2.5" />
        <input
          type="text"
          value={search}
          onChange={e => setSearch(e.target.value)}
          placeholder="Search indicators by domain, IP, hash, or description..."
          className="w-full pl-9 pr-3 py-1.5 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24] placeholder-[#75675A] focus:outline-none focus:border-[#A96542]"
        />
      </div>

      {/* Table */}
      <div className="soc-panel overflow-hidden text-xs font-sans">
        <div className="overflow-x-auto">
          <table className="w-full text-left">
            <thead className="bg-[#F1E9DC] text-[#332A24] font-semibold border-b border-[#DED3C5]">
              <tr>
                <th className="px-4 py-3 font-mono">Type</th>
                <th className="px-4 py-3 font-mono">Clean Indicator Value</th>
                <th className="px-4 py-3">Severity</th>
                <th className="px-4 py-3 font-mono">Confidence</th>
                <th className="px-4 py-3">Source</th>
                <th className="px-4 py-3">Context / Description</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#DED3C5]">
              {filtered.length === 0 ? (
                <tr>
                  <td colSpan={6} className="px-4 py-8 text-center text-[#75675A]">
                    No threat indicators found in feed.
                  </td>
                </tr>
              ) : (
                filtered.map((ind) => (
                  <tr key={ind.id} className="hover:bg-[#F1E5D7] transition">
                    <td className="px-4 py-3"><span className="px-2 py-0.5 bg-[#F1E9DC] text-[#A96542] rounded text-[11px] font-mono font-semibold">{ind.type}</span></td>
                    <td className="px-4 py-3 font-mono font-semibold text-[#332A24]">{ind.indicator_value}</td>
                    <td className="px-4 py-3"><span className={`font-semibold ${ind.severity === 'CRITICAL' ? 'text-[#DC2626]' : 'text-[#EA580C]'}`}>{ind.severity}</span></td>
                    <td className="px-4 py-3 font-mono font-semibold text-[#16A34A]">{ind.confidence_score}%</td>
                    <td className="px-4 py-3 text-[#75675A]">{ind.source}</td>
                    <td className="px-4 py-3 text-[#332A24]">{ind.description}</td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
