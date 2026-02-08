from sqlalchemy import Column, Integer, String, Text, DateTime, Float, JSON, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base


class MarketIntelligence(Base):
    __tablename__ = "market_intelligences"
    
    id = Column(Integer, primary_key=True, index=True)
    region = Column(String, index=True)  # 中国、北美、欧洲等
    title = Column(String)
    content = Column(Text)
    source_url = Column(String)
    source_type = Column(String)  # news, policy, industry
    data_date = Column(DateTime)
    raw_data = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    reports = relationship("MarketReport", back_populates="intelligence")


class MarketReport(Base):
    __tablename__ = "market_reports"
    
    id = Column(Integer, primary_key=True, index=True)
    intelligence_id = Column(Integer, ForeignKey("market_intelligences.id"))
    region = Column(String, index=True)
    ai_model = Column(String)  # GPT-4o, Claude 3.5, Llama 3
    prompt_template = Column(Text)
    
    # AI 分析结果
    trend_analysis = Column(Text)
    action_recommendations = Column(Text)  # HAHA 领先行动建议
    risk_assessment = Column(Text)
    opportunities = Column(Text)
    
    # 输出对象
    findings = Column(JSON)
    optimization = Column(Text)
    next_gen_definition = Column(Text)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    intelligence = relationship("MarketIntelligence", back_populates="reports")
