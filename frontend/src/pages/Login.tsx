import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { ShieldCheck, Lock, Mail, ArrowRight, UserCheck } from 'lucide-react';

export const Login: React.FC = () => {
  const { login, demoLogin } = useAuth();
  const [email, setEmail] = useState('nithin@demo.local');
  const [password, setPassword] = useState('password123');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    try {
      await login(email, password);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Invalid email or password');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center p-4">
      <div className="w-full max-w-md bg-slate-900/90 border border-slate-800 rounded-2xl p-8 shadow-2xl space-y-6">
        <div className="text-center space-y-2">
          <div className="w-12 h-12 bg-blue-600/20 border border-blue-500/40 rounded-xl mx-auto flex items-center justify-center text-blue-400">
            <ShieldCheck className="w-6 h-6" />
          </div>
          <h1 className="text-2xl font-extrabold text-white tracking-tight">CyberShield AI</h1>
          <p className="text-xs text-slate-400 font-mono">Autonomous Phishing & Digital Fraud Defense</p>
        </div>

        {error && (
          <div className="p-3 bg-red-500/10 border border-red-500/30 rounded-lg text-xs text-red-400 font-mono text-center">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4 text-xs font-mono">
          <div>
            <label className="block text-slate-300 mb-1 font-semibold">Corporate Email Address</label>
            <div className="relative">
              <Mail className="w-4 h-4 text-slate-500 absolute left-3 top-2.5" />
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                className="w-full pl-9 pr-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-white focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>

          <div>
            <label className="block text-slate-300 mb-1 font-semibold">Account Password</label>
            <div className="relative">
              <Lock className="w-4 h-4 text-slate-500 absolute left-3 top-2.5" />
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                className="w-full pl-9 pr-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-white focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full py-2.5 bg-blue-600 hover:bg-blue-500 text-white font-bold rounded-lg transition flex items-center justify-center gap-2"
          >
            <span>{loading ? 'Authenticating...' : 'Sign In to SOC Console'}</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </form>

        <div className="pt-4 border-t border-slate-800 text-center space-y-3">
          <p className="text-[11px] text-slate-400 font-mono">Select a pre-configured demo user to test permissions:</p>
          <div className="grid grid-cols-3 gap-2 text-xs font-mono">
            <button
              onClick={() => demoLogin('nithin')}
              className="p-2 bg-slate-950 hover:bg-slate-800 border border-slate-800 rounded text-slate-200 hover:border-blue-500/50 flex flex-col items-center gap-1"
            >
              <UserCheck className="w-3.5 h-3.5 text-blue-400" />
              <span className="font-bold">Nithin</span>
              <span className="text-[9px] text-slate-400">SOC Admin</span>
            </button>

            <button
              onClick={() => demoLogin('dhakshatha')}
              className="p-2 bg-slate-950 hover:bg-slate-800 border border-slate-800 rounded text-slate-200 hover:border-blue-500/50 flex flex-col items-center gap-1"
            >
              <UserCheck className="w-3.5 h-3.5 text-amber-400" />
              <span className="font-bold">Dhakshatha</span>
              <span className="text-[9px] text-slate-400">Analyst</span>
            </button>

            <button
              onClick={() => demoLogin('beneta')}
              className="p-2 bg-slate-950 hover:bg-slate-800 border border-slate-800 rounded text-slate-200 hover:border-blue-500/50 flex flex-col items-center gap-1"
            >
              <UserCheck className="w-3.5 h-3.5 text-emerald-400" />
              <span className="font-bold">Beneta</span>
              <span className="text-[9px] text-slate-400">Employee</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
