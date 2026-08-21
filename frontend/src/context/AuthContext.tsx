import React, { createContext, useContext, useState, useEffect } from 'react';
import { User } from '../types';
import { authService } from '../services/api';

interface AuthContextType {
  user: User | null;
  token: string | null;
  login: (email: string, pass: string) => Promise<void>;
  demoLogin: (role: string) => Promise<void>;
  logout: () => void;
  loading: boolean;
  isAdmin: boolean;
  isAnalyst: boolean;
  isEmployee: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(localStorage.getItem('cybershield_token'));
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (token) {
      authService.getMe()
        .then((u: User) => setUser(u))
        .catch(() => {
          localStorage.removeItem('cybershield_token');
          setToken(null);
          setUser(null);
        })
        .finally(() => setLoading(false));
    } else {
      setLoading(false);
    }
  }, [token]);

  const login = async (email: string, pass: string) => {
    const res = await authService.login(email, pass);
    localStorage.setItem('cybershield_token', res.access_token);
    setToken(res.access_token);
    setUser(res.user);
  };

  const demoLogin = async (role: string) => {
    const res = await authService.demoLogin(role);
    localStorage.setItem('cybershield_token', res.access_token);
    setToken(res.access_token);
    setUser(res.user);
  };

  const logout = () => {
    localStorage.removeItem('cybershield_token');
    setToken(null);
    setUser(null);
  };

  const isAdmin = user?.role === 'ADMIN' || user?.role === 'SUPER_ADMIN';
  const isAnalyst = user?.role === 'SECURITY_ANALYST' || isAdmin;
  const isEmployee = user?.role === 'EMPLOYEE';

  return (
    <AuthContext.Provider value={{
      user,
      token,
      login,
      demoLogin,
      logout,
      loading,
      isAdmin,
      isAnalyst,
      isEmployee
    }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used within AuthProvider');
  return ctx;
};
