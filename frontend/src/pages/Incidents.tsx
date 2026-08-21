import React, { useEffect, useState } from 'react';
import { incidentService } from '../services/api';
import { Incident } from '../types';
import { ShieldAlert, Search, RefreshCw, X } from 'lucide-react';
import { Link, useLocation } from 'react-router-dom';

export const Incidents: React.FC = () => {
  const location = useLocation();
  const [incidents, setIncidents] = useState<Incident[]>([]);
  const [filteredIncidents, setFilteredIncidents] = useState<Incident[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [selectedSeverity, setSelectedSeverity] = useState<string>('ALL');
  const [selectedSource, setSelectedSource] = useState<string>('ALL');

  useEffect(() => {
    const params = new URLSearchParams(location.search);
    const q = params.get('query');
    if (q) {
      setSearch(q);
    }
    fetchIncidents();
  }, [location.search]);

  const fetchIncidents = async () => {
    setLoading(true);
    try {
      const data = await incidentService.getIncidents();
      setIncidents(data);
      setFilteredIncidents(data);
    } catch (err) {
      console.error('Failed to load incidents', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    let result = [...incidents];

    if (search.trim()) {
      const query = search.toLowerCase();
      result = result.filter(
        inc =>
          inc.incident_number.toLowerCase().includes(query) ||
          inc.title.toLowerCase().includes(query) ||
          (inc.description && inc.description.toLowerCase().includes(query)) ||
          inc.source_type.toLowerCase().includes(query)
      );
    }

    if (selectedSeverity !== 'ALL') {
      result = result.filter(inc => inc.severity === selectedSeverity);
    }

    if (selectedSource !== 'ALL') {
      result = result.filter(inc => inc.source_type === selectedSource);
    }

    setFilteredIncidents(result);
  }, [search, selectedSeverity, selectedSource, incidents]);

  const resetFilters = () => {
    setSearch('');
    setSelectedSeverity('ALL');
    setSelectedSource('ALL');
  };

  const hasActiveFilters = search !== '' || selectedSeverity !== 'ALL' || selectedSource !== 'ALL';

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Header */}
      <div className="border-b border-[#DED3C5] pb-4 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
            <ShieldAlert className="w-5 h-5 text-[#A96542]" />
            Security Incident Directory
          </h1>
          <p className="text-xs text-[#75675A] mt-1">High-density SOC Incident Directory • {filteredIncidents.length} Incidents Listed</p>
        </div>

        <button
          onClick={fetchIncidents}
          className="px-3.5 py-1.5 bg-[#F1E9DC] hover:bg-[#F1E5D7] border border-[#DED3C5] rounded-[6px] text-xs font-semibold text-[#332A24] flex items-center gap-1.5 self-start md:self-auto transition"
        >
          <RefreshCw className={`w-3.5 h-3.5 ${loading ? 'animate-spin' : ''}`} />
          <span>Refresh Feed</span>
        </button>
      </div>

      {/* Filter Panel */}
      <div className="soc-panel p-4 space-y-3 text-xs font-sans">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
          {/* Search */}
          <div className="relative">
            <Search className="w-4 h-4 text-[#75675A] absolute left-3 top-2.5" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search by ID, keyword..."
              className="w-full pl-9 pr-3 py-1.5 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24] placeholder-[#75675A] focus:outline-none focus:border-[#A96542]"
            />
          </div>

          {/* Severity Filter */}
          <div>
            <select
              value={selectedSeverity}
              onChange={(e) => setSelectedSeverity(e.target.value)}
              className="w-full p-1.5 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24] focus:outline-none focus:border-[#A96542]"
            >
              <option value="ALL">All Severities</option>
              <option value="CRITICAL">Critical</option>
              <option value="HIGH">High</option>
              <option value="MEDIUM">Medium</option>
              <option value="LOW">Low</option>
              <option value="INFO">Info / Safe</option>
            </select>
          </div>

          {/* Source Type Filter */}
          <div>
            <select
              value={selectedSource}
              onChange={(e) => setSelectedSource(e.target.value)}
              className="w-full p-1.5 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24] focus:outline-none focus:border-[#A96542]"
            >
              <option value="ALL">All Threat Vectors</option>
              <option value="URL">URL Phishing</option>
              <option value="EMAIL">Email BEC</option>
              <option value="MESSAGE">SMS / Chat</option>
              <option value="QR">QR Code</option>
              <option value="FILE">Attachment</option>
            </select>
          </div>
        </div>

        {/* Active Filter Chips */}
        {hasActiveFilters && (
          <div className="flex items-center gap-2 pt-2 border-t border-[#DED3C5] flex-wrap text-xs">
            <span className="text-[#75675A] font-medium">Active Filters:</span>
            {search && (
              <span className="inline-flex items-center gap-1 px-2 py-0.5 bg-[#F1E9DC] border border-[#DED3C5] rounded text-xs text-[#332A24]">
                Search: "{search}"
                <X className="w-3 h-3 cursor-pointer hover:text-[#DC2626]" onClick={() => setSearch('')} />
              </span>
            )}
            {selectedSeverity !== 'ALL' && (
              <span className="inline-flex items-center gap-1 px-2 py-0.5 bg-[#F1E9DC] border border-[#DED3C5] rounded text-xs text-[#332A24]">
                Severity: {selectedSeverity}
                <X className="w-3 h-3 cursor-pointer hover:text-[#DC2626]" onClick={() => setSelectedSeverity('ALL')} />
              </span>
            )}
            {selectedSource !== 'ALL' && (
              <span className="inline-flex items-center gap-1 px-2 py-0.5 bg-[#F1E9DC] border border-[#DED3C5] rounded text-xs text-[#332A24]">
                Vector: {selectedSource}
                <X className="w-3 h-3 cursor-pointer hover:text-[#DC2626]" onClick={() => setSelectedSource('ALL')} />
              </span>
            )}
            <button
              onClick={resetFilters}
              className="text-xs text-[#A96542] hover:underline ml-auto font-medium"
            >
              Reset All Filters
            </button>
          </div>
        )}
      </div>

      {/* Information-Dense SOC Table */}
      <div className="soc-panel p-5 space-y-4">
        {loading ? (
          <div className="p-8 text-center text-[#75675A] font-sans text-xs">
            Loading Incident Feed...
          </div>
        ) : filteredIncidents.length === 0 ? (
          <div className="p-8 bg-[#FFFDF8] text-center text-[#75675A] font-sans text-xs space-y-2">
            <p>No incidents match the active filter criteria.</p>
            <button onClick={resetFilters} className="text-[#A96542] hover:underline font-medium">Clear all filters</button>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs font-sans">
              <thead>
                <tr className="bg-[#F1E9DC] text-[#332A24] font-semibold border-b border-[#DED3C5]">
                  <th className="py-3 px-3 font-mono">Incident ID</th>
                  <th className="py-3 px-3">Title / Threat Description</th>
                  <th className="py-3 px-3">Severity</th>
                  <th className="py-3 px-3">Vector</th>
                  <th className="py-3 px-3 font-mono">Risk Score</th>
                  <th className="py-3 px-3">Status</th>
                  <th className="py-3 px-3 text-right">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#DED3C5]">
                {filteredIncidents.map((inc) => (
                  <tr key={inc.id} className="hover:bg-[#F1E5D7] transition">
                    <td className="py-3 px-3 font-mono font-semibold text-[#A96542]">{inc.incident_number}</td>
                    <td className="py-3 px-3 font-medium text-[#332A24] max-w-sm truncate">{inc.title}</td>
                    <td className="py-3 px-3">
                      <span className={`px-2 py-0.5 rounded text-[11px] font-semibold ${
                        inc.severity === 'CRITICAL' ? 'bg-[#DC2626]/10 text-[#DC2626] border border-[#DC2626]/20' :
                        inc.severity === 'HIGH' ? 'bg-[#EA580C]/10 text-[#EA580C] border border-[#EA580C]/20' :
                        inc.severity === 'MEDIUM' ? 'bg-[#D97706]/10 text-[#D97706] border border-[#D97706]/20' :
                        'bg-[#16A34A]/10 text-[#16A34A] border border-[#16A34A]/20'
                      }`}>
                        {inc.severity}
                      </span>
                    </td>
                    <td className="py-3 px-3 text-[#75675A] font-medium">{inc.source_type}</td>
                    <td className="py-3 px-3 font-mono font-semibold text-[#DC2626]">{inc.risk_score}/100</td>
                    <td className="py-3 px-3 text-[#75675A]">{inc.status}</td>
                    <td className="py-3 px-3 text-right">
                      <Link to={`/incidents/${inc.id}`} className="px-3 py-1 bg-[#A96542] hover:bg-[#8B5234] text-white rounded-[4px] text-xs font-medium transition">
                        Inspect
                      </Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};
