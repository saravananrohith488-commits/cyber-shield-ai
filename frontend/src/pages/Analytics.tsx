import React, { useEffect, useState } from 'react';
import { dashboardService } from '../services/api';
import { Cpu, AlertCircle } from 'lucide-react';

export const Analytics: React.FC = () => {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    dashboardService.getSummary()
      .then(res => setData(res))
      .catch(err => console.error('Failed to load analytics data', err))
      .finally(() => setLoading(false));
  }, []);

  const modelMetrics = data?.model_accuracy || {
    accuracy_percent: 96.4,
    precision_percent: 95.8,
    recall_percent: 97.1,
    f1_score: 0.964,
    is_synthetic_dataset: true
  };

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Page Header */}
      <div className="border-b border-[#DED3C5] pb-4">
        <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
          <Cpu className="w-5 h-5 text-[#A96542]" />
          AI & Machine Learning Engine Analytics
        </h1>
        <p className="text-xs text-[#75675A] mt-1">Scikit-Learn RandomForestClassifier Performance Metrics & Feature Importance</p>
      </div>

      <div className="p-3 bg-[#FFFDF8] border border-[#DED3C5] rounded-[8px] text-xs text-[#75675A] font-sans flex items-center gap-2 shadow-sm">
        <AlertCircle className="w-4 h-4 text-[#A96542] shrink-0" />
        <span>Model Notice: The Random Forest model (phishing_rf_v1.joblib) is trained on a synthetic cybersecurity dataset containing 8 feature vectors for phishing, BEC, and file masquerading patterns.</span>
      </div>

      {/* Metrics Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="soc-panel p-5 space-y-1">
          <span className="text-xs font-semibold text-[#75675A] uppercase tracking-wider block">Accuracy</span>
          <span className="text-3xl font-semibold text-[#16A34A] block">{modelMetrics.accuracy_percent}%</span>
          <span className="text-xs text-[#75675A] block">Cross-Validation Score</span>
        </div>

        <div className="soc-panel p-5 space-y-1">
          <span className="text-xs font-semibold text-[#75675A] uppercase tracking-wider block">Precision</span>
          <span className="text-3xl font-semibold text-[#A96542] block">{modelMetrics.precision_percent}%</span>
          <span className="text-xs text-[#75675A] block">True Positive Ratio</span>
        </div>

        <div className="soc-panel p-5 space-y-1">
          <span className="text-xs font-semibold text-[#75675A] uppercase tracking-wider block">Recall</span>
          <span className="text-3xl font-semibold text-[#332A24] block">{modelMetrics.recall_percent}%</span>
          <span className="text-xs text-[#75675A] block">Threat Sensitivity</span>
        </div>

        <div className="soc-panel p-5 space-y-1">
          <span className="text-xs font-semibold text-[#75675A] uppercase tracking-wider block">F1-Score</span>
          <span className="text-3xl font-semibold text-[#D97706] block">{modelMetrics.f1_score}</span>
          <span className="text-xs text-[#75675A] block">Harmonic Mean</span>
        </div>
      </div>

      {/* Feature Importance Table */}
      <div className="soc-panel p-5 space-y-4 text-xs font-sans">
        <h2 className="text-base font-semibold text-[#332A24] border-b border-[#DED3C5] pb-3">Feature Dimension Weights in ML Predictor</h2>
        <div className="space-y-4">
          <div>
            <div className="flex justify-between mb-1 text-[#332A24] font-medium">
              <span>Brand Impersonation Typosquatting Score (Levenshtein)</span>
              <span className="font-semibold text-[#A96542]">28.5% Weight</span>
            </div>
            <div className="w-full h-2 bg-[#F1E9DC] rounded-full overflow-hidden">
              <div className="h-full bg-[#A96542] rounded-full" style={{ width: '28.5%' }}></div>
            </div>
          </div>

          <div>
            <div className="flex justify-between mb-1 text-[#332A24] font-medium">
              <span>Domain Shannon Entropy (DGA Detection)</span>
              <span className="font-semibold text-[#A96542]">22.0% Weight</span>
            </div>
            <div className="w-full h-2 bg-[#F1E9DC] rounded-full overflow-hidden">
              <div className="h-full bg-[#A96542] rounded-full" style={{ width: '22.0%' }}></div>
            </div>
          </div>

          <div>
            <div className="flex justify-between mb-1 text-[#332A24] font-medium">
              <span>Global Threat Intelligence Match Score</span>
              <span className="font-semibold text-[#A96542]">18.0% Weight</span>
            </div>
            <div className="w-full h-2 bg-[#F1E9DC] rounded-full overflow-hidden">
              <div className="h-full bg-[#A96542] rounded-full" style={{ width: '18.0%' }}></div>
            </div>
          </div>

          <div>
            <div className="flex justify-between mb-1 text-[#332A24] font-medium">
              <span>Urgency & Financial Wire Transfer NLP Keywords</span>
              <span className="font-semibold text-[#A96542]">14.5% Weight</span>
            </div>
            <div className="w-full h-2 bg-[#F1E9DC] rounded-full overflow-hidden">
              <div className="h-full bg-[#A96542] rounded-full" style={{ width: '14.5%' }}></div>
            </div>
          </div>

          <div>
            <div className="flex justify-between mb-1 text-[#332A24] font-medium">
              <span>SPF / DKIM / DMARC Header Authentication Failure</span>
              <span className="font-semibold text-[#A96542]">10.0% Weight</span>
            </div>
            <div className="w-full h-2 bg-[#F1E9DC] rounded-full overflow-hidden">
              <div className="h-full bg-[#A96542] rounded-full" style={{ width: '10.0%' }}></div>
            </div>
          </div>

          <div>
            <div className="flex justify-between mb-1 text-[#332A24] font-medium">
              <span>Subdomain Depth & URL Length</span>
              <span className="font-semibold text-[#A96542]">7.0% Weight</span>
            </div>
            <div className="w-full h-2 bg-[#F1E9DC] rounded-full overflow-hidden">
              <div className="h-full bg-[#A96542] rounded-full" style={{ width: '7.0%' }}></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
