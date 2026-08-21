import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { Shield, LogOut, User as UserIcon, Search, Bell } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

export const Navbar: React.FC = () => {
  const { user, logout, demoLogin } = useAuth();
  const navigate = useNavigate();
  const [searchQuery, setSearchQuery] = useState('');

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
        e.preventDefault();
        document.getElementById('global-search-input')?.focus();
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate(`/incidents?query=${encodeURIComponent(searchQuery.trim())}`);
    }
  };

  return (
    <header className="h-14 bg-[#F8F3E8] border-b border-[#DED3C5] px-6 flex items-center justify-between sticky top-0 z-30 font-sans">
      {/* Brand Title */}
      <div className="flex items-center gap-2.5 cursor-pointer" onClick={() => navigate('/dashboard')}>
        <Shield className="w-5 h-5 text-[#A96542]" />
        <span className="font-semibold text-base text-[#332A24] tracking-tight">CyberShield AI</span>
      </div>

      {/* Clean SaaS Search Box */}
      <form onSubmit={handleSearchSubmit} className="hidden md:flex items-center relative w-80">
        <Search className="w-4 h-4 text-[#75675A] absolute left-3 top-2.5" />
        <input
          id="global-search-input"
          type="text"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          placeholder="Search threats, indicators, IPs..."
          className="w-full pl-9 pr-12 py-1.5 bg-[#FFFDF8] border border-[#DED3C5] rounded-[6px] text-xs text-[#332A24] placeholder-[#75675A] focus:outline-none focus:border-[#A96542] transition"
        />
        <span className="absolute right-2.5 top-2 text-[10px] text-[#75675A] font-mono">⌘K</span>
      </form>

      {/* Right Controls: Role Selector, Notifications, User */}
      <div className="flex items-center gap-4">
        {/* Role Selector */}
        <div className="hidden lg:flex items-center gap-1 bg-[#F1E9DC] p-1 rounded-[6px] text-xs font-sans">
          <span className="px-2 text-[#75675A] text-xs">Role:</span>
          <button
            onClick={() => demoLogin('nithin')}
            className={`px-2.5 py-1 rounded-[4px] text-xs transition ${
              user?.email === 'nithin@demo.local'
                ? 'bg-[#A96542] text-white font-medium shadow-sm'
                : 'text-[#332A24] hover:bg-[#F1E5D7]'
            }`}
          >
            Nithin (Admin)
          </button>
          <button
            onClick={() => demoLogin('dhakshatha')}
            className={`px-2.5 py-1 rounded-[4px] text-xs transition ${
              user?.email === 'dhakshatha@demo.local'
                ? 'bg-[#A96542] text-white font-medium shadow-sm'
                : 'text-[#332A24] hover:bg-[#F1E5D7]'
            }`}
          >
            Dhakshatha (Analyst)
          </button>
          <button
            onClick={() => demoLogin('beneta')}
            className={`px-2.5 py-1 rounded-[4px] text-xs transition ${
              user?.email === 'beneta@demo.local'
                ? 'bg-[#A96542] text-white font-medium shadow-sm'
                : 'text-[#332A24] hover:bg-[#F1E5D7]'
            }`}
          >
            Beneta (Employee)
          </button>
        </div>

        {/* Notifications Icon */}
        <button className="p-1.5 text-[#75675A] hover:text-[#332A24] hover:bg-[#F1E9DC] rounded-[6px] transition relative">
          <Bell className="w-4 h-4" />
          <span className="w-2 h-2 rounded-full bg-[#DC2626] absolute top-1 right-1"></span>
        </button>

        {user && (
          <div className="flex items-center gap-3 pl-2 border-l border-[#DED3C5]">
            <div className="flex items-center gap-2 text-xs text-[#332A24]">
              <UserIcon className="w-4 h-4 text-[#A96542]" />
              <span className="font-medium">{user.full_name}</span>
              <span className="px-1.5 py-0.5 bg-[#F1E9DC] text-[#A96542] rounded text-[11px] font-mono">
                {user.role}
              </span>
            </div>
            <button
              onClick={logout}
              className="p-1.5 hover:bg-[#F1E9DC] text-[#75675A] hover:text-[#DC2626] rounded-[6px] transition"
              title="Sign Out"
            >
              <LogOut className="w-4 h-4" />
            </button>
          </div>
        )}
      </div>
    </header>
  );
};
