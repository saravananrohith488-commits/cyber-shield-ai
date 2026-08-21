import React from 'react';
import { Play } from 'lucide-react';
import { useNavigate, useLocation } from 'react-router-dom';

export const DemoScenarioBar: React.FC<{ onRunScenario?: (scenarioId: number) => void }> = ({ onRunScenario }) => {
  const navigate = useNavigate();
  const location = useLocation();

  const scenarios = [
    { id: 1, name: '1. MS365 Phishing URL', targetModule: 'URL Scanner', route: '/url-scanner', payload: 'http://micr0soft-login-portal.security-update.xyz/login.php' },
    { id: 2, name: '2. CEO Payment Fraud', targetModule: 'Email Analyzer', route: '/email-analyzer', payload: 'ceo' },
    { id: 3, name: '3. Double Ext Attachment', targetModule: 'Attachment Scanner', route: '/file-analyzer', payload: 'Quarterly_Invoice.pdf.exe' },
    { id: 4, name: '4. QR Parking Scam', targetModule: 'QR Code Analyzer', route: '/qr-analyzer', payload: 'http://pay-city-parking.online/checkout' },
    { id: 5, name: '5. SMS Bank Fraud', targetModule: 'SMS / Fraud Analyzer', route: '/message-analyzer', payload: 'SMS Scam' },
    { id: 6, name: '6. Benign Internal Email', targetModule: 'Email Analyzer', route: '/email-analyzer', payload: 'benign' }
  ];

  const handleSelect = (sc: typeof scenarios[0]) => {
    if (onRunScenario) {
      onRunScenario(sc.id);
    }
    navigate(sc.route, { state: { demoPayload: sc.payload, autoRun: true, scenarioId: sc.id } });
  };

  return (
    <div className="bg-[#F8F3E8] border-b border-[#DED3C5] px-6 py-2.5 flex flex-col md:flex-row md:items-center justify-between gap-3 font-sans text-xs">
      <div className="flex items-center gap-2 text-[#332A24] shrink-0">
        <span className="font-semibold text-xs text-[#332A24]">Demo Scenarios:</span>
        <span className="text-xs text-[#75675A] hidden xl:inline">
          (6 Demo Scenarios powered by 5 Core Detection Engines)
        </span>
      </div>

      <div className="flex items-center gap-2 overflow-x-auto shrink-0 py-0.5">
        {scenarios.map((sc) => {
          const isActive = location.pathname === sc.route && location.state?.scenarioId === sc.id;
          return (
            <button
              key={sc.id}
              onClick={() => handleSelect(sc)}
              className={`px-3 py-1.5 rounded-[6px] text-xs font-medium border transition flex items-center gap-1.5 shrink-0 ${
                isActive
                  ? 'bg-[#F1E5D7] border-[#A96542] text-[#332A24] font-semibold'
                  : 'bg-[#FFFDF8] border-[#DED3C5] text-[#332A24] hover:bg-[#F1E9DC]'
              }`}
            >
              <Play className="w-3 h-3 text-[#A96542] fill-current" />
              <span>{sc.name}</span>
            </button>
          );
        })}
      </div>
    </div>
  );
};
