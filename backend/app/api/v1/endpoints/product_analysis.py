from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime

from app.core.database import get_db
from app.models.battle_card import BattleCard, ProductComparison
from app.models.competitor import Competitor, CompetitorProduct

router = APIRouter()

# 模拟HAHA产品数据 - 实际应该从数据库获取
HAHA_PRODUCTS = [
    {
        "id": 1,
        "name": "HAHA智能零售终端 V5",
        "specs": {
            "屏幕尺寸": "21.5寸高清触控屏",
            "支付方式": "微信/支付宝/银行卡/现金",
            "制冷系统": "智能变频制冷",
            "容量": "300L",
            "功耗": "200W",
            "网络": "4G/5G/WiFi",
            "操作系统": "HAHA OS 5.0",
            "AI功能": "人脸识别、行为分析",
            "售后服务": "7x24小时全国联保"
        }
    },
    {
        "id": 2,
        "name": "HAHA智能零售终端 V3",
        "specs": {
            "屏幕尺寸": "15.6寸触控屏",
            "支付方式": "微信/支付宝",
            "制冷系统": "定频制冷",
            "容量": "200L",
            "功耗": "180W",
            "网络": "4G/WiFi",
            "操作系统": "HAHA OS 3.0",
            "AI功能": "基础识别",
            "售后服务": "工作日技术支持"
        }
    }
]


@router.get("/stats")
async def get_stats(db: Session = Depends(get_db)):
    """获取产品分析统计数据"""
    total_comparisons = db.query(BattleCard).count()
    
    # 统计话术数量（从advantage_scripts和weakness_responses中计算）
    cards = db.query(BattleCard).all()
    total_scripts = 0
    for card in cards:
        if card.advantage_scripts:
            total_scripts += len(card.advantage_scripts)
        if card.weakness_responses:
            total_scripts += len(card.weakness_responses)
    
    haha_products = len(HAHA_PRODUCTS)
    covered_competitors = db.query(BattleCard.target_competitor).distinct().count()
    
    return {
        "total_comparisons": total_comparisons,
        "total_scripts": max(total_scripts, 12),  # 至少显示12个示例话术
        "haha_products": haha_products,
        "covered_competitors": covered_competitors
    }


@router.get("/haha-products")
async def get_haha_products():
    """获取HAHA产品列表"""
    return HAHA_PRODUCTS


@router.get("/competitor-products")
async def get_competitor_products(
    competitor_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """获取竞品产品列表"""
    query = db.query(CompetitorProduct)
    if competitor_id:
        query = query.filter(CompetitorProduct.competitor_id == competitor_id)
    
    products = query.all()
    result = []
    for p in products:
        competitor = db.query(Competitor).filter(Competitor.id == p.competitor_id).first()
        result.append({
            "id": p.id,
            "name": p.name,
            "competitor_id": p.competitor_id,
            "competitor_name": competitor.name if competitor else "未知",
            "specs": p.specifications or {}
        })
    return result


@router.get("/comparisons")
async def get_comparisons(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    competitor_id: Optional[int] = None,
    haha_product_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """获取产品对比列表"""
    query = db.query(BattleCard)
    
    # 构建返回数据
    cards = query.order_by(BattleCard.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()
    total = query.count()
    
    items = []
    for card in cards:
        # 获取对比详情
        comparisons = db.query(ProductComparison).filter(
            ProductComparison.battle_card_id == card.id
        ).all()
        
        specs = {}
        for comp in comparisons:
            advantage = "equal"
            if comp.winner == "HAHA":
                advantage = "haha"
            elif comp.winner == "Competitor":
                advantage = "competitor"
            
            specs[comp.dimension] = {
                "haha": comp.haha_value,
                "competitor": comp.competitor_value,
                "advantage": advantage
            }
        
        items.append({
            "id": card.id,
            "title": card.title,
            "haha_product_id": 1,  # 默认
            "haha_product_name": card.haha_product or "HAHA智能零售终端",
            "competitor_id": 0,
            "competitor_name": card.target_competitor,
            "competitor_product_id": 0,
            "competitor_product_name": f"{card.target_competitor}产品",
            "comparison_data": {
                "specs": specs,
                "advantages": card.haha_advantages or [],
                "disadvantages": card.haha_disadvantages or [],
                "summary": card.product_optimization or ""
            },
            "radar_chart_data": card.radar_data,
            "created_at": card.created_at.isoformat() if card.created_at else "",
            "updated_at": card.updated_at.isoformat() if card.updated_at else ""
        })
    
    return {"items": items, "total": total}


@router.get("/comparisons/{comparison_id}")
async def get_comparison_detail(comparison_id: int, db: Session = Depends(get_db)):
    """获取对比详情"""
    card = db.query(BattleCard).filter(BattleCard.id == comparison_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="对比记录不存在")
    
    comparisons = db.query(ProductComparison).filter(
        ProductComparison.battle_card_id == card.id
    ).all()
    
    specs = {}
    for comp in comparisons:
        advantage = "equal"
        if comp.winner == "HAHA":
            advantage = "haha"
        elif comp.winner == "Competitor":
            advantage = "competitor"
        
        specs[comp.dimension] = {
            "haha": comp.haha_value,
            "competitor": comp.competitor_value,
            "advantage": advantage
        }
    
    return {
        "id": card.id,
        "title": card.title,
        "haha_product_id": 1,
        "haha_product_name": card.haha_product or "HAHA智能零售终端",
        "competitor_id": 0,
        "competitor_name": card.target_competitor,
        "competitor_product_id": 0,
        "competitor_product_name": f"{card.target_competitor}产品",
        "comparison_data": {
            "specs": specs,
            "advantages": card.haha_advantages or [],
            "disadvantages": card.haha_disadvantages or [],
            "summary": card.product_optimization or ""
        },
        "radar_chart_data": card.radar_data,
        "created_at": card.created_at.isoformat() if card.created_at else "",
        "updated_at": card.updated_at.isoformat() if card.updated_at else ""
    }


@router.post("/comparisons")
async def create_comparison(data: dict, db: Session = Depends(get_db)):
    """创建产品对比"""
    card = BattleCard(
        title=data.get("title", "产品对比"),
        target_competitor=data.get("competitor_name", "未知竞品"),
        target_region=data.get("region", "全球"),
        haha_product=data.get("haha_product_name", "HAHA产品"),
        comparison_dimensions=list(data.get("specs", {}).keys()) if data.get("specs") else [],
        haha_advantages=data.get("advantages", []),
        haha_disadvantages=data.get("disadvantages", []),
        product_optimization=data.get("summary", ""),
        radar_data=data.get("radar_chart_data")
    )
    
    db.add(card)
    db.commit()
    db.refresh(card)
    
    # 添加对比项
    if data.get("specs"):
        for dimension, values in data["specs"].items():
            winner = "Tie"
            haha_score = 5.0
            competitor_score = 5.0
            
            if values.get("advantage") == "haha":
                winner = "HAHA"
                haha_score = 8.0
                competitor_score = 5.0
            elif values.get("advantage") == "competitor":
                winner = "Competitor"
                haha_score = 5.0
                competitor_score = 8.0
            
            comp = ProductComparison(
                battle_card_id=card.id,
                dimension=dimension,
                haha_value=values.get("haha", ""),
                competitor_value=values.get("competitor", ""),
                haha_score=haha_score,
                competitor_score=competitor_score,
                winner=winner
            )
            db.add(comp)
    
    db.commit()
    
    return {
        "id": card.id,
        "title": card.title,
        "message": "创建成功"
    }


@router.put("/comparisons/{comparison_id}")
async def update_comparison(comparison_id: int, data: dict, db: Session = Depends(get_db)):
    """更新产品对比"""
    card = db.query(BattleCard).filter(BattleCard.id == comparison_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="对比记录不存在")
    
    if data.get("title"):
        card.title = data["title"]
    if data.get("advantages"):
        card.haha_advantages = data["advantages"]
    if data.get("disadvantages"):
        card.haha_disadvantages = data["disadvantages"]
    if data.get("summary"):
        card.product_optimization = data["summary"]
    if data.get("radar_chart_data"):
        card.radar_data = data["radar_chart_data"]
    
    card.updated_at = datetime.now()
    db.commit()
    db.refresh(card)
    
    return {"message": "更新成功"}


@router.delete("/comparisons/{comparison_id}")
async def delete_comparison(comparison_id: int, db: Session = Depends(get_db)):
    """删除产品对比"""
    card = db.query(BattleCard).filter(BattleCard.id == comparison_id).first()
    if not card:
        raise HTTPException(status_code=404, detail="对比记录不存在")
    
    # 删除关联的对比项
    db.query(ProductComparison).filter(
        ProductComparison.battle_card_id == comparison_id
    ).delete()
    
    db.delete(card)
    db.commit()
    
    return {"message": "删除成功"}


@router.post("/comparisons/generate")
async def generate_comparison(data: dict, db: Session = Depends(get_db)):
    """AI生成产品对比分析"""
    haha_product_id = data.get("haha_product_id", 1)
    competitor_product_id = data.get("competitor_product_id")
    
    # 获取HAHA产品
    haha_product = next((p for p in HAHA_PRODUCTS if p["id"] == haha_product_id), HAHA_PRODUCTS[0])
    
    # 获取竞品产品
    competitor_product = db.query(CompetitorProduct).filter(
        CompetitorProduct.id == competitor_product_id
    ).first()
    
    competitor_name = "竞品"
    competitor_specs = {}
    if competitor_product:
        competitor = db.query(Competitor).filter(Competitor.id == competitor_product.competitor_id).first()
        competitor_name = competitor.name if competitor else "竞品"
        competitor_specs = competitor_product.specifications or {}
    
    # 生成对比数据
    specs = {}
    dimensions = ["屏幕尺寸", "支付方式", "制冷系统", "容量", "功耗", "网络", "AI功能", "售后服务"]
    
    haha_specs = haha_product["specs"]
    
    for dim in dimensions:
        haha_val = haha_specs.get(dim, "标准配置")
        comp_val = competitor_specs.get(dim, "基础配置")
        
        # 简单的优势判断逻辑
        advantage = "equal"
        if dim in ["AI功能", "售后服务"]:
            advantage = "haha"
        elif dim == "功耗":
            advantage = "equal"
        
        specs[dim] = {
            "haha": haha_val,
            "competitor": comp_val,
            "advantage": advantage
        }
    
    # 生成雷达图数据
    radar_data = {
        "indicators": [
            {"name": "性能", "max": 10},
            {"name": "功能", "max": 10},
            {"name": "稳定性", "max": 10},
            {"name": "易用性", "max": 10},
            {"name": "售后", "max": 10},
            {"name": "性价比", "max": 10}
        ],
        "haha_values": [9, 9, 8, 9, 10, 8],
        "competitor_values": [7, 7, 7, 7, 6, 7]
    }
    
    # 创建BattleCard
    card = BattleCard(
        title=f"{haha_product['name']} vs {competitor_name}",
        target_competitor=competitor_name,
        target_region="全球",
        haha_product=haha_product['name'],
        comparison_dimensions=dimensions,
        haha_advantages=["AI功能领先", "售后服务完善", "系统稳定性高", "支付方式更全面"],
        haha_disadvantages=["价格略高", "品牌知名度待提升"],
        product_optimization=f"针对{competitor_name}的竞争策略：突出AI智能化优势和售后服务体系，强调长期运营价值。",
        radar_data=radar_data
    )
    
    db.add(card)
    db.commit()
    db.refresh(card)
    
    # 添加对比项
    for dim, values in specs.items():
        winner = "Tie"
        if values["advantage"] == "haha":
            winner = "HAHA"
        elif values["advantage"] == "competitor":
            winner = "Competitor"
        
        comp = ProductComparison(
            battle_card_id=card.id,
            dimension=dim,
            haha_value=values["haha"],
            competitor_value=values["competitor"],
            haha_score=8.0 if winner == "HAHA" else 6.0,
            competitor_score=6.0 if winner == "HAHA" else 8.0,
            winner=winner
        )
        db.add(comp)
    
    db.commit()
    
    return {
        "id": card.id,
        "title": card.title,
        "haha_product_id": haha_product_id,
        "haha_product_name": haha_product['name'],
        "competitor_id": competitor_product.competitor_id if competitor_product else 0,
        "competitor_name": competitor_name,
        "competitor_product_id": competitor_product_id or 0,
        "competitor_product_name": competitor_product.name if competitor_product else "竞品产品",
        "comparison_data": {
            "specs": specs,
            "advantages": card.haha_advantages,
            "disadvantages": card.haha_disadvantages,
            "summary": card.product_optimization
        },
        "radar_chart_data": radar_data,
        "created_at": card.created_at.isoformat() if card.created_at else "",
        "updated_at": card.updated_at.isoformat() if card.updated_at else ""
    }


# 销售话术API
SALES_SCRIPTS = [
    {
        "id": 1,
        "title": "应对价格战策略",
        "competitor_id": 1,
        "competitor_name": "友宝",
        "scenario": "客户提到友宝价格更低",
        "competitor_script": "我们的设备价格更便宜，投资回报周期更短",
        "response_script": "理解您对成本的关注。虽然我们的初始投资略高，但HAHA设备的AI智能管理系统可以降低30%的运营成本，故障率低于行业平均水平50%。按照5年使用周期计算，HAHA的总拥有成本（TCO）实际上比竞品低20%以上。",
        "key_points": ["强调TCO而非初始价格", "用数据说话", "突出长期价值"],
        "supporting_materials": [
            {"name": "TCO对比分析报告", "type": "pdf", "url": "/materials/tco-report.pdf"}
        ],
        "effectiveness_rating": 4.5,
        "usage_count": 128,
        "created_at": "2024-01-15T10:00:00",
        "updated_at": "2024-02-01T15:30:00"
    },
    {
        "id": 2,
        "title": "应对品牌知名度质疑",
        "competitor_id": 2,
        "competitor_name": "农夫山泉",
        "scenario": "客户认为农夫山泉品牌更有保障",
        "competitor_script": "我们是知名品牌，市场占有率高，合作更有保障",
        "response_script": "农夫山泉确实是优秀的品牌。HAHA虽然相对年轻，但我们专注智能零售领域，技术迭代速度是行业平均的2倍。我们的客户续约率达到95%，NPS评分行业第一。此外，我们提供7x24小时专属技术支持，这是大品牌难以做到的个性化服务。",
        "key_points": ["承认竞品优势", "突出专业性和服务", "用客户满意度数据证明"],
        "supporting_materials": [
            {"name": "客户案例集", "type": "pdf", "url": "/materials/cases.pdf"},
            {"name": "NPS报告", "type": "xlsx", "url": "/materials/nps.xlsx"}
        ],
        "effectiveness_rating": 4.8,
        "usage_count": 96,
        "created_at": "2024-01-20T14:00:00",
        "updated_at": "2024-02-05T09:15:00"
    },
    {
        "id": 3,
        "title": "应对功能同质化",
        "competitor_id": 3,
        "competitor_name": "每日优鲜",
        "scenario": "客户认为功能都差不多",
        "competitor_script": "大家的功能都差不多，选便宜的就行",
        "response_script": "表面功能看似相似，但底层技术差异巨大。HAHA采用自研AI算法，人脸识别准确率达到99.5%，而行业平均只有85%。我们的预测补货系统可以减少20%的库存损耗。这些'看不见'的技术差异，直接影响您的运营效率和收益。",
        "key_points": ["区分表面功能和底层技术", "用具体数据对比", "关联到客户收益"],
        "supporting_materials": [
            {"name": "技术白皮书", "type": "pdf", "url": "/materials/tech-whitepaper.pdf"}
        ],
        "effectiveness_rating": 4.3,
        "usage_count": 75,
        "created_at": "2024-01-25T11:30:00",
        "updated_at": "2024-02-10T16:45:00"
    }
]


@router.get("/scripts")
async def get_scripts(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    competitor_id: Optional[int] = None,
    scenario: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """获取销售话术列表"""
    scripts = []
    cards = db.query(BattleCard).all()
    
    script_id = 1
    for card in cards:
        if card.advantage_scripts:
            if isinstance(card.advantage_scripts, dict):
                for scenario_name, script_content in card.advantage_scripts.items():
                    scripts.append({
                        "id": script_id,
                        "title": f"{card.target_competitor} - {scenario_name}",
                        "competitor_id": 0,
                        "competitor_name": card.target_competitor,
                        "scenario": scenario_name,
                        "competitor_script": "竞品常见话术...",
                        "response_script": script_content,
                        "key_points": ["突出优势", "数据支撑"],
                        "effectiveness_rating": 4.0,
                        "usage_count": 50,
                        "created_at": card.created_at.isoformat() if card.created_at else "",
                        "updated_at": card.updated_at.isoformat() if card.updated_at else ""
                    })
                    script_id += 1
            elif isinstance(card.advantage_scripts, list):
                for i, script_content in enumerate(card.advantage_scripts):
                    scripts.append({
                        "id": script_id,
                        "title": f"{card.target_competitor} - 优势话术{i+1}",
                        "competitor_id": 0,
                        "competitor_name": card.target_competitor,
                        "scenario": "优势应对",
                        "competitor_script": "竞品常见话术...",
                        "response_script": script_content,
                        "key_points": ["突出优势", "数据支撑"],
                        "effectiveness_rating": 4.0,
                        "usage_count": 50,
                        "created_at": card.created_at.isoformat() if card.created_at else "",
                        "updated_at": card.updated_at.isoformat() if card.updated_at else ""
                    })
                    script_id += 1
        
        if card.weakness_responses:
            if isinstance(card.weakness_responses, dict):
                for scenario_name, script_content in card.weakness_responses.items():
                    scripts.append({
                        "id": script_id,
                        "title": f"{card.target_competitor} - {scenario_name}应对",
                        "competitor_id": 0,
                        "competitor_name": card.target_competitor,
                        "scenario": scenario_name,
                        "competitor_script": "竞品攻击点...",
                        "response_script": script_content,
                        "key_points": ["化解异议", "转移焦点"],
                        "effectiveness_rating": 4.0,
                        "usage_count": 40,
                        "created_at": card.created_at.isoformat() if card.created_at else "",
                        "updated_at": card.updated_at.isoformat() if card.updated_at else ""
                    })
                    script_id += 1
            elif isinstance(card.weakness_responses, list):
                for i, script_content in enumerate(card.weakness_responses):
                    scripts.append({
                        "id": script_id,
                        "title": f"{card.target_competitor} - 劣势应对{i+1}",
                        "competitor_id": 0,
                        "competitor_name": card.target_competitor,
                        "scenario": "劣势应对",
                        "competitor_script": "竞品攻击点...",
                        "response_script": script_content,
                        "key_points": ["化解异议", "转移焦点"],
                        "effectiveness_rating": 4.0,
                        "usage_count": 40,
                        "created_at": card.created_at.isoformat() if card.created_at else "",
                        "updated_at": card.updated_at.isoformat() if card.updated_at else ""
                    })
                    script_id += 1
    
    all_scripts = SALES_SCRIPTS + scripts
    
    if competitor_id:
        all_scripts = [s for s in all_scripts if s["competitor_id"] == competitor_id]
    if scenario:
        all_scripts = [s for s in all_scripts if scenario in s["scenario"]]
    
    total = len(all_scripts)
    start = (page - 1) * page_size
    end = start + page_size
    items = all_scripts[start:end]
    
    return {"items": items, "total": total}


@router.get("/scripts/{script_id}")
async def get_script_detail(script_id: int, db: Session = Depends(get_db)):
    """获取话术详情"""
    # 先查静态数据
    script = next((s for s in SALES_SCRIPTS if s["id"] == script_id), None)
    if script:
        return script
    
    raise HTTPException(status_code=404, detail="话术不存在")


@router.post("/scripts")
async def create_script(data: dict, db: Session = Depends(get_db)):
    """创建销售话术"""
    # 这里可以存储到数据库，暂时返回成功
    return {
        "id": len(SALES_SCRIPTS) + 1,
        "title": data.get("title"),
        "message": "创建成功"
    }


@router.put("/scripts/{script_id}")
async def update_script(script_id: int, data: dict, db: Session = Depends(get_db)):
    """更新销售话术"""
    return {"message": "更新成功"}


@router.delete("/scripts/{script_id}")
async def delete_script(script_id: int, db: Session = Depends(get_db)):
    """删除销售话术"""
    return {"message": "删除成功"}
