export type UserRole = 'SUPER_ADMIN' | 'ADMIN' | 'SECURITY_ANALYST' | 'EMPLOYEE';

export interface User {
  id: string;
  email: string;
  full_name: string;
  role: UserRole;
  department?: string;
  organization_id: string;
  is_active: boolean;
}

export interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}

export type SeverityLevel = 'INFO' | 'LOW' | 'MEDIUM' | 'HIGH' | 'CRITICAL';
export type IncidentStatus = 'NEW' | 'TRIAGED' | 'INVESTIGATING' | 'CONTAINED' | 'RESOLVED' | 'FALSE_POSITIVE';
export type ClassificationType = 'SAFE' | 'SUSPICIOUS' | 'PHISHING' | 'FRAUD' | 'MALICIOUS';

export interface RiskFactor {
  name: string;
  category: string;
  weight: number;
  evidence: string;
  severity: SeverityLevel;
}

export interface AnalysisExplanation {
  verdict: string;
  risk_score: number;
  confidence_percentage: number;
  score_breakdown: {
    rule_score: number;
    evidence_component: number;
    ml_model_score: number;
    ml_component: number;
    threat_intel_score: number;
    threat_intel_component: number;
  };
  top_reasons: string[];
  detected_factors: RiskFactor[];
  recommendation: string;
  ml_metadata: {
    model_version: string;
    metrics: Record<string, number>;
  };
}

export interface AnalysisResult {
  analysis_id: string;
  source_type: 'URL' | 'EMAIL' | 'MESSAGE' | 'QR' | 'FILE';
  target_summary: string;
  risk_score: number;
  severity: SeverityLevel;
  classification: ClassificationType;
  confidence: number;
  factors: RiskFactor[];
  explanation: AnalysisExplanation;
  recommendation: string;
  incident_number?: string;
  executed_actions: string[];
}

export interface IncidentEvent {
  id: string;
  event_type: string;
  description: string;
  actor_name: string;
  created_at: string;
  metadata_json?: any;
}

export interface IncidentIndicator {
  id: string;
  indicator_type: string;
  indicator_value: string;
  risk_weight: number;
}

export interface Incident {
  id: string;
  incident_number: string;
  organization_id: string;
  source_type: 'URL' | 'EMAIL' | 'MESSAGE' | 'QR' | 'FILE';
  title: string;
  description?: string;
  severity: SeverityLevel;
  status: IncidentStatus;
  classification: ClassificationType;
  risk_score: number;
  confidence: number;
  submitted_by_id?: string;
  assigned_to_id?: string;
  resolution?: string;
  analyst_feedback?: 'TRUE_POSITIVE' | 'FALSE_POSITIVE' | 'BENIGN';
  created_at: string;
  updated_at: string;
  events?: IncidentEvent[];
  indicators?: IncidentIndicator[];
}

export interface ThreatIndicator {
  id: string;
  indicator_value: string;
  type: string;
  source: string;
  confidence_score: number;
  severity: SeverityLevel;
  description?: string;
  status: string;
  first_seen: string;
  last_seen: string;
}

export interface ResponsePolicy {
  id: string;
  organization_id: string;
  name: string;
  description?: string;
  is_enabled: boolean;
  min_risk_score: number;
  max_risk_score: number;
  trigger_severities: SeverityLevel[];
  trigger_categories: string[];
  actions: string[];
  created_at: string;
}

export interface AuditLog {
  id: string;
  user_email: string;
  user_role: string;
  action: string;
  resource: string;
  details: string;
  ip_address: string;
  created_at: string;
}

export interface AwarenessCourse {
  id: string;
  title: string;
  category: string;
  description: string;
  duration_minutes: number;
  content_html: string;
  quiz: {
    question: string;
    options: string[];
    correct_option_index: number;
  }[];
  is_completed?: boolean;
  quiz_score?: number;
}
