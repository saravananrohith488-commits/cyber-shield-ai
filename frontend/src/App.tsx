import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import { Navbar } from './components/Navbar';
import { Sidebar } from './components/Sidebar';
import { DemoScenarioBar } from './components/DemoScenarioBar';

import { Login } from './pages/Login';
import { Dashboard } from './pages/Dashboard';
import { Incidents } from './pages/Incidents';
import { IncidentDetails } from './pages/IncidentDetails';
import { UrlScanner } from './pages/UrlScanner';
import { EmailAnalyzer } from './pages/EmailAnalyzer';
import { MessageAnalyzer } from './pages/MessageAnalyzer';
import { QrScanner } from './pages/QrScanner';
import { FileScanner } from './pages/FileScanner';

// Extended Autonomous Platform Pages
import { Copilot } from './pages/Copilot';
import { DomainIntelligence } from './pages/DomainIntelligence';
import { IpReputation } from './pages/IpReputation';
import { IocAnalyzer } from './pages/IocAnalyzer';
import { AttackGraph } from './pages/AttackGraph';
import { AssetInventory } from './pages/AssetInventory';
import { SecurityPosture } from './pages/SecurityPosture';
import { EvidenceVault } from './pages/EvidenceVault';
import { Playbooks } from './pages/Playbooks';

import { ThreatIntel } from './pages/ThreatIntel';
import { Policies } from './pages/Policies';
import { EmployeeCenter } from './pages/EmployeeCenter';
import { Awareness } from './pages/Awareness';
import { Analytics } from './pages/Analytics';
import { Reports } from './pages/Reports';
import { AuditLogs } from './pages/AuditLogs';
import { Settings } from './pages/Settings';

const ProtectedLayout: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { user, loading } = useAuth();

  if (loading) {
    return <div className="min-h-screen bg-[#F8F3E8] text-[#75675A] flex items-center justify-center font-sans text-xs">Loading Security Session...</div>;
  }

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  return (
    <div className="min-h-screen bg-[#F8F3E8] text-[#332A24] flex flex-col font-sans">
      <Navbar />
      <DemoScenarioBar />
      <div className="flex flex-1 overflow-hidden">
        <Sidebar />
        <main className="flex-1 overflow-y-auto bg-[#F8F3E8] p-2">
          {children}
        </main>
      </div>
    </div>
  );
};

export const App: React.FC = () => {
  return (
    <AuthProvider>
      <Router>
        <Routes>
          <Route path="/login" element={<Login />} />
          
          <Route path="/" element={<ProtectedLayout><Dashboard /></ProtectedLayout>} />
          <Route path="/dashboard" element={<ProtectedLayout><Dashboard /></ProtectedLayout>} />
          <Route path="/incidents" element={<ProtectedLayout><Incidents /></ProtectedLayout>} />
          <Route path="/incidents/:id" element={<ProtectedLayout><IncidentDetails /></ProtectedLayout>} />
          
          <Route path="/url-scanner" element={<ProtectedLayout><UrlScanner /></ProtectedLayout>} />
          <Route path="/email-analyzer" element={<ProtectedLayout><EmailAnalyzer /></ProtectedLayout>} />
          <Route path="/message-analyzer" element={<ProtectedLayout><MessageAnalyzer /></ProtectedLayout>} />
          <Route path="/qr-analyzer" element={<ProtectedLayout><QrScanner /></ProtectedLayout>} />
          <Route path="/file-analyzer" element={<ProtectedLayout><FileScanner /></ProtectedLayout>} />
          
          {/* Extended Routes */}
          <Route path="/copilot" element={<ProtectedLayout><Copilot /></ProtectedLayout>} />
          <Route path="/domain-intelligence" element={<ProtectedLayout><DomainIntelligence /></ProtectedLayout>} />
          <Route path="/ip-reputation" element={<ProtectedLayout><IpReputation /></ProtectedLayout>} />
          <Route path="/ioc-analyzer" element={<ProtectedLayout><IocAnalyzer /></ProtectedLayout>} />
          <Route path="/attack-graph" element={<ProtectedLayout><AttackGraph /></ProtectedLayout>} />
          <Route path="/assets" element={<ProtectedLayout><AssetInventory /></ProtectedLayout>} />
          <Route path="/posture" element={<ProtectedLayout><SecurityPosture /></ProtectedLayout>} />
          <Route path="/evidence-vault" element={<ProtectedLayout><EvidenceVault /></ProtectedLayout>} />
          <Route path="/playbooks" element={<ProtectedLayout><Playbooks /></ProtectedLayout>} />

          <Route path="/threat-intelligence" element={<ProtectedLayout><ThreatIntel /></ProtectedLayout>} />
          <Route path="/policies" element={<ProtectedLayout><Policies /></ProtectedLayout>} />
          <Route path="/employees" element={<ProtectedLayout><EmployeeCenter /></ProtectedLayout>} />
          <Route path="/awareness" element={<ProtectedLayout><Awareness /></ProtectedLayout>} />
          
          <Route path="/analytics" element={<ProtectedLayout><Analytics /></ProtectedLayout>} />
          <Route path="/reports" element={<ProtectedLayout><Reports /></ProtectedLayout>} />
          <Route path="/audit-logs" element={<ProtectedLayout><AuditLogs /></ProtectedLayout>} />
          <Route path="/settings" element={<ProtectedLayout><Settings /></ProtectedLayout>} />

          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </Router>
    </AuthProvider>
  );
};

export default App;
