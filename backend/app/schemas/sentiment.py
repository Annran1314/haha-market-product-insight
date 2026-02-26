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


class SentimentDataBase(BaseModel):
    platform: str
    region: str
    content: str
    author: Optional[str] = None
    post_url: Optional[str] = None
    post_date: Optional[datetime] = None
    engagement_score: Optional[float] = None
    raw_data: Optional[Dict[str, Any]] = None


class SentimentDataCreate(SentimentDataBase):
    pass


class SentimentDataResponse(SentimentDataBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class SentimentAnalysisBase(BaseModel):
    sentiment_data_id: int
    aspect_scores: Optional[Dict[str, float]] = None
    overall_sentiment: Optional[float] = None
    mentioned_brands: Optional[List[str]] = None
    mentioned_products: Optional[List[str]] = None
    summary: Optional[str] = None
    comparison_insights: Optional[str] = None


class SentimentAnalysisCreate(SentimentAnalysisBase):
    pass


class SentimentAnalysisResponse(SentimentAnalysisBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class SentimentDashboard(BaseModel):
    region: str
    platform: Optional[str] = None
    date_range: Optional[str] = None
    overall_score: float
    aspect_breakdown: Dict[str, float]
    brand_comparison: Dict[str, float]
    trend_data: List[Dict[str, Any]]
