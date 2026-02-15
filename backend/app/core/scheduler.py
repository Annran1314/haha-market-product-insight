import asyncio
from datetime import datetime, timedelta
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger
from loguru import logger

from app.core.database import SessionLocal
from app.services.crawler.crawler_service import CrawlerService
from app.models.crawler_task import CrawlerTask


scheduler = BackgroundScheduler()


def run_async_task(coro):
    """在同步环境中运行异步任务"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()


async def crawl_competitor_task():
    """竞品官网爬虫任务 - 每24小时执行"""
    logger.info("Starting scheduled competitor crawling...")
    
    db = SessionLocal()
    try:
        service = CrawlerService(db)
        results = await service.run_competitor_crawl()
        
        logger.info(f"Competitor crawl completed: {len(results.get('competitors', []))} competitors, "
                   f"{len(results.get('products', []))} products, "
                   f"{len(results.get('changes', []))} changes")
        
        if results.get("errors"):
            logger.warning(f"Competitor crawl errors: {results['errors']}")
            
    except Exception as e:
        logger.error(f"Competitor crawl task failed: {str(e)}")
    finally:
        db.close()


async def crawl_sentiment_task():
    """舆情监测任务 - 每小时执行"""
    logger.info("Starting scheduled sentiment monitoring...")
    
    db = SessionLocal()
    try:
        service = CrawlerService(db)
        results = await service.run_sentiment_crawl()
        
        logger.info(f"Sentiment crawl completed: {results.get('total_count', 0)} items")
        
        for platform, count in results.get("by_platform", {}).items():
            logger.info(f"  - {platform}: {count} items")
            
        if results.get("errors"):
            logger.warning(f"Sentiment crawl errors: {results['errors']}")
            
    except Exception as e:
        logger.error(f"Sentiment crawl task failed: {str(e)}")
    finally:
        db.close()


async def crawl_news_task():
    """新闻爬虫任务 - 每6小时执行"""
    logger.info("Starting scheduled news crawling...")
    
    db = SessionLocal()
    try:
        service = CrawlerService(db)
        results = await service.run_news_crawl()
        
        logger.info(f"News crawl completed: {results.get('total_count', 0)} articles")
        
        if results.get("errors"):
            logger.warning(f"News crawl errors: {results['errors']}")
            
    except Exception as e:
        logger.error(f"News crawl task failed: {str(e)}")
    finally:
        db.close()


async def cleanup_old_tasks():
    """清理旧任务记录 - 每天执行"""
    logger.info("Starting cleanup of old task records...")
    
    db = SessionLocal()
    try:
        cutoff_date = datetime.now() - timedelta(days=30)
        
        deleted = db.query(CrawlerTask).filter(
            CrawlerTask.created_at < cutoff_date,
            CrawlerTask.status.in_(["completed", "failed", "cancelled"])
        ).delete()
        
        db.commit()
        logger.info(f"Cleaned up {deleted} old task records")
        
    except Exception as e:
        logger.error(f"Cleanup task failed: {str(e)}")
        db.rollback()
    finally:
        db.close()


def scheduled_competitor_crawl():
    """定时竞品爬虫包装器"""
    run_async_task(crawl_competitor_task())


def scheduled_sentiment_crawl():
    """定时舆情爬虫包装器"""
    run_async_task(crawl_sentiment_task())


def scheduled_news_crawl():
    """定时新闻爬虫包装器"""
    run_async_task(crawl_news_task())


def scheduled_cleanup():
    """定时清理包装器"""
    run_async_task(cleanup_old_tasks())


def start_scheduler():
    """启动定时任务调度器"""
    
    scheduler.add_job(
        scheduled_competitor_crawl,
        CronTrigger(hour=2, minute=0),
        id="competitor_crawl",
        name="竞品官网爬虫",
        replace_existing=True,
        max_instances=1
    )
    
    scheduler.add_job(
        scheduled_sentiment_crawl,
        IntervalTrigger(hours=1),
        id="sentiment_crawl",
        name="舆情监测爬虫",
        replace_existing=True,
        max_instances=1
    )
    
    scheduler.add_job(
        scheduled_news_crawl,
        IntervalTrigger(hours=6),
        id="news_crawl",
        name="新闻资讯爬虫",
        replace_existing=True,
        max_instances=1
    )
    
    scheduler.add_job(
        scheduled_cleanup,
        CronTrigger(hour=3, minute=0),
        id="cleanup_tasks",
        name="清理旧任务",
        replace_existing=True
    )
    
    scheduler.start()
    logger.info("Scheduler started with 4 scheduled jobs")


def stop_scheduler():
    """停止定时任务调度器"""
    scheduler.shutdown()
    logger.info("Scheduler stopped")


def get_scheduler_jobs():
    """获取所有定时任务"""
    jobs = []
    for job in scheduler.get_jobs():
        jobs.append({
            "id": job.id,
            "name": job.name,
            "next_run": job.next_run_time.isoformat() if job.next_run_time else None,
            "trigger": str(job.trigger)
        })
    return jobs


def pause_job(job_id: str):
    """暂停定时任务"""
    scheduler.pause_job(job_id)
    logger.info(f"Job {job_id} paused")


def resume_job(job_id: str):
    """恢复定时任务"""
    scheduler.resume_job(job_id)
    logger.info(f"Job {job_id} resumed")


def run_job_now(job_id: str):
    """立即执行定时任务"""
    scheduler.modify_job(job_id, next_run_time=datetime.now())
    logger.info(f"Job {job_id} triggered to run now")
