import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { incidentService } from '../services/api';
import { Incident } from '../types';
import { SeverityBadge } from '../components/SeverityBadge';
import { TimelineView } from '../components/TimelineView';
import { ArrowLeft, CheckCircle2, XCircle, AlertTriangle, RefreshCw } from 'lucide-react';

export const IncidentDetails: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [incident, setIncident] = useState<Incident | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [actionLoading, setActionLoading] = useState(false);

  useEffect(() => {
    if (id) fetchIncident(id);
  }, [id]);

  const fetchIncident = async (incId: string) => {
    setLoading(true);
    setError('');
    try {
      const data = await incidentService.getIncidentById(incId);
      setIncident(data);
    } catch (err: any) {
      console.error('Failed to load incident details', err);
      setError(err.response?.data?.detail || 'Incident record not found or server is unreachable.');
    } finally {
      setLoading(false);
    }
  };

  const handleTriage = async (feedback: 'TRUE_POSITIVE' | 'FALSE_POSITIVE', newStatus: string) => {
    if (!incident) return;
    setActionLoading(true);
    try {
      const updated = await incidentService.updateIncident(incident.id, {
        analyst_feedback: feedback,
        status: newStatus,
        resolution_notes: `Triaged as ${feedback} by Analyst.`
      });
      setIncident(updated);
    } catch (err: any) {
      console.error('Triage update failed', err);
    } finally {
      setActionLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full text-[#75675A] font-sans text-xs bg-[#F8F3E8] p-8">
        Loading Incident Record Details...
      </div>
    );
  }

  if (error || !incident) {
    return (
      <div className="p-8 text-center space-y-4 max-w-lg mx-auto font-sans bg-[#F8F3E8] min-h-screen">
        <div className="p-4 bg-[#DC2626]/10 border border-[#DC2626]/30 rounded-[8px] text-[#DC2626] text-xs space-y-2">
          <AlertTriangle className="w-8 h-8 text-[#DC2626] mx-auto" />
          <p className="font-semibold text-sm">Unable to Load Incident</p>
          <p>{error || 'Incident details could not be retrieved.'}</p>
        </div>
        <div className="flex items-center justify-center gap-3">
          <Link to="/incidents" className="px-4 py-2 bg-[#F1E9DC] hover:bg-[#F1E5D7] border border-[#DED3C5] text-[#332A24] rounded-[6px] text-xs font-semibold">
            Back to Incidents List
          </Link>
          <button onClick={() => id && fetchIncident(id)} className="px-4 py-2 bg-[#A96542] hover:bg-[#8B5234] text-white rounded-[6px] text-xs font-semibold flex items-center gap-1.5">
            <RefreshCw className="w-3.5 h-3.5" /> Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Header */}
      <div className="flex items-center justify-between border-b border-[#DED3C5] pb-4">
        <div className="flex items-center gap-3">
          <Link to="/incidents" className="p-2 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#75675A] hover:text-[#332A24]">
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div>
            <div className="flex items-center gap-2">
              <span className="text-xl font-semibold text-[#332A24] font-mono">{incident.incident_number}</span>
              <SeverityBadge severity={incident.severity} />
              <span className="px-2 py-0.5 bg-[#F1E9DC] text-[#75675A] border border-[#DED3C5] rounded text-xs font-mono">{incident.status}</span>
            </div>
            <h1 className="text-sm font-semibold text-[#332A24] mt-1">{incident.title}</h1>
          </div>
        </div>

        {/* Triage Actions */}
        <div className="flex items-center gap-2">
          <button
            onClick={() => handleTriage('TRUE_POSITIVE', 'RESOLVED')}
            disabled={actionLoading}
            className="px-3.5 py-1.5 bg-[#F0F7EE] hover:bg-[#E2F0DD] border border-[#CDE5C7] text-[#16A34A] rounded-[6px] text-xs font-semibold flex items-center gap-1.5 shadow-sm"
          >
            <CheckCircle2 className="w-4 h-4 text-[#16A34A]" /> Confirm True Positive & Resolve
          </button>
          <button
            onClick={() => handleTriage('FALSE_POSITIVE', 'FALSE_POSITIVE')}
            disabled={actionLoading}
            className="px-3.5 py-1.5 bg-[#F1E9DC] hover:bg-[#F1E5D7] border border-[#DED3C5] text-[#332A24] rounded-[6px] text-xs font-semibold flex items-center gap-1.5"
          >
            <XCircle className="w-4 h-4 text-[#75675A]" /> Mark False Positive
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 text-xs font-sans">
        {/* Incident Summary */}
        <div className="soc-panel p-5 space-y-4">
          <h2 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono">Incident Overview</h2>
          <div className="space-y-3">
            <div>
              <span className="text-[#75675A] block">Risk Score:</span>
              <span className="text-xl font-semibold text-[#DC2626] font-mono">{incident.risk_score} / 100</span>
            </div>
            <div>
              <span className="text-[#75675A] block">Classification:</span>
              <span className="text-[#332A24] font-semibold">{incident.classification}</span>
            </div>
            <div>
              <span className="text-[#75675A] block">Attack Vector:</span>
              <span className="text-[#332A24] font-medium">{incident.source_type}</span>
            </div>
            <div>
              <span className="text-[#75675A] block">Submitted At:</span>
              <span className="text-[#75675A] font-mono">{new Date(incident.created_at).toLocaleString()}</span>
            </div>
            {incident.analyst_feedback && (
              <div className="pt-3 border-t border-[#DED3C5]">
                <span className="text-[#75675A] block">Analyst Feedback:</span>
                <span className="text-[#A96542] font-semibold">{incident.analyst_feedback}</span>
              </div>
            )}
          </div>
        </div>

        {/* Timeline & Indicators */}
        <div className="lg:col-span-2 space-y-6">
          {/* Timeline */}
          <div className="soc-panel p-5 space-y-4">
            <h2 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono">Autonomous Response Timeline</h2>
            <TimelineView events={incident.events || []} />
          </div>

          {/* Indicators */}
          <div className="soc-panel p-5 space-y-3">
            <h2 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono">Extracted Indicators</h2>
            {(!incident.indicators || incident.indicators.length === 0) ? (
              <p className="text-[#75675A]">No explicit indicators registered for this incident.</p>
            ) : (
              <div className="space-y-2">
                {incident.indicators.map((ind, idx) => (
                  <div key={idx} className="p-2.5 bg-[#F1E9DC] border border-[#DED3C5] rounded flex items-center justify-between">
                    <div>
                      <span className="px-2 py-0.5 bg-[#FFFDF8] text-[#A96542] border border-[#DED3C5] rounded text-[11px] font-mono font-semibold mr-2">{ind.indicator_type}</span>
                      <span className="text-[#332A24] font-mono">{ind.indicator_value}</span>
                    </div>
                    <span className="text-[#75675A] text-[11px] font-mono">Weight: +{ind.risk_weight}</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
