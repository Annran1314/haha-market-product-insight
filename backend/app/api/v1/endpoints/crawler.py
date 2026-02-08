from typing import List, Optional, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from datetime import datetime

from app.core.database import get_db
from app.models.crawler_task import CrawlerTask
from app.services.crawler.competitor_crawler import CompetitorCrawler
from app.services.crawler.sentiment_crawler import SentimentCrawler
from app.services.crawler.news_crawler import NewsCrawler

router = APIRouter()


@router.get("/tasks")
async def list_crawler_tasks(
    task_type: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """获取爬虫任务列表"""
    query = db.query(CrawlerTask)
    
    if task_type:
        query = query.filter(CrawlerTask.task_type == task_type)
    if status:
        query = query.filter(CrawlerTask.status == status)
    
    return query.order_by(CrawlerTask.created_at.desc()).all()


@router.post("/tasks/competitor")
async def create_competitor_crawl_task(
    competitor_name: str,
    website: str,
    product_pages: List[str],
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """创建竞品爬虫任务"""
    
    task = CrawlerTask(
        task_name=f"Crawl {competitor_name}",
        task_type="competitor",
        target_url=website,
        status="pending",
        schedule_type="once"
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    
    # 后台执行
    background_tasks.add_task(
        run_competitor_crawl,
        task.id,
        {
            "name": competitor_name,
            "website": website,
            "product_pages": product_pages
        },
        db
    )
    
    return {
        "task_id": task.id,
        "message": "竞品爬虫任务已创建",
        "status": "pending"
    }


@router.post("/tasks/sentiment")
async def create_sentiment_crawl_task(
    platforms: List[str],
    keywords: List[str],
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """创建舆情爬虫任务"""
    
    task = CrawlerTask(
        task_name=f"Sentiment crawl: {', '.join(platforms)}",
        task_type="sentiment",
        status="pending",
        schedule_type="once"
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    
    # 后台执行
    background_tasks.add_task(
        run_sentiment_crawl,
        task.id,
        platforms,
        keywords,
        db
    )
    
    return {
        "task_id": task.id,
        "message": "舆情爬虫任务已创建",
        "status": "pending"
    }


@router.post("/tasks/news")
async def create_news_crawl_task(
    region: str,
    category: Optional[str] = None,
    background_tasks: BackgroundTasks = None,
    db: Session = Depends(get_db)
):
    """创建新闻爬虫任务"""
    
    task = CrawlerTask(
        task_name=f"News crawl: {region}",
        task_type="news",
        target_region=region,
        status="pending",
        schedule_type="once"
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    
    # 后台执行
    background_tasks.add_task(
        run_news_crawl,
        task.id,
        region,
        category,
        db
    )
    
    return {
        "task_id": task.id,
        "message": "新闻爬虫任务已创建",
        "status": "pending"
    }


@router.get("/tasks/{task_id}")
async def get_crawler_task(task_id: int, db: Session = Depends(get_db)):
    """获取爬虫任务详情"""
    task = db.query(CrawlerTask).filter(CrawlerTask.id == task_id).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    
    return task


@router.post("/tasks/{task_id}/cancel")
async def cancel_crawler_task(task_id: int, db: Session = Depends(get_db)):
    """取消爬虫任务"""
    task = db.query(CrawlerTask).filter(CrawlerTask.id == task_id).first()
    
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    
    if task.status == "running":
        task.status = "cancelled"
        db.commit()
        return {"message": "任务已取消"}
    else:
        return {"message": f"任务当前状态为 {task.status}，无法取消"}


# 后台任务函数
async def run_competitor_crawl(
    task_id: int,
    config: Dict[str, Any],
    db: Session
):
    """执行竞品爬虫任务"""
    task = db.query(CrawlerTask).filter(CrawlerTask.id == task_id).first()
    if not task:
        return
    
    task.status = "running"
    task.started_at = datetime.now()
    db.commit()
    
    try:
        async with CompetitorCrawler() as crawler:
            results = await crawler.crawl(config)
            
            # 统计结果
            success_count = sum(1 for r in results if r.success)
            
            task.status = "completed"
            task.items_crawled = len(results)
            task.items_saved = success_count
            task.completed_at = datetime.now()
            task.logs = [
                {"url": r.url, "success": r.success, "error": r.error}
                for r in results
            ]
            
    except Exception as e:
        task.status = "failed"
        task.error_message = str(e)
        task.completed_at = datetime.now()
    
    db.commit()


async def run_sentiment_crawl(
    task_id: int,
    platforms: List[str],
    keywords: List[str],
    db: Session
):
    """执行舆情爬虫任务"""
    task = db.query(CrawlerTask).filter(CrawlerTask.id == task_id).first()
    if not task:
        return
    
    task.status = "running"
    task.started_at = datetime.now()
    db.commit()
    
    try:
        crawler = SentimentCrawler()
        all_results = []
        
        for platform in platforms:
            results = await crawler.crawl(platform, keywords)
            all_results.extend(results)
        
        success_count = sum(1 for r in all_results if r.success)
        
        task.status = "completed"
        task.items_crawled = len(all_results)
        task.items_saved = success_count
        task.completed_at = datetime.now()
        
    except Exception as e:
        task.status = "failed"
        task.error_message = str(e)
        task.completed_at = datetime.now()
    
    db.commit()


async def run_news_crawl(
    task_id: int,
    region: str,
    category: Optional[str],
    db: Session
):
    """执行新闻爬虫任务"""
    task = db.query(CrawlerTask).filter(CrawlerTask.id == task_id).first()
    if not task:
        return
    
    task.status = "running"
    task.started_at = datetime.now()
    db.commit()
    
    try:
        async with NewsCrawler() as crawler:
            results = await crawler.crawl(region=region, category=category)
            
            success_count = sum(1 for r in results if r.success)
            
            task.status = "completed"
            task.items_crawled = len(results)
            task.items_saved = success_count
            task.completed_at = datetime.now()
            
    except Exception as e:
        task.status = "failed"
        task.error_message = str(e)
        task.completed_at = datetime.now()
    
    db.commit()
