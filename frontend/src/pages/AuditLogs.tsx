import React, { useEffect, useState } from 'react';
import { auditService } from '../services/api';
import { AuditLog } from '../types';
import { FileText, Search } from 'lucide-react';

export const AuditLogs: React.FC = () => {
  const [logs, setLogs] = useState<AuditLog[]>([]);
  const [loading, setLoading] = useState(true);
  const [filterAction, setFilterAction] = useState('');

  useEffect(() => {
    fetchLogs();
  }, []);

  const fetchLogs = async () => {
    setLoading(true);
    try {
      const data = await auditService.getLogs();
      setLogs(data);
    } catch (err) {
      console.error('Failed to load audit logs', err);
    } finally {
      setLoading(false);
    }
  };

  const filteredLogs = logs.filter(l => 
    !filterAction || l.action.toLowerCase().includes(filterAction.toLowerCase()) || l.user_email.toLowerCase().includes(filterAction.toLowerCase())
  );

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Page Header */}
      <div className="border-b border-[#DED3C5] pb-4 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
            <FileText className="w-5 h-5 text-[#A96542]" />
            Security Audit Trail
          </h1>
          <p className="text-xs text-[#75675A] mt-1">Comprehensive Event Logging & System Access History</p>
        </div>

        <div className="relative text-xs font-sans">
          <Search className="w-4 h-4 text-[#75675A] absolute left-3 top-2.5" />
          <input
            type="text"
            value={filterAction}
            onChange={(e) => setFilterAction(e.target.value)}
            placeholder="Filter by action or user email..."
            className="pl-9 pr-3 py-1.5 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-[#332A24] placeholder-[#75675A] focus:outline-none focus:border-[#A96542]"
          />
        </div>
      </div>

      <div className="soc-panel overflow-hidden text-xs font-sans">
        <div className="overflow-x-auto">
          <table className="w-full text-left">
            <thead className="bg-[#F1E9DC] text-[#332A24] font-semibold border-b border-[#DED3C5]">
              <tr>
                <th className="px-4 py-3 font-mono">Timestamp</th>
                <th className="px-4 py-3">User Email</th>
                <th className="px-4 py-3">Role</th>
                <th className="px-4 py-3">Action</th>
                <th className="px-4 py-3">Resource Target</th>
                <th className="px-4 py-3">Details</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#DED3C5]">
              {filteredLogs.length === 0 ? (
                <tr>
                  <td colSpan={6} className="px-4 py-8 text-center text-[#75675A]">
                    No audit log records match the search filter.
                  </td>
                </tr>
              ) : (
                filteredLogs.map((log) => (
                  <tr key={log.id} className="hover:bg-[#F1E5D7] transition">
                    <td className="px-4 py-3 text-[#75675A] font-mono">{new Date(log.created_at).toLocaleString()}</td>
                    <td className="px-4 py-3 font-medium text-[#332A24]">{log.user_email}</td>
                    <td className="px-4 py-3"><span className="px-2 py-0.5 bg-[#F1E9DC] text-[#A96542] rounded text-[11px] font-mono">{log.user_role}</span></td>
                    <td className="px-4 py-3 font-semibold text-[#EA580C]">{log.action}</td>
                    <td className="px-4 py-3 text-[#332A24]">{log.resource}</td>
                    <td className="px-4 py-3 text-[#75675A] text-[11px]">{log.details}</td>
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
