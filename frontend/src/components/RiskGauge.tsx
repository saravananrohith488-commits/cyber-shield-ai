import React from 'react';
import { ShieldAlert, ShieldCheck, AlertTriangle } from 'lucide-react';

interface RiskGaugeProps {
  score: number;
  confidence?: number;
  classification?: string;
  breakdown?: {
    rule_score: number;
    evidence_component: number;
    ml_component: number;
    threat_intel_component: number;
  };
  size?: 'sm' | 'md' | 'lg';
}

export const RiskGauge: React.FC<RiskGaugeProps> = ({
  score,
  confidence = 90,
  classification = 'SUSPICIOUS',
  breakdown,
  size = 'md'
}) => {
  const getColor = (s: number) => {
    if (s >= 90) return { stroke: '#DC2626', bg: 'text-[#DC2626]', label: 'CRITICAL THREAT' };
    if (s >= 70) return { stroke: '#EA580C', bg: 'text-[#EA580C]', label: 'HIGH RISK' };
    if (s >= 50) return { stroke: '#D97706', bg: 'text-[#D97706]', label: 'MEDIUM RISK' };
    if (s >= 30) return { stroke: '#16A34A', bg: 'text-[#16A34A]', label: 'LOW RISK' };
    return { stroke: '#A96542', bg: 'text-[#A96542]', label: 'SAFE' };
  };

  const { stroke, bg, label } = getColor(score);
  const radius = 54;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (score / 100) * circumference;

  return (
    <div className="flex flex-col items-center justify-center p-5 soc-panel">
      <div className="relative flex items-center justify-center">
        <svg className="w-36 h-36 transform -rotate-90">
          <circle
            cx="72"
            cy="72"
            r={radius}
            stroke="#F1E9DC"
            strokeWidth="10"
            fill="transparent"
          />
          <circle
            cx="72"
            cy="72"
            r={radius}
            stroke={stroke}
            strokeWidth="10"
            strokeDasharray={circumference}
            strokeDashoffset={strokeDashoffset}
            strokeLinecap="round"
            className="transition-all duration-1000 ease-out"
            fill="transparent"
          />
        </svg>
        <div className="absolute flex flex-col items-center justify-center text-center font-mono">
          <span className={`text-4xl font-extrabold ${bg}`}>{score}</span>
          <span className="text-[10px] text-[#75675A] font-medium uppercase tracking-wider">/ 100 Risk</span>
        </div>
      </div>
      <div className="mt-3 flex items-center gap-1.5 font-semibold tracking-wide uppercase text-xs">
        {score >= 70 ? (
          <ShieldAlert className="w-4 h-4 text-[#DC2626]" />
        ) : score >= 50 ? (
          <AlertTriangle className="w-4 h-4 text-[#D97706]" />
        ) : (
          <ShieldCheck className="w-4 h-4 text-[#16A34A]" />
        )}
        <span className={bg}>{label}</span>
      </div>
      <div className="mt-1 text-[11px] text-[#75675A] font-sans">
        Classification: <span className="text-[#332A24] font-semibold">{classification}</span> ({confidence}% AI Confidence)
      </div>
      {breakdown && (
        <div className="mt-3 w-full border-t border-[#DED3C5] pt-3 text-[11px] font-sans text-[#75675A] space-y-1">
          <p className="text-[#332A24] font-semibold uppercase tracking-wide">Score calculation</p>
          <p>Visible evidence: <span className="text-[#332A24] font-mono">{breakdown.rule_score} pts</span> × 75% = <span className="text-[#A96542] font-mono">{breakdown.evidence_component}</span></p>
          <p>ML adjustment: <span className="text-[#A96542] font-mono">+{breakdown.ml_component}</span> · Threat intel: <span className="text-[#A96542] font-mono">+{breakdown.threat_intel_component}</span></p>
        </div>
      )}
    </div>
  );
};
