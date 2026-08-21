import React, { useEffect, useState } from 'react';
import { reportService } from '../services/api';
import { FileText, ShieldCheck, Printer } from 'lucide-react';

export const Reports: React.FC = () => {
  const [report, setReport] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchReport();
  }, []);

  const fetchReport = async () => {
    try {
      const data = await reportService.getExecutiveSummary();
      setReport(data);
    } catch (err) {
      console.error('Error loading report', err);
    } finally {
      setLoading(false);
    }
  };

  const handlePrint = () => {
    window.print();
  };

  if (loading || !report) return <div className="p-8 text-center text-[#75675A] font-sans text-xs">Generating Executive Report...</div>;

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Page Header */}
      <div className="flex items-center justify-between border-b border-[#DED3C5] pb-4">
        <div>
          <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
            <FileText className="w-5 h-5 text-[#A96542]" />
            Executive SME Security Posture Reports
          </h1>
          <p className="text-xs text-[#75675A] mt-1">Automated Risk Analysis, Incident Statistics & Recommendations</p>
        </div>
        <button
          onClick={handlePrint}
          className="px-3.5 py-1.5 bg-[#A96542] hover:bg-[#8B5234] text-white rounded-[6px] text-xs font-medium flex items-center gap-2 transition"
        >
          <Printer className="w-4 h-4" /> Print / Export PDF
        </button>
      </div>

      <div className="soc-panel p-8 rounded-[8px] space-y-6 max-w-4xl mx-auto">
        <div className="border-b border-[#DED3C5] pb-4 flex items-center justify-between">
          <div>
            <h2 className="text-lg font-semibold text-[#332A24]">{report.report_title}</h2>
            <p className="text-xs text-[#75675A] font-mono">Generated: {new Date(report.generated_at).toLocaleString()}</p>
          </div>
          <span className="px-3 py-1 bg-[#F0F7EE] text-[#16A34A] border border-[#CDE5C7] rounded text-xs font-mono font-semibold">
            CONFIDENTIAL SECURITY REPORT
          </span>
        </div>

        <div className="space-y-2">
          <h3 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono">Executive Summary</h3>
          <p className="text-xs text-[#332A24] leading-relaxed bg-[#F1E9DC] p-4 rounded-[6px] border border-[#DED3C5]">{report.executive_summary}</p>
        </div>

        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-center font-sans">
          <div className="p-3 bg-[#F1E9DC] rounded-[6px] border border-[#DED3C5]">
            <p className="text-xs text-[#75675A] font-medium">Total Analyzed</p>
            <p className="text-xl font-semibold text-[#332A24] mt-1 font-mono">{report.statistics.total_incidents_analyzed}</p>
          </div>
          <div className="p-3 bg-[#F1E9DC] rounded-[6px] border border-[#DED3C5]">
            <p className="text-xs text-[#75675A] font-medium">Critical Threats</p>
            <p className="text-xl font-semibold text-[#DC2626] mt-1 font-mono">{report.statistics.critical_threats}</p>
          </div>
          <div className="p-3 bg-[#F1E9DC] rounded-[6px] border border-[#DED3C5]">
            <p className="text-xs text-[#75675A] font-medium">High Threats</p>
            <p className="text-xl font-semibold text-[#EA580C] mt-1 font-mono">{report.statistics.high_threats}</p>
          </div>
          <div className="p-3 bg-[#F1E9DC] rounded-[6px] border border-[#DED3C5]">
            <p className="text-xs text-[#75675A] font-medium">Containment Rate</p>
            <p className="text-xl font-semibold text-[#16A34A] mt-1 font-mono">{report.statistics.contained_rate_percent}%</p>
          </div>
        </div>

        <div className="space-y-2">
          <h3 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono">Strategic Security Recommendations</h3>
          <ul className="space-y-2 text-xs text-[#332A24]">
            {report.recommendations.map((rec: string, idx: number) => (
              <li key={idx} className="p-3 bg-[#F1E9DC] rounded-[6px] border border-[#DED3C5] flex items-center gap-3">
                <ShieldCheck className="w-4 h-4 text-[#A96542] shrink-0" />
                <span>{rec}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
};
