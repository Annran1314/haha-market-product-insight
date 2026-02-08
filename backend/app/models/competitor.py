from sqlalchemy import Column, Integer, String, Text, DateTime, Float, JSON, ForeignKey, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base


class Competitor(Base):
    __tablename__ = "competitors"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)  # Micromart, 365等
    region = Column(String, index=True)
    website = Column(String)
    description = Column(Text)
    logo_url = Column(String)
    is_active = Column(Boolean, default=True)
    
    # SWOT 分析
    strengths = Column(JSON)
    weaknesses = Column(JSON)
    opportunities = Column(JSON)
    threats = Column(JSON)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    products = relationship("CompetitorProduct", back_populates="competitor")
    changes = relationship("CompetitorChange", back_populates="competitor")


class CompetitorProduct(Base):
    __tablename__ = "competitor_products"
    
    id = Column(Integer, primary_key=True, index=True)
    competitor_id = Column(Integer, ForeignKey("competitors.id"))
    name = Column(String)
    model_number = Column(String)
    category = Column(String)
    
    # 结构化参数
    specifications = Column(JSON)  # {"屏幕尺寸": "21.5寸", "功耗": "50W"}
    pricing = Column(JSON)  # {"零售价": "$999", "批发价": "$799"}
    
    product_url = Column(String)
    image_urls = Column(JSON)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    competitor = relationship("Competitor", back_populates="products")


class CompetitorChange(Base):
    __tablename__ = "competitor_changes"
    
    id = Column(Integer, primary_key=True, index=True)
    competitor_id = Column(Integer, ForeignKey("competitors.id"))
    change_type = Column(String)  # price, spec, news, product
    
    # 变更详情
    field_name = Column(String)  # 变更的字段名
    old_value = Column(Text)
    new_value = Column(Text)
    
    # 变更来源
    source_url = Column(String)
    detected_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 是否已查看
    is_read = Column(Boolean, default=False)
    
    competitor = relationship("Competitor", back_populates="changes")
