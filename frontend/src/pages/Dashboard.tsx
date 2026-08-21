import React, { useEffect, useState } from 'react';
import { dashboardService } from '../services/api';
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { Link } from 'react-router-dom';

export const Dashboard: React.FC = () => {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const res = await dashboardService.getSummary();
      setData(res);
    } catch (err) {
      console.error('Failed to load dashboard data', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="p-8 text-center text-[#75675A] font-sans text-sm animate-pulse bg-[#F8F3E8] min-h-screen">
        Loading Security Operations Dashboard...
      </div>
    );
  }

  // Semantic security colors
  const SEVERITY_COLORS = ['#DC2626', '#EA580C', '#D97706', '#A16207', '#16A34A'];

  return (
    <div className="p-6 space-y-6 font-sans text-[#332A24] bg-[#F8F3E8] min-h-screen">
      {/* Page Heading */}
      <div className="border-b border-[#DED3C5] pb-4 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight">Security Operations Overview</h1>
          <p className="text-xs text-[#75675A] mt-1">Real-time threat monitoring and incident response telemetry</p>
        </div>
        <div className="text-xs text-[#75675A]">
          Status: <span className="font-semibold text-[#16A34A]">Autonomous Defense Active</span>
        </div>
      </div>

      {/* Simple KPI Section (4 Columns) */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {/* KPI 1 */}
        <div className="soc-panel p-4 space-y-1">
          <span className="text-xs font-semibold text-[#75675A] uppercase tracking-wider block">Total Scans</span>
          <span className="text-2xl font-semibold text-[#332A24] block">{data?.metrics?.total_scans || 0}</span>
          <span className="text-xs text-[#75675A] block">Last 24 hours</span>
        </div>

        {/* KPI 2 */}
        <div className="soc-panel p-4 space-y-1 border-l-4 border-l-[#DC2626]">
          <span className="text-xs font-semibold text-[#75675A] uppercase tracking-wider block">High / Critical</span>
          <span className="text-2xl font-semibold text-[#DC2626] block">{data?.metrics?.critical_threats || 0}</span>
          <span className="text-xs text-[#DC2626] font-medium block">Requires attention</span>
        </div>

        {/* KPI 3 */}
        <div className="soc-panel p-4 space-y-1">
          <span className="text-xs font-semibold text-[#75675A] uppercase tracking-wider block">Active Policies</span>
          <span className="text-2xl font-semibold text-[#332A24] block">{data?.metrics?.active_policies || 0}</span>
          <span className="text-xs text-[#75675A] block">Currently enforced</span>
        </div>

        {/* KPI 4 */}
        <div className="soc-panel p-4 space-y-1">
          <span className="text-xs font-semibold text-[#75675A] uppercase tracking-wider block">Threat Feed</span>
          <span className="text-2xl font-semibold text-[#332A24] block">{data?.metrics?.threat_indicators || 0}</span>
          <span className="text-xs text-[#16A34A] font-medium block">New indicators</span>
        </div>
      </div>

      {/* Unified Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* 7-Day Threat Volatility Trend */}
        <div className="lg:col-span-2 soc-panel p-5 space-y-3">
          <div className="flex items-center justify-between border-b border-[#DED3C5] pb-3">
            <h2 className="text-base font-semibold text-[#332A24]">7-Day Threat Trend</h2>
            <span className="text-xs text-[#75675A]">Volume per day</span>
          </div>
          <div className="h-60">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={data?.trend_7d || []} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                <defs>
                  <linearGradient id="socGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#A96542" stopOpacity={0.4}/>
                    <stop offset="95%" stopColor="#F1E9DC" stopOpacity={0.05}/>
                  </linearGradient>
                </defs>
                <XAxis dataKey="day" stroke="#75675A" fontSize={11} tickLine={false} />
                <YAxis stroke="#75675A" fontSize={11} tickLine={false} />
                <Tooltip contentStyle={{ backgroundColor: '#FFFDF8', borderColor: '#DED3C5', fontSize: '12px', color: '#332A24' }} />
                <Area type="monotone" dataKey="threats" stroke="#A96542" strokeWidth={2} fillOpacity={1} fill="url(#socGrad)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Severity Breakdown Donut Chart */}
        <div className="soc-panel p-5 space-y-3 flex flex-col justify-between">
          <div className="flex items-center justify-between border-b border-[#DED3C5] pb-3">
            <h2 className="text-base font-semibold text-[#332A24]">Severity Breakdown</h2>
            <span className="text-xs text-[#75675A]">Active alerts</span>
          </div>
          <div className="h-44">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={data?.severity_distribution || []}
                  cx="50%"
                  cy="50%"
                  innerRadius={45}
                  outerRadius={65}
                  paddingAngle={4}
                  dataKey="count"
                  nameKey="severity"
                >
                  {(data?.severity_distribution || []).map((entry: any, index: number) => (
                    <Cell key={`cell-${index}`} fill={SEVERITY_COLORS[index % SEVERITY_COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: '#FFFDF8', borderColor: '#DED3C5', fontSize: '12px', color: '#332A24' }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
          <div className="grid grid-cols-2 gap-2 text-xs text-[#75675A] border-t border-[#DED3C5] pt-3 font-sans">
            {(data?.severity_distribution || []).map((s: any, idx: number) => (
              <div key={idx} className="flex items-center gap-2">
                <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: SEVERITY_COLORS[idx % SEVERITY_COLORS.length] }}></span>
                <span>{s.severity}: <strong className="text-[#332A24]">{s.count}</strong></span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Information-Dense Recent Incidents Table */}
      <div className="soc-panel p-5 space-y-4">
        <div className="flex items-center justify-between border-b border-[#DED3C5] pb-3">
          <h2 className="text-base font-semibold text-[#332A24]">Recent Incident Triage Feed</h2>
          <Link to="/incidents" className="text-xs text-[#A96542] hover:underline font-medium">
            View All Incidents →
          </Link>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs font-sans">
            <thead>
              <tr className="bg-[#F1E9DC] text-[#332A24] font-semibold border-b border-[#DED3C5]">
                <th className="py-2.5 px-3 font-mono">Incident ID</th>
                <th className="py-2.5 px-3">Title / Payload</th>
                <th className="py-2.5 px-3">Severity</th>
                <th className="py-2.5 px-3">Vector</th>
                <th className="py-2.5 px-3 font-mono">Risk Score</th>
                <th className="py-2.5 px-3">Status</th>
                <th className="py-2.5 px-3 text-right">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#DED3C5]">
              {(data?.recent_incidents || []).map((inc: any) => (
                <tr key={inc.id} className="hover:bg-[#F1E5D7] transition">
                  <td className="py-2.5 px-3 font-mono font-semibold text-[#A96542]">{inc.incident_number}</td>
                  <td className="py-2.5 px-3 font-medium text-[#332A24] max-w-xs truncate">{inc.title}</td>
                  <td className="py-2.5 px-3">
                    <span className={`px-2 py-0.5 rounded text-[11px] font-semibold ${
                      inc.severity === 'CRITICAL' ? 'bg-[#DC2626]/10 text-[#DC2626] border border-[#DC2626]/20' :
                      inc.severity === 'HIGH' ? 'bg-[#EA580C]/10 text-[#EA580C] border border-[#EA580C]/20' :
                      inc.severity === 'MEDIUM' ? 'bg-[#D97706]/10 text-[#D97706] border border-[#D97706]/20' :
                      'bg-[#16A34A]/10 text-[#16A34A] border border-[#16A34A]/20'
                    }`}>
                      {inc.severity}
                    </span>
                  </td>
                  <td className="py-2.5 px-3 text-[#75675A] font-medium">{inc.source_type}</td>
                  <td className="py-2.5 px-3 font-mono font-semibold text-[#DC2626]">{inc.risk_score}/100</td>
                  <td className="py-2.5 px-3 text-[#75675A]">{inc.status}</td>
                  <td className="py-2.5 px-3 text-right">
                    <Link to={`/incidents/${inc.id}`} className="px-2.5 py-1 bg-[#A96542] hover:bg-[#8B5234] text-white rounded-[4px] text-xs font-medium transition">
                      Inspect
                    </Link>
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
