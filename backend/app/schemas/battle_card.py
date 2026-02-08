from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class ProductComparisonBase(BaseModel):
    dimension: str
    haha_value: str
    competitor_value: str
    haha_score: float
    competitor_score: float
    winner: str
    notes: Optional[str] = None


class ProductComparisonCreate(ProductComparisonBase):
    pass


class ProductComparisonResponse(ProductComparisonBase):
    id: int
    battle_card_id: int
    
    class Config:
        from_attributes = True


class BattleCardBase(BaseModel):
    title: str
    target_competitor: str
    target_region: str
    haha_product: Optional[str] = None
    comparison_dimensions: Optional[List[str]] = None
    
    haha_advantages: Optional[List[str]] = None
    haha_disadvantages: Optional[List[str]] = None
    competitor_advantages: Optional[List[str]] = None
    competitor_disadvantages: Optional[List[str]] = None
    
    advantage_scripts: Optional[Dict[str, str]] = None
    weakness_responses: Optional[Dict[str, str]] = None
    
    product_optimization: Optional[str] = None
    next_gen_definition: Optional[str] = None
    
    swot_data: Optional[Dict[str, Any]] = None
    radar_data: Optional[Dict[str, Any]] = None


class BattleCardCreate(BattleCardBase):
    comparisons: Optional[List[ProductComparisonCreate]] = None


class BattleCardResponse(BattleCardBase):
    id: int
    created_by: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    comparisons: Optional[List[ProductComparisonResponse]] = None
    
    class Config:
        from_attributes = True


class BattleCardGenerateRequest(BaseModel):
    competitor_name: str
    region: str
    haha_product: Optional[str] = None
    dimensions: Optional[List[str]] = None
    ai_model: str = "gpt-4o"
