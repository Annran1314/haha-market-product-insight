from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base


class BattleCard(Base):
    __tablename__ = "battle_cards"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    
    # 目标
    target_competitor = Column(String, index=True)
    target_region = Column(String, index=True)
    haha_product = Column(String)
    
    # 对比维度
    comparison_dimensions = Column(JSON)  # ["功耗", "容量", "支付系统"]
    
    # 分析结论
    haha_advantages = Column(JSON)
    haha_disadvantages = Column(JSON)
    competitor_advantages = Column(JSON)
    competitor_disadvantages = Column(JSON)
    
    # 销售策略
    advantage_scripts = Column(JSON)  # 优势话术
    weakness_responses = Column(JSON)  # 弱势应对
    
    # 产品建议
    product_optimization = Column(Text)
    next_gen_definition = Column(Text)
    
    # 可视化数据
    swot_data = Column(JSON)
    radar_data = Column(JSON)
    
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    comparisons = relationship("ProductComparison", back_populates="battle_card")


class ProductComparison(Base):
    __tablename__ = "product_comparisons"
    
    id = Column(Integer, primary_key=True, index=True)
    battle_card_id = Column(Integer, ForeignKey("battle_cards.id"))
    
    dimension = Column(String)  # 对比维度
    haha_value = Column(String)
    competitor_value = Column(String)
    haha_score = Column(Float)  # 1-10分
    competitor_score = Column(Float)
    winner = Column(String)  # HAHA, Competitor, Tie
    notes = Column(Text)
    
    battle_card = relationship("BattleCard", back_populates="comparisons")
