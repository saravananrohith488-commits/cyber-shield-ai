import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { policyService } from '../services/api';
import { ResponsePolicy } from '../types';
import { ShieldCheck, Plus, ToggleLeft, ToggleRight, ShieldAlert } from 'lucide-react';

export const Policies: React.FC = () => {
  const { isAnalyst, isAdmin, user } = useAuth();
  const [policies, setPolicies] = useState<ResponsePolicy[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchPolicies();
  }, []);

  const fetchPolicies = async () => {
    setLoading(true);
    try {
      const data = await policyService.getPolicies();
      setPolicies(data);
    } catch (err: any) {
      console.error('Failed to load policies', err);
      setError('Could not connect to backend server. Make sure uvicorn backend is running.');
    } finally {
      setLoading(false);
    }
  };

  const handleToggle = async (policyId: string) => {
    if (!isAnalyst) {
      alert('You do not have permission to modify response policies. Only Security Analysts (Dhakshatha) and Admins (Nithin) can toggle policies.');
      return;
    }
    try {
      const updated = await policyService.togglePolicy(policyId);
      setPolicies(policies.map(p => p.id === policyId ? updated : p));
    } catch (err: any) {
      alert(err.response?.data?.detail || 'Failed to toggle policy state.');
    }
  };

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Page Header */}
      <div className="border-b border-[#DED3C5] pb-4 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
            <ShieldCheck className="w-5 h-5 text-[#A96542]" />
            Autonomous Response Policy Rules
          </h1>
          <p className="text-xs text-[#75675A] mt-1">Configure Deterministic Defense Triggers & Automated Containment Actions</p>
        </div>

        {isAnalyst && (
          <button
            onClick={() => alert('Policy creation form: Select Risk Min/Max, Trigger Severities, and Actions.')}
            className="px-3.5 py-1.5 bg-[#A96542] hover:bg-[#8B5234] text-white font-medium rounded-[6px] text-xs flex items-center gap-2 transition"
          >
            <Plus className="w-4 h-4" /> Add Response Policy Rule
          </button>
        )}
      </div>

      {!isAnalyst && (
        <div className="p-4 bg-[#D97706]/10 border border-[#D97706]/30 rounded-[8px] text-[#332A24] text-xs font-sans flex items-center gap-3">
          <ShieldAlert className="w-5 h-5 shrink-0 text-[#D97706]" />
          <div>
            <p className="font-semibold text-[#332A24]">Restricted Analyst / Admin Panel</p>
            <p className="text-[#75675A]">Logged in as {user?.full_name} ({user?.role}). Only Security Analysts (Dhakshatha) and Admins (Nithin) can modify policy triggers.</p>
          </div>
        </div>
      )}

      {error && (
        <div className="p-4 bg-[#DC2626]/10 border border-[#DC2626]/30 rounded-[8px] text-[#DC2626] text-xs font-sans">
          {error}
        </div>
      )}

      <div className="grid grid-cols-1 gap-4 font-sans text-xs">
        {policies.length === 0 ? (
          <div className="p-8 soc-panel text-center text-[#75675A]">
            No active response policies configured.
          </div>
        ) : (
          policies.map((p) => (
            <div key={p.id} className="soc-panel p-5 space-y-3">
              <div className="flex items-center justify-between">
                <div>
                  <h2 className="text-base font-semibold text-[#332A24]">{p.name}</h2>
                  <p className="text-[#75675A] text-xs mt-0.5">{p.description}</p>
                </div>

                <button
                  onClick={() => handleToggle(p.id)}
                  disabled={!isAnalyst}
                  className={`flex items-center gap-1.5 px-3 py-1 rounded-[6px] text-xs font-medium transition ${
                    p.is_enabled
                      ? 'bg-[#F0F7EE] text-[#16A34A] border border-[#CDE5C7] font-semibold'
                      : 'bg-[#F1E9DC] text-[#75675A] border border-[#DED3C5]'
                  }`}
                >
                  {p.is_enabled ? <ToggleRight className="w-4 h-4 text-[#16A34A]" /> : <ToggleLeft className="w-4 h-4 text-[#75675A]" />}
                  <span>{p.is_enabled ? 'POLICY ACTIVE' : 'DISABLED'}</span>
                </button>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-3 pt-3 border-t border-[#DED3C5] text-xs">
                <div>
                  <span className="text-[#75675A] block">Risk Threshold Range:</span>
                  <span className="text-[#A96542] font-semibold font-mono">{p.min_risk_score} - {p.max_risk_score} / 100 Risk</span>
                </div>
                <div>
                  <span className="text-[#75675A] block">Trigger Severities:</span>
                  <span className="text-[#EA580C] font-semibold">{(p.trigger_severities || []).join(', ')}</span>
                </div>
                <div>
                  <span className="text-[#75675A] block">Executed Actions:</span>
                  <span className="text-[#16A34A] font-semibold">{(p.actions || []).join(', ')}</span>
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
};
