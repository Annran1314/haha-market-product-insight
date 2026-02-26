from fastapi import APIRouter

from app.api.v1.endpoints import (
    market_intelligence,
    sentiment,
    competitor,
    battle_card,
    knowledge_base,
    dashboard,
    crawler,
    admin,
    product_analysis,
    user_list
)

api_router = APIRouter()

api_router.include_router(
    market_intelligence.router, 
    prefix="/market", 
    tags=["市场洞察"]
)
api_router.include_router(
    sentiment.router, 
    prefix="/ai-analysis", 
    tags=["AI分析"]
)
api_router.include_router(
    competitor.router, 
    prefix="/competitor", 
    tags=["竞品管理"]
)
api_router.include_router(
    battle_card.router,
    prefix="/battle-card",
    tags=["销售赋能"]
)
api_router.include_router(
    product_analysis.router,
    prefix="/product-analysis",
    tags=["产品分析"]
)
api_router.include_router(
    knowledge_base.router, 
    prefix="/knowledge", 
    tags=["知识库"]
)
api_router.include_router(
    dashboard.router, 
    prefix="/dashboard", 
    tags=["数据看板"]
)
api_router.include_router(
    crawler.router, 
    prefix="/crawler", 
    tags=["数据采集"]
)
api_router.include_router(
    admin.router, 
    prefix="/admin", 
    tags=["后台管理"]
)

api_router.include_router(
    user_list.router, 
    prefix="/user-list", 
    tags=["用户列表"]
)
