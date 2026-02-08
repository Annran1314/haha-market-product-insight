from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import datetime

from app.core.database import get_db
from app.schemas.battle_card import (
    BattleCardCreate,
    BattleCardResponse,
    BattleCardGenerateRequest,
    ProductComparisonCreate
)
from app.models.battle_card import BattleCard, ProductComparison
from app.models.competitor import Competitor, CompetitorProduct
from app.services.ai.analyzer import AIAnalyzer

router = APIRouter()
ai_analyzer = AIAnalyzer()


@router.get("", response_model=List[BattleCardResponse])
async def list_battle_cards(
    target_competitor: Optional[str] = None,
    target_region: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """获取Battle Card列表"""
    query = db.query(BattleCard)
    
    if target_competitor:
        query = query.filter(BattleCard.target_competitor == target_competitor)
    if target_region:
        query = query.filter(BattleCard.target_region == target_region)
    
    return query.order_by(BattleCard.updated_at.desc()).all()


@router.post("", response_model=BattleCardResponse)
async def create_battle_card(
    data: BattleCardCreate,
    db: Session = Depends(get_db)
):
    """创建Battle Card"""
    db_card = BattleCard(**data.dict(exclude={"comparisons"}))
    
    if data.comparisons:
        for comp_data in data.comparisons:
            comparison = ProductComparison(**comp_data.dict())
            db_card.comparisons.append(comparison)
    
    db.add(db_card)
    db.commit()
    db.refresh(db_card)
    return db_card


@router.get("/{card_id}", response_model=BattleCardResponse)
async def get_battle_card(card_id: int, db: Session = Depends(get_db)):
    """获取Battle Card详情"""
    card = db.query(BattleCard).filter(BattleCard.id == card_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Battle Card不存在")
    return card


@router.put("/{card_id}", response_model=BattleCardResponse)
async def update_battle_card(
    card_id: int,
    data: BattleCardCreate,
    db: Session = Depends(get_db)
):
    """更新Battle Card"""
    card = db.query(BattleCard).filter(BattleCard.id == card_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Battle Card不存在")
    
    for key, value in data.dict(exclude={"comparisons"}).items():
        setattr(card, key, value)
    
    card.updated_at = datetime.now()
    db.commit()
    db.refresh(card)
    return card


@router.delete("/{card_id}")
async def delete_battle_card(card_id: int, db: Session = Depends(get_db)):
    """删除Battle Card"""
    card = db.query(BattleCard).filter(BattleCard.id == card_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Battle Card不存在")
    
    db.delete(card)
    db.commit()
    
    return {"message": "删除成功"}


@router.post("/generate")
async def generate_battle_card(
    request: BattleCardGenerateRequest,
    db: Session = Depends(get_db)
):
    """
    AI生成Battle Card
    
    - competitor_name: 竞品名称
    - region: 目标地区
    - haha_product: HAHA产品名称 (可选)
    - dimensions: 对比维度 (可选)
    - ai_model: AI模型
    """
    # 获取竞品信息
    competitor = db.query(Competitor).filter(
        Competitor.name == request.competitor_name
    ).first()
    
    if not competitor:
        raise HTTPException(status_code=404, detail="竞品不存在")
    
    # 获取竞品产品
    competitor_products = db.query(CompetitorProduct).filter(
        CompetitorProduct.competitor_id == competitor.id
    ).all()
    
    # 准备数据
    competitor_data = {
        "name": competitor.name,
        "description": competitor.description,
        "products": [
            {
                "name": p.name,
                "specifications": p.specifications,
                "pricing": p.pricing
            }
            for p in competitor_products[:3]  # 限制数量
        ],
        "strengths": competitor.strengths or [],
        "weaknesses": competitor.weaknesses or []
    }
    
    # HAHA产品数据 (示例)
    haha_data = {
        "product_name": request.haha_product or "HAHA标准产品",
        "strengths": ["技术创新", "售后服务", "本地化支持"],
        "specifications": {
            "屏幕尺寸": "21.5寸",
            "支付方式": "全渠道支付",
            "制冷系统": "智能温控"
        }
    }
    
    # 调用AI生成
    try:
        ai_result = await ai_analyzer.generate_battle_card(
            competitor_data=competitor_data,
            haha_data=haha_data,
            model=request.ai_model
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI生成失败: {str(e)}")
    
    # 创建Battle Card
    battle_card_data = {
        "title": f"HAHA vs {request.competitor_name} - {request.region}",
        "target_competitor": request.competitor_name,
        "target_region": request.region,
        "haha_product": request.haha_product,
        "comparison_dimensions": request.dimensions or ["价格", "功能", "稳定性", "售后"],
        "haha_advantages": ai_result.get("haha_advantages", []),
        "haha_disadvantages": ai_result.get("haha_disadvantages", []),
        "competitor_advantages": ai_result.get("competitor_advantages", []),
        "competitor_disadvantages": ai_result.get("competitor_disadvantages", []),
        "advantage_scripts": ai_result.get("advantage_scripts", {}),
        "weakness_responses": ai_result.get("weakness_responses", {}),
        "product_optimization": ai_result.get("product_optimization", ""),
        "next_gen_definition": ai_result.get("next_gen_definition", "")
    }
    
    db_card = BattleCard(**battle_card_data)
    db.add(db_card)
    db.commit()
    db.refresh(db_card)
    
    return db_card


@router.get("/{card_id}/radar-data")
async def get_radar_data(card_id: int, db: Session = Depends(get_db)):
    """获取雷达图数据"""
    card = db.query(BattleCard).filter(BattleCard.id == card_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Battle Card不存在")
    
    # 从对比数据构建雷达图
    comparisons = card.comparisons
    
    dimensions = []
    haha_scores = []
    competitor_scores = []
    
    for comp in comparisons:
        dimensions.append(comp.dimension)
        haha_scores.append(comp.haha_score)
        competitor_scores.append(comp.competitor_score)
    
    return {
        "dimensions": dimensions,
        "datasets": [
            {
                "label": "HAHA",
                "data": haha_scores,
                "backgroundColor": "rgba(54, 162, 235, 0.2)",
                "borderColor": "rgba(54, 162, 235, 1)"
            },
            {
                "label": card.target_competitor,
                "data": competitor_scores,
                "backgroundColor": "rgba(255, 99, 132, 0.2)",
                "borderColor": "rgba(255, 99, 132, 1)"
            }
        ]
    }


@router.get("/{card_id}/swot-data")
async def get_swot_data(card_id: int, db: Session = Depends(get_db)):
    """获取SWOT象限图数据"""
    card = db.query(BattleCard).filter(BattleCard.id == card_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Battle Card不存在")
    
    return {
        "haha": {
            "strengths": card.haha_advantages or [],
            "weaknesses": card.haha_disadvantages or []
        },
        "competitor": {
            "name": card.target_competitor,
            "strengths": card.competitor_advantages or [],
            "weaknesses": card.competitor_disadvantages or []
        }
    }


@router.post("/{card_id}/comparisons")
async def add_comparison(
    card_id: int,
    data: ProductComparisonCreate,
    db: Session = Depends(get_db)
):
    """添加产品对比项"""
    card = db.query(BattleCard).filter(BattleCard.id == card_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="Battle Card不存在")
    
    comparison = ProductComparison(**data.dict(), battle_card_id=card_id)
    db.add(comparison)
    db.commit()
    db.refresh(comparison)
    
    return comparison
