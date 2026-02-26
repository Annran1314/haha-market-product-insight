from pydantic import BaseModel
from typing import Optional, List, Dict, Any, Generic, TypeVar
from datetime import datetime

T = TypeVar('T')


class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int


class MarketIntelligenceBase(BaseModel):
    region: str
    title: str
    content: str
    source_url: Optional[str] = None
    source_type: Optional[str] = None
    data_date: Optional[datetime] = None
    raw_data: Optional[Dict[str, Any]] = None


class MarketIntelligenceCreate(MarketIntelligenceBase):
    pass


class MarketIntelligenceResponse(MarketIntelligenceBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class MarketReportBase(BaseModel):
    intelligence_id: Optional[int] = None
    region: str
    ai_model: str
    prompt_template: Optional[str] = None
    trend_analysis: Optional[str] = None
    action_recommendations: Optional[str] = None
    risk_assessment: Optional[str] = None
    opportunities: Optional[str] = None
    findings: Optional[Dict[str, Any]] = None
    optimization: Optional[str] = None
    next_gen_definition: Optional[str] = None


class MarketReportCreate(MarketReportBase):
    pass


class MarketReportResponse(MarketReportBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class MarketAnalysisRequest(BaseModel):
    region: str
    ai_model: str = "gpt-4o"
    custom_prompt: Optional[str] = None
    date_range: Optional[str] = None
