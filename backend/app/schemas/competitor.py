from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class CompetitorBase(BaseModel):
    name: str
    region: str
    website: Optional[str] = None
    description: Optional[str] = None
    logo_url: Optional[str] = None
    is_active: bool = True


class CompetitorCreate(CompetitorBase):
    strengths: Optional[List[str]] = None
    weaknesses: Optional[List[str]] = None
    opportunities: Optional[List[str]] = None
    threats: Optional[List[str]] = None


class CompetitorResponse(CompetitorBase):
    id: int
    strengths: Optional[List[str]] = None
    weaknesses: Optional[List[str]] = None
    opportunities: Optional[List[str]] = None
    threats: Optional[List[str]] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class CompetitorProductBase(BaseModel):
    competitor_id: int
    name: str
    model_number: Optional[str] = None
    category: Optional[str] = None
    specifications: Optional[Dict[str, Any]] = None
    pricing: Optional[Dict[str, Any]] = None
    product_url: Optional[str] = None
    image_urls: Optional[List[str]] = None


class CompetitorProductCreate(CompetitorProductBase):
    pass


class CompetitorProductResponse(CompetitorProductBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class CompetitorChangeResponse(BaseModel):
    id: int
    competitor_id: int
    change_type: str
    field_name: str
    old_value: Optional[str] = None
    new_value: Optional[str] = None
    source_url: Optional[str] = None
    detected_at: datetime
    is_read: bool
    
    class Config:
        from_attributes = True


class CompetitorMonitorConfig(BaseModel):
    competitor_id: int
    monitor_news: bool = True
    monitor_products: bool = True
    monitor_pricing: bool = True
    check_interval_hours: int = 24
