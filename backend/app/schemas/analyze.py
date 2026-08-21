from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class UrlAnalyzeRequest(BaseModel):
    url: str

class EmailAnalyzeRequest(BaseModel):
    sender: str
    recipient: str
    subject: str
    body_text: str
    headers_text: Optional[str] = None

class MessageAnalyzeRequest(BaseModel):
    message_body: str
    channel: Optional[str] = "SMS"
    sender_info: Optional[str] = ""

class QrAnalyzeRequest(BaseModel):
    payload_text: str

class FileAnalyzeRequest(BaseModel):
    filename: str
    file_size_bytes: int
    file_base64: Optional[str] = None

class AnalysisResponse(BaseModel):
    analysis_id: str
    source_type: str
    target_summary: str
    risk_score: int
    severity: str
    classification: str
    confidence: float
    factors: List[Dict[str, Any]]
    explanation: Dict[str, Any]
    recommendation: str
    incident_number: Optional[str] = None
    executed_actions: List[str] = []
