from sqlalchemy import Column, Integer, String, Text, DateTime, Float, JSON, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base


class SentimentData(Base):
    __tablename__ = "sentiment_data"
    
    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String, index=True)  # 小红书、抖音、Instagram等
    region = Column(String, index=True)
    content = Column(Text)
    author = Column(String)
    post_url = Column(String)
    post_date = Column(DateTime)
    engagement_score = Column(Float)  # 点赞、评论、转发综合得分
    raw_data = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    analyses = relationship("SentimentAnalysis", back_populates="sentiment_data")


class SentimentAnalysis(Base):
    __tablename__ = "sentiment_analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    sentiment_data_id = Column(Integer, ForeignKey("sentiment_data.id"))
    
    # Aspect-Based Sentiment
    aspect_scores = Column(JSON)  # {"稳定性": 0.8, "外观": 0.6, "维护便利性": 0.9}
    overall_sentiment = Column(Float)  # -1 到 1
    
    # 实体识别
    mentioned_brands = Column(JSON)  # ["HAHA", "Micromart"]
    mentioned_products = Column(JSON)
    
    # 分析结论
    summary = Column(Text)
    comparison_insights = Column(Text)  # HAHA vs 友商对比
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    sentiment_data = relationship("SentimentData", back_populates="analyses")
