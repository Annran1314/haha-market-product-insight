from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, File
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import pandas as pd
import io

from app.core.database import get_db
from app.schemas.sentiment import (
    SentimentDataCreate,
    SentimentDataResponse,
    SentimentAnalysisResponse,
    SentimentDashboard
)
from app.models.sentiment import SentimentData, SentimentAnalysis
from app.services.ai.sentiment_analyzer import SentimentAnalyzer
from app.core.config import settings

router = APIRouter()
sentiment_analyzer = SentimentAnalyzer()


@router.get("/platforms")
async def get_platforms():
    """获取支持的平台"""
    return {
        "overseas": settings.OVERSEAS_PLATFORMS,
        "domestic": settings.DOMESTIC_PLATFORMS
    }


@router.get("/data", response_model=List[SentimentDataResponse])
async def list_analysis_data(
    platform: Optional[str] = None,
    region: Optional[str] = None,
    days: int = Query(default=7, ge=1, le=90),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取分析数据列表 - 支持分页"""
    query = db.query(SentimentData)
    
    if platform:
        query = query.filter(SentimentData.platform == platform)
    if region:
        query = query.filter(SentimentData.region == region)
    
    start_date = datetime.now() - timedelta(days=days)
    query = query.filter(SentimentData.created_at >= start_date)
    
    # 获取总数
    total = query.count()
    
    # 应用分页
    offset = (page - 1) * page_size
    items = query.order_by(SentimentData.created_at.desc()).offset(offset).limit(page_size).all()
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size
    }


@router.post("/data", response_model=SentimentDataResponse)
async def create_analysis_data(
    data: SentimentDataCreate,
    db: Session = Depends(get_db)
):
    """创建分析数据"""
    db_data = SentimentData(**data.dict())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data


@router.post("/upload")
async def upload_analysis_file(
    file: UploadFile = File(...),
    platform: str = "manual",
    region: str = "",
    db: Session = Depends(get_db)
):
    """上传分析数据文件 (Excel/CSV)"""
    try:
        content = await file.read()
        
        # 根据文件类型读取
        if file.filename.endswith('.csv'):
            df = pd.read_csv(io.StringIO(content.decode('utf-8')))
        elif file.filename.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(io.BytesIO(content))
        else:
            raise HTTPException(status_code=400, detail="不支持的文件格式")
        
        # 保存数据
        created_count = 0
        for _, row in df.iterrows():
            sentiment_data = SentimentData(
                platform=platform,
                region=region,
                content=str(row.get('content', row.get('text', ''))),
                author=str(row.get('author', '')),
                post_url=str(row.get('url', '')),
                engagement_score=float(row.get('engagement', 0)) if pd.notna(row.get('engagement')) else None
            )
            db.add(sentiment_data)
            created_count += 1
        
        db.commit()
        
        return {
            "message": f"成功导入 {created_count} 条数据",
            "filename": file.filename
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"文件处理失败: {str(e)}")


@router.post("/analyze")
async def analyze_data(
    data_ids: List[int],
    aspects: Optional[List[str]] = None,
    use_ai: bool = True,
    db: Session = Depends(get_db)
):
    """
    对数据进行AI分析
    
    - data_ids: 要分析的数据ID列表
    - aspects: 分析维度 (如: ["稳定性", "外观", "维护便利性"])
    - use_ai: 是否使用AI增强分析
    """
    # 获取数据
    sentiment_data_list = db.query(SentimentData).filter(
        SentimentData.id.in_(data_ids)
    ).all()
    
    if not sentiment_data_list:
        raise HTTPException(status_code=404, detail="未找到数据")
    
    texts = [d.content for d in sentiment_data_list]
    
    # 执行分析
    try:
        analysis_result = await sentiment_analyzer.analyze(
            texts=texts,
            aspects=aspects,
            use_ai=use_ai
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"分析失败: {str(e)}")
    
    # 保存分析结果
    for data in sentiment_data_list:
        analysis = SentimentAnalysis(
            sentiment_data_id=data.id,
            aspect_scores=analysis_result.get("aspect_scores"),
            overall_sentiment=analysis_result.get("overall_sentiment"),
            mentioned_brands=list(analysis_result.get("mentioned_brands", {}).keys()),
            summary=analysis_result.get("summary", "")
        )
        db.add(analysis)
    
    db.commit()
    
    return analysis_result


@router.get("/dashboard", response_model=SentimentDashboard)
async def get_analysis_dashboard(
    region: str,
    platform: Optional[str] = None,
    days: int = Query(default=30, ge=1, le=90),
    db: Session = Depends(get_db)
):
    """获取AI分析仪表盘数据"""
    # 基础查询
    query = db.query(SentimentData).filter(SentimentData.region == region)
    
    if platform:
        query = query.filter(SentimentData.platform == platform)
    
    start_date = datetime.now() - timedelta(days=days)
    query = query.filter(SentimentData.created_at >= start_date)
    
    data_list = query.all()
    
    if not data_list:
        return SentimentDashboard(
            region=region,
            platform=platform,
            date_range=f"{days}d",
            overall_score=0,
            aspect_breakdown={},
            brand_comparison={},
            trend_data=[]
        )
    
    # 获取分析结果
    data_ids = [d.id for d in data_list]
    analyses = db.query(SentimentAnalysis).filter(
        SentimentAnalysis.sentiment_data_id.in_(data_ids)
    ).all()
    
    # 计算整体得分
    overall_scores = [a.overall_sentiment for a in analyses if a.overall_sentiment is not None]
    avg_score = sum(overall_scores) / len(overall_scores) if overall_scores else 0
    
    # 维度分析
    aspect_scores = {}
    for analysis in analyses:
        if analysis.aspect_scores:
            for aspect, score in analysis.aspect_scores.items():
                if aspect not in aspect_scores:
                    aspect_scores[aspect] = []
                aspect_scores[aspect].append(score)
    
    aspect_breakdown = {
        aspect: round(sum(scores) / len(scores), 2)
        for aspect, scores in aspect_scores.items()
    }
    
    # 品牌对比
    brand_mentions = {}
    for analysis in analyses:
        if analysis.mentioned_brands:
            for brand in analysis.mentioned_brands:
                if brand not in brand_mentions:
                    brand_mentions[brand] = {"count": 0, "sentiment_sum": 0}
                brand_mentions[brand]["count"] += 1
                brand_mentions[brand]["sentiment_sum"] += analysis.overall_sentiment or 0
    
    brand_comparison = {
        brand: round(data["sentiment_sum"] / data["count"], 2) if data["count"] > 0 else 0
        for brand, data in brand_mentions.items()
    }
    
    # 趋势数据 (按天聚合)
    trend_data = []
    for i in range(days):
        date = datetime.now() - timedelta(days=i)
        day_data = [d for d in data_list if d.created_at.date() == date.date()]
        if day_data:
            day_analyses = [a for a in analyses if a.sentiment_data_id in [d.id for d in day_data]]
            day_scores = [a.overall_sentiment for a in day_analyses if a.overall_sentiment is not None]
            trend_data.append({
                "date": date.strftime("%Y-%m-%d"),
                "score": round(sum(day_scores) / len(day_scores), 2) if day_scores else 0,
                "count": len(day_data)
            })
    
    return SentimentDashboard(
        region=region,
        platform=platform,
        date_range=f"{days}d",
        overall_score=round(avg_score, 2),
        aspect_breakdown=aspect_breakdown,
        brand_comparison=brand_comparison,
        trend_data=list(reversed(trend_data))
    )


@router.get("/analyses", response_model=List[SentimentAnalysisResponse])
async def list_analyses(
    data_id: Optional[int] = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取AI分析结果列表 - 支持分页"""
    query = db.query(SentimentAnalysis)
    
    if data_id:
        query = query.filter(SentimentAnalysis.sentiment_data_id == data_id)
    
    # 获取总数
    total = query.count()
    
    # 应用分页
    offset = (page - 1) * page_size
    items = query.order_by(SentimentAnalysis.created_at.desc()).offset(offset).limit(page_size).all()
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size
    }


@router.delete("/data/{data_id}")
async def delete_analysis_data(data_id: int, db: Session = Depends(get_db)):
    """删除分析数据"""
    data = db.query(SentimentData).filter(SentimentData.id == data_id).first()
    if not data:
        raise HTTPException(status_code=404, detail="数据不存在")
    
    # 删除关联的分析结果
    db.query(SentimentAnalysis).filter(SentimentAnalysis.sentiment_data_id == data_id).delete()
    
    db.delete(data)
    db.commit()
    return {"message": "删除成功"}
