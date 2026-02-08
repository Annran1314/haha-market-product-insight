from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.core.database import get_db
from app.schemas.competitor import (
    CompetitorCreate,
    CompetitorResponse,
    CompetitorProductCreate,
    CompetitorProductResponse,
    CompetitorChangeResponse,
    CompetitorMonitorConfig
)
from app.models.competitor import Competitor, CompetitorProduct, CompetitorChange
from app.core.config import settings

router = APIRouter()


@router.get("/list", response_model=List[str])
async def get_competitor_list():
    """获取重点监控竞品列表"""
    return settings.COMPETITORS


@router.get("", response_model=List[CompetitorResponse])
async def list_competitors(
    region: Optional[str] = None,
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """获取竞品列表"""
    query = db.query(Competitor)
    
    if region:
        query = query.filter(Competitor.region == region)
    if is_active is not None:
        query = query.filter(Competitor.is_active == is_active)
    
    return query.all()


@router.post("", response_model=CompetitorResponse)
async def create_competitor(
    data: CompetitorCreate,
    db: Session = Depends(get_db)
):
    """创建竞品"""
    db_competitor = Competitor(**data.dict())
    db.add(db_competitor)
    db.commit()
    db.refresh(db_competitor)
    return db_competitor


@router.get("/{competitor_id}", response_model=CompetitorResponse)
async def get_competitor(competitor_id: int, db: Session = Depends(get_db)):
    """获取竞品详情"""
    competitor = db.query(Competitor).filter(Competitor.id == competitor_id).first()
    if not competitor:
        raise HTTPException(status_code=404, detail="竞品不存在")
    return competitor


@router.put("/{competitor_id}", response_model=CompetitorResponse)
async def update_competitor(
    competitor_id: int,
    data: CompetitorCreate,
    db: Session = Depends(get_db)
):
    """更新竞品信息"""
    competitor = db.query(Competitor).filter(Competitor.id == competitor_id).first()
    if not competitor:
        raise HTTPException(status_code=404, detail="竞品不存在")
    
    for key, value in data.dict().items():
        setattr(competitor, key, value)
    
    competitor.updated_at = datetime.now()
    db.commit()
    db.refresh(competitor)
    return competitor


# 产品管理
@router.get("/{competitor_id}/products", response_model=List[CompetitorProductResponse])
async def list_competitor_products(
    competitor_id: int,
    category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """获取竞品产品列表"""
    query = db.query(CompetitorProduct).filter(
        CompetitorProduct.competitor_id == competitor_id
    )
    
    if category:
        query = query.filter(CompetitorProduct.category == category)
    
    return query.order_by(CompetitorProduct.updated_at.desc()).all()


@router.post("/{competitor_id}/products", response_model=CompetitorProductResponse)
async def create_competitor_product(
    competitor_id: int,
    data: CompetitorProductCreate,
    db: Session = Depends(get_db)
):
    """创建竞品产品"""
    # 检查竞品是否存在
    competitor = db.query(Competitor).filter(Competitor.id == competitor_id).first()
    if not competitor:
        raise HTTPException(status_code=404, detail="竞品不存在")
    
    db_product = CompetitorProduct(**data.dict(), competitor_id=competitor_id)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


@router.put("/{competitor_id}/products/{product_id}", response_model=CompetitorProductResponse)
async def update_competitor_product(
    competitor_id: int,
    product_id: int,
    data: CompetitorProductCreate,
    db: Session = Depends(get_db)
):
    """更新竞品产品"""
    product = db.query(CompetitorProduct).filter(
        CompetitorProduct.id == product_id,
        CompetitorProduct.competitor_id == competitor_id
    ).first()
    
    if not product:
        raise HTTPException(status_code=404, detail="产品不存在")
    
    # 检测变更
    old_specs = product.specifications or {}
    new_specs = data.specifications or {}
    
    # 记录变更
    for key in set(old_specs.keys()) | set(new_specs.keys()):
        if old_specs.get(key) != new_specs.get(key):
            change = CompetitorChange(
                competitor_id=competitor_id,
                change_type="spec",
                field_name=f"product:{product.name}:{key}",
                old_value=str(old_specs.get(key)),
                new_value=str(new_specs.get(key))
            )
            db.add(change)
    
    for key, value in data.dict().items():
        setattr(product, key, value)
    
    product.updated_at = datetime.now()
    db.commit()
    db.refresh(product)
    return product


@router.delete("/{competitor_id}/products/{product_id}")
async def delete_competitor_product(
    competitor_id: int,
    product_id: int,
    db: Session = Depends(get_db)
):
    """删除竞品产品"""
    product = db.query(CompetitorProduct).filter(
        CompetitorProduct.id == product_id,
        CompetitorProduct.competitor_id == competitor_id
    ).first()
    
    if not product:
        raise HTTPException(status_code=404, detail="产品不存在")
    
    # 记录删除变更
    change = CompetitorChange(
        competitor_id=competitor_id,
        change_type="product",
        field_name=f"product:{product.name}",
        old_value="exists",
        new_value="deleted"
    )
    db.add(change)
    
    db.delete(product)
    db.commit()
    return {"message": "删除成功"}


# 变更追踪
@router.get("/{competitor_id}/changes", response_model=List[CompetitorChangeResponse])
async def list_competitor_changes(
    competitor_id: int,
    change_type: Optional[str] = None,
    is_read: Optional[bool] = None,
    days: int = Query(default=30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """获取竞品变更记录"""
    query = db.query(CompetitorChange).filter(
        CompetitorChange.competitor_id == competitor_id
    )
    
    if change_type:
        query = query.filter(CompetitorChange.change_type == change_type)
    if is_read is not None:
        query = query.filter(CompetitorChange.is_read == is_read)
    
    start_date = datetime.now() - timedelta(days=days)
    query = query.filter(CompetitorChange.detected_at >= start_date)
    
    return query.order_by(CompetitorChange.detected_at.desc()).all()


@router.post("/{competitor_id}/changes/{change_id}/read")
async def mark_change_as_read(
    competitor_id: int,
    change_id: int,
    db: Session = Depends(get_db)
):
    """标记变更为已读"""
    change = db.query(CompetitorChange).filter(
        CompetitorChange.id == change_id,
        CompetitorChange.competitor_id == competitor_id
    ).first()
    
    if not change:
        raise HTTPException(status_code=404, detail="变更记录不存在")
    
    change.is_read = True
    db.commit()
    
    return {"message": "已标记为已读"}


@router.get("/{competitor_id}/swot")
async def get_competitor_swot(
    competitor_id: int,
    db: Session = Depends(get_db)
):
    """获取竞品SWOT分析数据"""
    competitor = db.query(Competitor).filter(Competitor.id == competitor_id).first()
    
    if not competitor:
        raise HTTPException(status_code=404, detail="竞品不存在")
    
    return {
        "competitor": competitor.name,
        "strengths": competitor.strengths or [],
        "weaknesses": competitor.weaknesses or [],
        "opportunities": competitor.opportunities or [],
        "threats": competitor.threats or []
    }


@router.post("/{competitor_id}/monitor-config")
async def update_monitor_config(
    competitor_id: int,
    config: CompetitorMonitorConfig,
    db: Session = Depends(get_db)
):
    """更新监控配置"""
    competitor = db.query(Competitor).filter(Competitor.id == competitor_id).first()
    
    if not competitor:
        raise HTTPException(status_code=404, detail="竞品不存在")
    
    # 这里可以保存监控配置到数据库或缓存
    return {
        "message": "监控配置已更新",
        "config": config.dict()
    }
