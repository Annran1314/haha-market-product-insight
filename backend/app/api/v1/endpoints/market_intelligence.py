from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.core.database import get_db
from app.schemas.market_intelligence import (
    MarketIntelligenceCreate,
    MarketIntelligenceResponse,
    MarketReportCreate,
    MarketReportResponse,
    MarketAnalysisRequest,
    PaginatedResponse
)
from app.models.market_intelligence import MarketIntelligence, MarketReport
from app.services.ai.analyzer import AIAnalyzer
from app.core.config import settings

router = APIRouter()
ai_analyzer = AIAnalyzer()


@router.get("/regions", response_model=List[str])
async def get_regions():
    """获取支持的地区列表"""
    return settings.REGIONS


@router.get("/intelligence", response_model=PaginatedResponse[MarketIntelligenceResponse])
async def list_intelligence(
    region: Optional[str] = None,
    source_type: Optional[str] = None,
    days: int = Query(default=30, ge=1, le=365),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取市场情报列表 - 支持分页"""
    query = db.query(MarketIntelligence)
    
    if region:
        query = query.filter(MarketIntelligence.region == region)
    if source_type:
        query = query.filter(MarketIntelligence.source_type == source_type)
    
    # 时间过滤
    start_date = datetime.now() - timedelta(days=days)
    query = query.filter(MarketIntelligence.created_at >= start_date)
    
    # 获取总数
    total = query.count()
    
    # 应用分页
    offset = (page - 1) * page_size
    items = query.order_by(MarketIntelligence.created_at.desc()).offset(offset).limit(page_size).all()
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size
    }


@router.post("/intelligence", response_model=MarketIntelligenceResponse)
async def create_intelligence(
    data: MarketIntelligenceCreate,
    db: Session = Depends(get_db)
):
    """创建市场情报"""
    db_intelligence = MarketIntelligence(**data.dict())
    db.add(db_intelligence)
    db.commit()
    db.refresh(db_intelligence)
    return db_intelligence


@router.post("/analyze", response_model=MarketReportResponse)
async def analyze_market(
    request: MarketAnalysisRequest,
    db: Session = Depends(get_db)
):
    """
    AI分析市场趋势
    
    - region: 目标地区
    - ai_model: AI模型 (gpt-4o, gpt-4o-mini, claude-3-5-sonnet, claude-3-haiku)
    - custom_prompt: 自定义提示词
    """
    # 获取该地区近期情报
    start_date = datetime.now() - timedelta(days=30)
    intelligence_list = db.query(MarketIntelligence).filter(
        MarketIntelligence.region == request.region,
        MarketIntelligence.created_at >= start_date
    ).all()
    
    # 准备分析数据
    analysis_data = {
        "region": request.region,
        "industry_news": [i.content for i in intelligence_list if i.source_type == "news"][:10],
        "policy_changes": [i.content for i in intelligence_list if i.source_type == "policy"][:5],
        "competitor_moves": [i.content for i in intelligence_list if i.source_type == "competitor"][:10]
    }
    
    # 调用AI分析
    try:
        analysis_result = await ai_analyzer.analyze_market_trends(
            data=analysis_data,
            model=request.ai_model,
            custom_prompt=request.custom_prompt
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI分析失败: {str(e)}")
    
    # 保存报告
    report_data = {
        "region": request.region,
        "ai_model": request.ai_model,
        "prompt_template": request.custom_prompt or "default",
        "trend_analysis": analysis_result.get("trend_analysis", ""),
        "action_recommendations": analysis_result.get("action_recommendations", ""),
        "risk_assessment": analysis_result.get("risk_assessment", ""),
        "opportunities": analysis_result.get("opportunities", ""),
        "findings": analysis_result.get("findings", {}),
        "optimization": analysis_result.get("optimization", ""),
        "next_gen_definition": analysis_result.get("next_gen_definition", "")
    }
    
    db_report = MarketReport(**report_data)
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    
    return db_report


@router.get("/reports", response_model=List[MarketReportResponse])
async def list_reports(
    region: Optional[str] = None,
    days: int = Query(default=30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """获取AI分析报告列表"""
    query = db.query(MarketReport)
    
    if region:
        query = query.filter(MarketReport.region == region)
    
    start_date = datetime.now() - timedelta(days=days)
    query = query.filter(MarketReport.created_at >= start_date)
    
    return query.order_by(MarketReport.created_at.desc()).all()


@router.get("/reports/{report_id}", response_model=MarketReportResponse)
async def get_report(report_id: int, db: Session = Depends(get_db)):
    """获取单个报告详情"""
    report = db.query(MarketReport).filter(MarketReport.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="报告不存在")
    return report


@router.delete("/intelligence/{intelligence_id}")
async def delete_intelligence(intelligence_id: int, db: Session = Depends(get_db)):
    """删除市场情报"""
    intelligence = db.query(MarketIntelligence).filter(MarketIntelligence.id == intelligence_id).first()
    if not intelligence:
        raise HTTPException(status_code=404, detail="情报不存在")
    
    db.delete(intelligence)
    db.commit()
    return {"message": "删除成功"}
