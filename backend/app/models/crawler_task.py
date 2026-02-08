from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, Float
from sqlalchemy.sql import func
from app.core.database import Base


class CrawlerTask(Base):
    __tablename__ = "crawler_tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    task_name = Column(String)
    task_type = Column(String)  # competitor, sentiment, market
    
    # 目标配置
    target_url = Column(String)
    target_platform = Column(String)
    target_region = Column(String)
    
    # 执行状态
    status = Column(String, default="pending")  # pending, running, completed, failed
    progress = Column(Float, default=0.0)  # 0-100
    
    # 执行结果
    items_crawled = Column(Integer, default=0)
    items_saved = Column(Integer, default=0)
    error_message = Column(Text)
    
    # 调度配置
    schedule_type = Column(String)  # once, daily, hourly
    cron_expression = Column(String)
    
    # 执行日志
    logs = Column(JSON, default=list)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    next_run_at = Column(DateTime)
