from typing import Dict, Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta

from app.core.database import get_db
from app.core.cache import cache, get_cache_key, CACHE_TTLS
from app.models.market_intelligence import MarketIntelligence, MarketReport
from app.models.sentiment import SentimentData, SentimentAnalysis
from app.models.competitor import Competitor, CompetitorChange, CompetitorProduct
from app.models.battle_card import BattleCard
from app.core.config import settings

router = APIRouter()


@router.get("/overview")
async def get_dashboard_overview(db: Session = Depends(get_db)):
    """获取仪表盘概览数据 - 带缓存"""
    
    cache_key = get_cache_key("dash", "overview")
    cached = cache.get(cache_key)
    if cached:
        return cached
    
    stats = {
        "total_intelligence": db.query(MarketIntelligence).count(),
        "total_sentiment_data": db.query(SentimentData).count(),
        "active_competitors": db.query(Competitor).filter(Competitor.is_active == True).count(),
        "total_battle_cards": db.query(BattleCard).count(),
        "pending_changes": db.query(CompetitorChange).filter(CompetitorChange.is_read == False).count()
    }
    
    last_7_days = datetime.now() - timedelta(days=7)
    
    recent_trends = {
        "new_intelligence": db.query(MarketIntelligence).filter(
            MarketIntelligence.created_at >= last_7_days
        ).count(),
        "new_sentiment": db.query(SentimentData).filter(
            SentimentData.created_at >= last_7_days
        ).count(),
        "new_changes": db.query(CompetitorChange).filter(
            CompetitorChange.detected_at >= last_7_days
        ).count()
    }
    
    region_distribution = db.query(
        MarketIntelligence.region,
        func.count(MarketIntelligence.id)
    ).group_by(MarketIntelligence.region).all()
    
    competitor_activity = []
    for competitor_name in settings.COMPETITORS[:5]:
        change_count = db.query(CompetitorChange).join(Competitor).filter(
            Competitor.name == competitor_name,
            CompetitorChange.detected_at >= last_7_days
        ).count()
        competitor_activity.append({
            "name": competitor_name,
            "changes_7d": change_count
        })
    
    result = {
        "stats": stats,
        "recent_trends": recent_trends,
        "region_distribution": [
            {"region": r, "count": c} for r, c in region_distribution
        ],
        "competitor_activity": competitor_activity,
        "last_updated": datetime.now().isoformat()
    }
    
    cache.set(cache_key, result, CACHE_TTLS.get('dashboard_overview', 60))
    
    return result


@router.get("/sentiment-trend")
async def get_sentiment_trend(
    days: int = 30,
    db: Session = Depends(get_db)
):
    """获取情感趋势数据 - 带缓存"""
    
    cache_key = get_cache_key("dash", "sentiment_trend", days=days)
    cached = cache.get(cache_key)
    if cached:
        return cached
    
    start_date = datetime.now() - timedelta(days=days)
    
    daily_sentiment = db.query(
        func.date(SentimentData.created_at).label('date'),
        func.avg(SentimentAnalysis.overall_sentiment).label('avg_sentiment'),
        func.count(SentimentData.id).label('count')
    ).join(SentimentAnalysis).filter(
        SentimentData.created_at >= start_date
    ).group_by(
        func.date(SentimentData.created_at)
    ).order_by('date').all()
    
    result = {
        "trend": [
            {
                "date": str(d.date),
                "sentiment": round(float(d.avg_sentiment), 2) if d.avg_sentiment else 0,
                "count": d.count
            }
            for d in daily_sentiment
        ]
    }
    
    cache.set(cache_key, result, CACHE_TTLS.get('dashboard_charts', 300))
    
    return result


@router.get("/region-comparison")
async def get_region_comparison(db: Session = Depends(get_db)):
    """获取地区对比数据 - 带缓存"""
    
    cache_key = get_cache_key("dash", "region_comparison")
    cached = cache.get(cache_key)
    if cached:
        return cached
    
    region_data = []
    
    for region in settings.REGIONS:
        intel_count = db.query(MarketIntelligence).filter(
            MarketIntelligence.region == region
        ).count()
        
        sentiment_count = db.query(SentimentData).filter(
            SentimentData.region == region
        ).count()
        
        avg_sentiment = db.query(func.avg(SentimentAnalysis.overall_sentiment)).join(
            SentimentData
        ).filter(SentimentData.region == region).scalar()
        
        region_data.append({
            "region": region,
            "intelligence_count": intel_count,
            "sentiment_count": sentiment_count,
            "avg_sentiment": round(float(avg_sentiment), 2) if avg_sentiment else 0
        })
    
    result = {"regions": region_data}
    
    cache.set(cache_key, result, CACHE_TTLS.get('dashboard_charts', 300))
    
    return result


@router.get("/competitor-matrix")
async def get_competitor_matrix(db: Session = Depends(get_db)):
    """获取竞品矩阵数据 (用于SWOT图)"""
    
    competitors = db.query(Competitor).filter(Competitor.is_active == True).all()
    
    matrix_data = []
    for comp in competitors:
        # 计算能力评分 (基于产品数量和变更频率)
        product_count = db.query(func.count()).filter(
            CompetitorProduct.competitor_id == comp.id
        ).scalar()
        
        recent_changes = db.query(func.count()).filter(
            CompetitorChange.competitor_id == comp.id,
            CompetitorChange.detected_at >= datetime.now() - timedelta(days=30)
        ).scalar()
        
        matrix_data.append({
            "name": comp.name,
            "region": comp.region,
            "product_count": product_count or 0,
            "activity_score": recent_changes or 0,
            "strengths_count": len(comp.strengths) if comp.strengths else 0,
            "weaknesses_count": len(comp.weaknesses) if comp.weaknesses else 0
        })
    
    return {"competitors": matrix_data}


@router.get("/recent-alerts")
async def get_recent_alerts(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """获取近期预警信息"""
    
    alerts = []
    
    # 竞品变更预警
    recent_changes = db.query(CompetitorChange).filter(
        CompetitorChange.is_read == False
    ).order_by(CompetitorChange.detected_at.desc()).limit(limit).all()
    
    for change in recent_changes:
        competitor = db.query(Competitor).filter(Competitor.id == change.competitor_id).first()
        alerts.append({
            "type": "competitor_change",
            "level": "high" if change.change_type == "price" else "medium",
            "title": f"{competitor.name if competitor else 'Unknown'} 发生{change.change_type}变更",
            "description": f"{change.field_name}: {change.old_value} → {change.new_value}",
            "time": change.detected_at.isoformat(),
            "id": change.id
        })
    
    # 情感异常预警
    negative_sentiment = db.query(SentimentData).join(SentimentAnalysis).filter(
        SentimentAnalysis.overall_sentiment < -0.5
    ).order_by(SentimentData.created_at.desc()).limit(5).all()
    
    for sentiment in negative_sentiment:
        analysis = db.query(SentimentAnalysis).filter(
            SentimentAnalysis.sentiment_data_id == sentiment.id
        ).first()
        
        if analysis:
            alerts.append({
                "type": "negative_sentiment",
                "level": "medium",
                "title": f"{sentiment.platform} 发现负面舆情",
                "description": analysis.summary[:100] if analysis.summary else "负面情感内容",
                "time": sentiment.created_at.isoformat(),
                "id": sentiment.id
            })
    
    # 按时间排序
    alerts.sort(key=lambda x: x["time"], reverse=True)
    
    return {"alerts": alerts[:limit]}


@router.get("/platform-distribution")
async def get_platform_distribution(db: Session = Depends(get_db)):
    """获取舆情平台分布"""
    
    platform_stats = db.query(
        SentimentData.platform,
        func.count(SentimentData.id),
        func.avg(SentimentAnalysis.overall_sentiment)
    ).join(SentimentAnalysis).group_by(SentimentData.platform).all()
    
    return {
        "platforms": [
            {
                "name": p,
                "count": c,
                "avg_sentiment": round(float(s), 2) if s else 0
            }
            for p, c, s in platform_stats
        ]
    }


@router.get("/ai-usage-stats")
async def get_ai_usage_stats(db: Session = Depends(get_db)):
    """获取AI使用统计"""
    
    # 各模型使用次数
    model_usage = db.query(
        MarketReport.ai_model,
        func.count(MarketReport.id)
    ).group_by(MarketReport.ai_model).all()
    
    # 近期报告生成趋势
    last_30_days = datetime.now() - timedelta(days=30)
    daily_reports = db.query(
        func.date(MarketReport.created_at).label('date'),
        func.count(MarketReport.id).label('count')
    ).filter(
        MarketReport.created_at >= last_30_days
    ).group_by('date').order_by('date').all()
    
    return {
        "model_usage": [
            {"model": m, "count": c} for m, c in model_usage
        ],
        "daily_reports": [
            {"date": str(d), "count": c} for d, c in daily_reports
        ]
    }
