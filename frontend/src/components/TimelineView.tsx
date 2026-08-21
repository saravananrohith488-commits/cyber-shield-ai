import React from 'react';
import { IncidentEvent } from '../types';
import { Clock, ShieldAlert, Cpu, CheckCircle, ArrowRight } from 'lucide-react';

export const TimelineView: React.FC<{ events: IncidentEvent[] }> = ({ events }) => {
  const getIcon = (type: string) => {
    switch (type) {
      case 'SUBMITTED': return <Clock className="w-4 h-4 text-[#A96542]" />;
      case 'RISK_SCORED': return <Cpu className="w-4 h-4 text-[#D97706]" />;
      case 'ACTION_EXECUTED': return <ShieldAlert className="w-4 h-4 text-[#DC2626]" />;
      case 'STATUS_CHANGED': return <ArrowRight className="w-4 h-4 text-[#16A34A]" />;
      default: return <CheckCircle className="w-4 h-4 text-[#75675A]" />;
    }
  };

  return (
    <div className="relative border-l-2 border-[#DED3C5] ml-4 pl-6 space-y-4 py-2 font-sans text-xs">
      {events.map((evt, idx) => (
        <div key={evt.id || idx} className="relative group">
          <div className="absolute -left-[31px] top-0 bg-[#FFFDF8] border border-[#DED3C5] p-1.5 rounded-full shadow-sm">
            {getIcon(evt.event_type)}
          </div>
          <div className="soc-panel p-3">
            <div className="flex items-center justify-between text-xs text-[#75675A] mb-1">
              <span className="font-semibold text-[#332A24]">{evt.actor_name}</span>
              <span className="font-mono text-[11px]">{new Date(evt.created_at).toLocaleTimeString()}</span>
            </div>
            <p className="text-xs text-[#332A24] font-medium">{evt.description}</p>
          </div>
        </div>
      ))}
    </div>
  );
};
