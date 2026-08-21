import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { settingsService } from '../services/api';
import { Settings as SettingsIcon, Save, ShieldAlert, CheckCircle } from 'lucide-react';

export const Settings: React.FC = () => {
  const { isAdmin, user } = useAuth();
  const [critical, setCritical] = useState(90);
  const [high, setHigh] = useState(70);
  const [medium, setMedium] = useState(50);
  const [autonomousEnabled, setAutonomousEnabled] = useState(true);
  const [quarantineEnabled, setQuarantineEnabled] = useState(true);

  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [success, setSuccess] = useState('');
  const [error, setError] = useState('');

  useEffect(() => {
    fetchSettings();
  }, []);

  const fetchSettings = async () => {
    setLoading(true);
    setError('');
    try {
      const data = await settingsService.getSettings();
      if (data.critical_threshold) setCritical(Number(data.critical_threshold));
      if (data.high_threshold) setHigh(Number(data.high_threshold));
      if (data.medium_threshold) setMedium(Number(data.medium_threshold));
      if (data.autonomous_response_enabled !== undefined) setAutonomousEnabled(data.autonomous_response_enabled === 'true' || data.autonomous_response_enabled === true);
      if (data.simulate_quarantine_enabled !== undefined) setQuarantineEnabled(data.simulate_quarantine_enabled === 'true' || data.simulate_quarantine_enabled === true);
    } catch (err: any) {
      console.error('Failed to load settings', err);
      if (!isAdmin) {
        setError('You do not have permission to view or edit system settings. Only SOC Admins (e.g. Nithin) can manage configuration.');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isAdmin) {
      setError('You do not have permission to modify system settings.');
      return;
    }

    setSuccess('');
    setError('');

    if (critical <= high || high <= medium || medium < 0 || critical > 100) {
      setError('Invalid Thresholds! Every threshold must be between 0 and 100, and Critical must be greater than High, which must be greater than Medium.');
      return;
    }

    setSaving(true);
    try {
      await settingsService.updateSettings({
        critical_threshold: critical,
        high_threshold: high,
        medium_threshold: medium,
        autonomous_response_enabled: autonomousEnabled,
        simulate_quarantine_enabled: quarantineEnabled
      });
      setSuccess('System risk thresholds and autonomous policy switches saved successfully!');
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to update system settings.');
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="p-6 space-y-6 max-w-4xl font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Page Header */}
      <div className="border-b border-[#DED3C5] pb-4">
        <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
          <SettingsIcon className="w-5 h-5 text-[#A96542]" />
          Autonomous Defense & Risk Engine Settings
        </h1>
        <p className="text-xs text-[#75675A] mt-1">Configure AI Risk Thresholds & Global Response Policy Execution</p>
      </div>

      {!isAdmin && (
        <div className="p-4 bg-[#D97706]/10 border border-[#D97706]/30 rounded-[8px] text-[#332A24] text-xs font-sans flex items-center gap-3">
          <ShieldAlert className="w-5 h-5 shrink-0 text-[#D97706]" />
          <div>
            <p className="font-semibold text-[#332A24]">Restricted Admin Panel</p>
            <p className="text-[#75675A]">Logged in as {user?.full_name} ({user?.role}). Only SOC Admin Nithin can update threshold settings.</p>
          </div>
        </div>
      )}

      {error && (
        <div className="p-4 bg-[#DC2626]/10 border border-[#DC2626]/30 rounded-[8px] text-[#DC2626] text-xs font-sans">
          {error}
        </div>
      )}

      {success && (
        <div className="p-4 bg-[#F0F7EE] border border-[#CDE5C7] rounded-[8px] text-[#16A34A] text-xs font-sans flex items-center gap-2 font-semibold">
          <CheckCircle className="w-4 h-4" /> {success}
        </div>
      )}

      <form onSubmit={handleSave} className="soc-panel p-6 space-y-6 text-xs font-sans">
        {/* Risk Thresholds */}
        <div className="space-y-4">
          <h2 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono">AI Risk Score Thresholds (0 - 100)</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-[#DC2626] font-semibold mb-1">Critical Severity Threshold</label>
              <input
                type="number"
                min={0}
                max={100}
                value={critical}
                onChange={(e) => setCritical(Number(e.target.value))}
                disabled={!isAdmin}
                className="w-full p-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24] focus:outline-none focus:border-[#DC2626] disabled:opacity-50 font-mono"
              />
              <span className="text-[11px] text-[#75675A] block mt-1">Triggers automated sandbox quarantine</span>
            </div>

            <div>
              <label className="block text-[#EA580C] font-semibold mb-1">High Severity Threshold</label>
              <input
                type="number"
                min={0}
                max={100}
                value={high}
                onChange={(e) => setHigh(Number(e.target.value))}
                disabled={!isAdmin}
                className="w-full p-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24] focus:outline-none focus:border-[#EA580C] disabled:opacity-50 font-mono"
              />
              <span className="text-[11px] text-[#75675A] block mt-1">Triggers analyst escalation alert</span>
            </div>

            <div>
              <label className="block text-[#D97706] font-semibold mb-1">Medium Severity Threshold</label>
              <input
                type="number"
                min={0}
                max={100}
                value={medium}
                onChange={(e) => setMedium(Number(e.target.value))}
                disabled={!isAdmin}
                className="w-full p-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24] focus:outline-none focus:border-[#D97706] disabled:opacity-50 font-mono"
              />
              <span className="text-[11px] text-[#75675A] block mt-1">Flags content with warning header</span>
            </div>
          </div>
        </div>

        {/* Autonomous Switches */}
        <div className="pt-4 border-t border-[#DED3C5] space-y-4">
          <h2 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono">Autonomous Response Switches</h2>

          <div className="flex items-center justify-between p-3 bg-[#F1E9DC] border border-[#DED3C5] rounded-[6px]">
            <div>
              <p className="font-semibold text-[#332A24]">Enable Autonomous Response Engine</p>
              <p className="text-[11px] text-[#75675A]">Controls whether simulated policy actions & incidents automatically trigger</p>
            </div>
            <input
              type="checkbox"
              checked={autonomousEnabled}
              onChange={(e) => setAutonomousEnabled(e.target.checked)}
              disabled={!isAdmin}
              className="w-4 h-4 accent-[#A96542] disabled:opacity-50"
            />
          </div>

          <div className="flex items-center justify-between p-3 bg-[#F1E9DC] border border-[#DED3C5] rounded-[6px]">
            <div>
              <p className="font-semibold text-[#332A24]">Enable Simulated Sandbox Isolation</p>
              <p className="text-[11px] text-[#75675A]">Simulates quarantining payloads in SME security buffer</p>
            </div>
            <input
              type="checkbox"
              checked={quarantineEnabled}
              onChange={(e) => setQuarantineEnabled(e.target.checked)}
              disabled={!isAdmin}
              className="w-4 h-4 accent-[#A96542] disabled:opacity-50"
            />
          </div>
        </div>

        {isAdmin && (
          <button
            type="submit"
            disabled={saving}
            className="px-4 py-2 bg-[#A96542] hover:bg-[#8B5234] text-white font-semibold rounded-[6px] transition flex items-center gap-2"
          >
            <Save className="w-4 h-4" />
            <span>{saving ? 'Saving Settings...' : 'Save Settings'}</span>
          </button>
        )}
      </form>
    </div>
  );
};
