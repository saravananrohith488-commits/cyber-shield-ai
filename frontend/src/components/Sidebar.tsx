import React from 'react';
import { NavLink } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import {
  LayoutDashboard, ShieldAlert, Globe, Mail, MessageSquare, QrCode, FileCheck,
  Database, Sliders, Users, GraduationCap, BarChart3, FileText, Activity, Settings,
  Bot, Cpu, Network, HardDrive, Lock, ShieldCheck
} from 'lucide-react';

export const Sidebar: React.FC = () => {
  const { user } = useAuth();
  const role = user?.role || 'EMPLOYEE';

  const navGroups = [
    {
      title: 'SOC & CORE DETECTION',
      items: [
        { name: 'Dashboard', path: '/dashboard', icon: LayoutDashboard, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'Incident Center', path: '/incidents', icon: ShieldAlert, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'URL Scanner', path: '/url-scanner', icon: Globe, roles: ['ADMIN', 'SECURITY_ANALYST', 'EMPLOYEE', 'SUPER_ADMIN'] },
        { name: 'Email Analyzer', path: '/email-analyzer', icon: Mail, roles: ['ADMIN', 'SECURITY_ANALYST', 'EMPLOYEE', 'SUPER_ADMIN'] },
        { name: 'SMS / Fraud Analyzer', path: '/message-analyzer', icon: MessageSquare, roles: ['ADMIN', 'SECURITY_ANALYST', 'EMPLOYEE', 'SUPER_ADMIN'] },
        { name: 'QR Code Analyzer', path: '/qr-analyzer', icon: QrCode, roles: ['ADMIN', 'SECURITY_ANALYST', 'EMPLOYEE', 'SUPER_ADMIN'] },
        { name: 'Attachment Scanner', path: '/file-analyzer', icon: FileCheck, roles: ['ADMIN', 'SECURITY_ANALYST', 'EMPLOYEE', 'SUPER_ADMIN'] },
        { name: 'Domain Intelligence', path: '/domain-intelligence', icon: Globe, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'IP Reputation', path: '/ip-reputation', icon: Database, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'IOC Analyzer', path: '/ioc-analyzer', icon: Cpu, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
      ]
    },
    {
      title: 'AI & THREAT INTELLIGENCE',
      items: [
        { name: 'AI Security Copilot', path: '/copilot', icon: Bot, roles: ['ADMIN', 'SECURITY_ANALYST', 'EMPLOYEE', 'SUPER_ADMIN'] },
        { name: 'Threat Intelligence', path: '/threat-intelligence', icon: Database, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'Attack Path Graph', path: '/attack-graph', icon: Network, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'Autonomous Policies', path: '/policies', icon: Sliders, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
      ]
    },
    {
      title: 'INCIDENT RESPONSE',
      items: [
        { name: 'Evidence Vault', path: '/evidence-vault', icon: Lock, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'Automated Playbooks', path: '/playbooks', icon: Sliders, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
      ]
    },
    {
      title: 'ORGANIZATION SECURITY',
      items: [
        { name: 'Security Posture', path: '/posture', icon: ShieldCheck, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'Asset Inventory', path: '/assets', icon: HardDrive, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'Employee Portal', path: '/employees', icon: Users, roles: ['ADMIN', 'SECURITY_ANALYST', 'EMPLOYEE', 'SUPER_ADMIN'] },
        { name: 'Awareness Training', path: '/awareness', icon: GraduationCap, roles: ['ADMIN', 'SECURITY_ANALYST', 'EMPLOYEE', 'SUPER_ADMIN'] },
      ]
    },
    {
      title: 'REPORTING & GOVERNANCE',
      items: [
        { name: 'AI Model Analytics', path: '/analytics', icon: BarChart3, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'Executive Reports', path: '/reports', icon: FileText, roles: ['ADMIN', 'SECURITY_ANALYST', 'SUPER_ADMIN'] },
        { name: 'Audit Logs', path: '/audit-logs', icon: Activity, roles: ['ADMIN', 'SUPER_ADMIN'] },
        { name: 'Settings', path: '/settings', icon: Settings, roles: ['ADMIN', 'SUPER_ADMIN'] },
      ]
    }
  ];

  return (
    <aside className="w-64 bg-[#F1E9DC] border-r border-[#DED3C5] flex flex-col h-full shrink-0 font-sans">
      <div className="p-4 border-b border-[#DED3C5] flex items-center justify-between">
        <span className="font-semibold text-sm text-[#332A24] tracking-tight">Enterprise Navigation</span>
      </div>

      <nav className="flex-1 overflow-y-auto p-4 space-y-5">
        {navGroups.map((group, idx) => {
          const visibleItems = group.items.filter(item => item.roles.includes(role));
          if (visibleItems.length === 0) return null;

          return (
            <div key={idx} className="space-y-1">
              <p className="px-2 text-[11px] font-semibold text-[#A66F4A] uppercase tracking-wider mb-1">
                {group.title}
              </p>
              <div className="space-y-0.5">
                {visibleItems.map((item) => (
                  <NavLink
                    key={item.path}
                    to={item.path}
                    className={({ isActive }) =>
                      `flex items-center gap-2.5 px-3 py-1.5 rounded-[6px] text-xs font-medium transition ${
                        isActive
                          ? 'bg-[#E5D7C6] text-[#332A24] font-semibold border-l-2 border-l-[#A96542]'
                          : 'text-[#332A24] hover:bg-[#F1E5D7]'
                      }`
                    }
                  >
                    <item.icon className="w-3.5 h-3.5 text-[#A96542] shrink-0" />
                    <span className="truncate">{item.name}</span>
                  </NavLink>
                ))}
              </div>
            </div>
          );
        })}
      </nav>

      <div className="p-3 border-t border-[#DED3C5] bg-[#F8F3E8]">
        <div className="flex items-center justify-between text-xs text-[#75675A]">
          <span>Role: <strong className="text-[#332A24] font-medium uppercase">{role}</strong></span>
          <span className="w-2 h-2 rounded-full bg-[#16A34A]"></span>
        </div>
      </div>
    </aside>
  );
};
