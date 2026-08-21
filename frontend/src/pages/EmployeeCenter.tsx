import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { incidentService, awarenessService } from '../services/api';
import { Shield, Award, CheckCircle, ArrowRight, UserCheck } from 'lucide-react';
import { Link } from 'react-router-dom';

export const EmployeeCenter: React.FC = () => {
  const { user } = useAuth();
  const [userIncidents, setUserIncidents] = useState<any[]>([]);
  const [courses, setCourses] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchUserData();
  }, [user]);

  const fetchUserData = async () => {
    setLoading(true);
    try {
      const [incData, crsData] = await Promise.all([
        incidentService.getIncidents(),
        awarenessService.getCourses()
      ]);
      
      // Filter incidents submitted by this user, or show organization employee-submitted threats
      const myIncidents = incData.filter((inc: any) => 
        inc.submitted_by_id === user?.id || 
        inc.description?.toLowerCase().includes(user?.full_name?.toLowerCase() || '') ||
        inc.events?.some((e: any) => e.actor_name?.toLowerCase().includes(user?.full_name?.toLowerCase() || ''))
      );
      
      setUserIncidents(myIncidents.length > 0 ? myIncidents : incData.slice(0, 5));
      setCourses(crsData);
    } catch (err) {
      console.error('Failed to load employee center data', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#3F3328]">
      <div className="border-b border-[#E2D5C3] pb-4">
        <h1 className="text-xl font-extrabold text-[#3F3328] tracking-tight flex items-center gap-2">
          <UserCheck className="w-5 h-5 text-[#B47A52]" />
          Employee Self-Service Security Hub
        </h1>
        <p className="text-xs text-[#8B7968] font-mono mt-0.5">Welcome, {user?.full_name} ({user?.department}) — Track Submissions & Security Rating</p>
      </div>

      {/* User Dynamic Security Rating Card */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 font-mono">
        <div className="bg-[#FBF7EF] border border-[#E2D5C3] p-5 rounded-xl flex items-center gap-4 shadow-sm">
          <div className="w-12 h-12 rounded-xl bg-[#B47A52]/10 border border-[#B47A52]/30 flex items-center justify-center text-[#B47A52] font-bold">
            <Award className="w-6 h-6" />
          </div>
          <div>
            <span className="text-[11px] text-[#8B7968] uppercase tracking-wider block font-semibold">Security Rating</span>
            <span className="text-2xl font-extrabold text-[#3F3328]">
              {courses.length > 0 ? 'A+ Cyber Champion' : 'B Standard Shield'}
            </span>
          </div>
        </div>

        <div className="bg-[#FBF7EF] border border-[#E2D5C3] p-5 rounded-xl flex items-center gap-4 shadow-sm">
          <div className="w-12 h-12 rounded-xl bg-[#16A34A]/10 border border-[#16A34A]/30 flex items-center justify-center text-[#16A34A] font-bold">
            <Shield className="w-6 h-6" />
          </div>
          <div>
            <span className="text-[11px] text-[#8B7968] uppercase tracking-wider block font-semibold">Threats Submitted</span>
            <span className="text-2xl font-extrabold text-[#16A34A]">{userIncidents.length} Reported</span>
          </div>
        </div>

        <div className="bg-[#FBF7EF] border border-[#E2D5C3] p-5 rounded-xl flex items-center gap-4 shadow-sm">
          <div className="w-12 h-12 rounded-xl bg-[#D97706]/10 border border-[#D97706]/30 flex items-center justify-center text-[#D97706] font-bold">
            <CheckCircle className="w-6 h-6" />
          </div>
          <div>
            <span className="text-[11px] text-[#8B7968] uppercase tracking-wider block font-semibold">Training Modules</span>
            <span className="text-2xl font-extrabold text-[#D97706]">{courses.length} Available</span>
          </div>
        </div>
      </div>

      {/* Quick Submission Shortcut Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 text-xs font-mono">
        <Link to="/url-scanner" className="p-4 bg-[#FBF7EF] hover:bg-[#EFE3D2] border border-[#E2D5C3] hover:border-[#B47A52] rounded-xl space-y-2 block transition shadow-sm">
          <span className="font-bold text-[#B47A52] flex items-center gap-1">Report Suspicious URL <ArrowRight className="w-3.5 h-3.5" /></span>
          <p className="text-[#8B7968] font-sans text-[11px]">Scan suspicious web links or login landing pages.</p>
        </Link>

        <Link to="/email-analyzer" className="p-4 bg-[#FBF7EF] hover:bg-[#EFE3D2] border border-[#E2D5C3] hover:border-[#B47A52] rounded-xl space-y-2 block transition shadow-sm">
          <span className="font-bold text-[#B47A52] flex items-center gap-1">Report Phishing Email <ArrowRight className="w-3.5 h-3.5" /></span>
          <p className="text-[#8B7968] font-sans text-[11px]">Check emails claiming to be executives or vendors.</p>
        </Link>

        <Link to="/file-analyzer" className="p-4 bg-[#FBF7EF] hover:bg-[#EFE3D2] border border-[#E2D5C3] hover:border-[#B47A52] rounded-xl space-y-2 block transition shadow-sm">
          <span className="font-bold text-[#B47A52] flex items-center gap-1">Inspect Attachment <ArrowRight className="w-3.5 h-3.5" /></span>
          <p className="text-[#8B7968] font-sans text-[11px]">Check suspicious attachments and double extensions.</p>
        </Link>

        <Link to="/awareness" className="p-4 bg-[#FBF7EF] hover:bg-[#EFE3D2] border border-[#E2D5C3] hover:border-[#B47A52] rounded-xl space-y-2 block transition shadow-sm">
          <span className="font-bold text-[#B47A52] flex items-center gap-1">Take Security Quiz <ArrowRight className="w-3.5 h-3.5" /></span>
          <p className="text-[#8B7968] font-sans text-[11px]">Complete awareness quizzes to boost your rating.</p>
        </Link>
      </div>

      {/* User's Recent Submissions */}
      <div className="bg-[#FBF7EF] border border-[#E2D5C3] rounded-xl p-5 space-y-4 shadow-sm">
        <h2 className="text-xs font-bold text-[#A66F4A] uppercase tracking-wider font-mono">Your Reported Cyber Threats</h2>
        
        {loading ? (
          <div className="p-4 text-center text-[#8B7968] text-xs font-mono">Loading reported cyber threats...</div>
        ) : userIncidents.length === 0 ? (
          <div className="p-4 bg-[#F0E8D8] border border-[#D8C7B3] rounded-lg text-xs text-[#8B7968] font-mono text-center">
            You have not submitted any suspicious threats yet. Use the scanner tools above to report suspicious links or attachments!
          </div>
        ) : (
          <div className="space-y-2 font-mono text-xs">
            {userIncidents.map((inc) => (
              <div key={inc.id} className="p-3 bg-[#F8F3E8] border border-[#E2D5C3] rounded-lg flex items-center justify-between hover:bg-[#F3E8D9] transition-all">
                <div>
                  <span className="font-bold text-[#B47A52] mr-2">{inc.incident_number}</span>
                  <span className="text-[#3F3328]">{inc.title}</span>
                </div>
                <div className="flex items-center gap-3">
                  <span className="text-[#DC2626] font-bold">{inc.risk_score}/100 Risk</span>
                  <span className="px-2 py-0.5 bg-[#F0E8D8] text-[#8B7968] border border-[#D8C7B3] rounded text-[10px]">{inc.status}</span>
                  <Link to={`/incidents/${inc.id}`} className="px-2.5 py-1 bg-[#B47A52] hover:bg-[#A66F4A] text-white rounded text-[11px] font-bold transition">
                    View
                  </Link>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};
