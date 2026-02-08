from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from loguru import logger

scheduler = BackgroundScheduler()


def crawl_competitor_task():
    """竞品官网爬虫任务 - 每24小时执行"""
    logger.info("Starting scheduled competitor crawling...")
    # 实际实现会在 crawler 模块中


def crawl_sentiment_task():
    """舆情监测任务 - 每小时执行"""
    logger.info("Starting scheduled sentiment monitoring...")
    # 实际实现会在 sentiment 模块中


def start_scheduler():
    """启动定时任务调度器"""
    # 竞品爬虫: 每天凌晨2点执行
    scheduler.add_job(
        crawl_competitor_task,
        CronTrigger(hour=2, minute=0),
        id="competitor_crawl",
        replace_existing=True
    )
    
    # 舆情监测: 每小时执行
    scheduler.add_job(
        crawl_sentiment_task,
        CronTrigger(hour="*"),
        id="sentiment_crawl",
        replace_existing=True
    )
    
    scheduler.start()
    logger.info("Scheduler started")


def stop_scheduler():
    """停止定时任务调度器"""
    scheduler.shutdown()
    logger.info("Scheduler stopped")
