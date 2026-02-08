from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class KnowledgeDocumentBase(BaseModel):
    title: str
    file_type: str
    source: Optional[str] = None
    category: Optional[str] = None
    tags: Optional[List[str]] = None


class KnowledgeDocumentCreate(KnowledgeDocumentBase):
    file_path: str
    file_size: int


class KnowledgeDocumentResponse(KnowledgeDocumentBase):
    id: int
    file_path: str
    file_size: int
    is_processed: int
    processed_at: Optional[datetime] = None
    summary: Optional[str] = None
    uploaded_by: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class QueryRequest(BaseModel):
    query: str
    top_k: int = 5
    filter_category: Optional[str] = None


class QueryResponse(BaseModel):
    query: str
    answer: str
    sources: List[Dict[str, Any]]
    confidence: float
    processing_time: float


class DocumentUploadResponse(BaseModel):
    document_id: int
    title: str
    status: str
    message: str
