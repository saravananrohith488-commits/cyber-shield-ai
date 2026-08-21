import axios from 'axios';
import {
  AnalysisResult, Incident, ThreatIndicator, ResponsePolicy,
  AuditLog, AwarenessCourse, User
} from '../types';

const API_BASE = 'http://127.0.0.1:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('cybershield_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authService = {
  login: async (email: string, password: string) => {
    const res = await api.post('/auth/login', { email, password });
    return res.data;
  },
  demoLogin: async (role: string) => {
    const res = await api.post(`/auth/demo-login/${role}`);
    return res.data;
  },
  getMe: async (): Promise<User> => {
    const res = await api.get('/auth/me');
    return res.data;
  },
};

export const analyzerService = {
  analyzeUrl: async (url: string): Promise<AnalysisResult> => {
    const res = await api.post('/analyze/url', { url });
    return res.data;
  },
  analyzeEmail: async (data: { sender: string; recipient: string; subject: string; body_text: string; headers_text?: string }): Promise<AnalysisResult> => {
    const res = await api.post('/analyze/email', data);
    return res.data;
  },
  analyzeMessage: async (data: { message_body: string; channel?: string; sender_info?: string }): Promise<AnalysisResult> => {
    const res = await api.post('/analyze/message', data);
    return res.data;
  },
  analyzeQr: async (payload_text: string): Promise<AnalysisResult> => {
    const res = await api.post('/analyze/qr', { payload_text });
    return res.data;
  },
  analyzeFile: async (data: { filename: string; file_size_bytes: number; file_base64?: string }): Promise<AnalysisResult> => {
    const res = await api.post('/analyze/file', data);
    return res.data;
  },
};

export const incidentService = {
  getIncidents: async (filters?: { severity?: string; status?: string; source_type?: string }): Promise<Incident[]> => {
    const res = await api.get('/incidents', { params: filters });
    return res.data;
  },
  getIncidentById: async (id: string): Promise<Incident> => {
    const res = await api.get(`/incidents/${id}`);
    return res.data;
  },
  updateIncident: async (id: string, update: { status?: string; severity?: string; resolution_notes?: string; analyst_feedback?: string }): Promise<Incident> => {
    const res = await api.patch(`/incidents/${id}`, update);
    return res.data;
  },
};

export const dashboardService = {
  getSummary: async () => {
    const res = await api.get('/dashboard/summary');
    return res.data;
  },
};

export const threatService = {
  getIndicators: async (params?: { query?: string; type?: string; severity?: string }): Promise<ThreatIndicator[]> => {
    const res = await api.get('/threat-intelligence', { params });
    return res.data;
  },
  addIndicator: async (data: Partial<ThreatIndicator>): Promise<ThreatIndicator> => {
    const res = await api.post('/threat-intelligence', data);
    return res.data;
  },
};

export const policyService = {
  getPolicies: async (): Promise<ResponsePolicy[]> => {
    const res = await api.get('/policies');
    return res.data;
  },
  createPolicy: async (data: Partial<ResponsePolicy>): Promise<ResponsePolicy> => {
    const res = await api.post('/policies', data);
    return res.data;
  },
  togglePolicy: async (id: string): Promise<ResponsePolicy> => {
    const res = await api.patch(`/policies/${id}/toggle`);
    return res.data;
  },
  getResponseActions: async () => {
    const res = await api.get('/policies/actions/log');
    return res.data;
  },
};

export const awarenessService = {
  getCourses: async (): Promise<AwarenessCourse[]> => {
    const res = await api.get('/awareness/courses');
    return res.data;
  },
  submitQuiz: async (courseId: string, answers: number[]) => {
    const res = await api.post('/awareness/quiz/submit', { course_id: courseId, answers });
    return res.data;
  },
};

export const reportService = {
  getExecutiveSummary: async () => {
    const res = await api.get('/reports/summary');
    return res.data;
  },
};

export const auditService = {
  getLogs: async (action?: string): Promise<AuditLog[]> => {
    const res = await api.get('/audit-logs', { params: { action } });
    return res.data;
  },
};

export const settingsService = {
  getSettings: async () => {
    const res = await api.get('/settings');
    return res.data;
  },
  updateSettings: async (settings: any) => {
    const res = await api.post('/settings', settings);
    return res.data;
  },
};

// Extended Autonomous Platform API Services
export const copilotService = {
  query: async (prompt: string, contextIncidentId?: string, targetPayload?: string) => {
    const res = await api.post('/ai/copilot', { prompt, context_incident_id: contextIncidentId, target_payload: targetPayload });
    return res.data;
  },
  investigate: async (target: string) => {
    const res = await api.post('/ai/investigate', { target });
    return res.data;
  }
};

export const domainIntelService = {
  analyze: async (domain: string) => {
    const res = await api.post('/domain/analyze', { domain });
    return res.data;
  }
};

export const ipReputationService = {
  analyze: async (ipAddress: string) => {
    const res = await api.post('/ip/analyze', { ip_address: ipAddress });
    return res.data;
  }
};

export const iocService = {
  analyze: async (iocValue: string) => {
    const res = await api.post('/ioc/analyze', { ioc_value: iocValue });
    return res.data;
  }
};

export const assetService = {
  getAssets: async () => {
    const res = await api.get('/assets');
    return res.data;
  },
  getPosture: async () => {
    const res = await api.get('/assets/posture');
    return res.data;
  }
};

export const attackPathService = {
  getGraph: async () => {
    const res = await api.get('/attack-path');
    return res.data;
  }
};

export default api;
