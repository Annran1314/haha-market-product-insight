from typing import List, Dict, Any, Optional
from datetime import datetime
from loguru import logger
from sqlalchemy.orm import Session

from app.services.crawler.base import CrawlResult, CrawlConfig
from app.services.crawler.competitor_crawler import CompetitorCrawler, COMPETITOR_CONFIGS
from app.services.crawler.news_crawler import NewsCrawler
from app.services.crawler.sentiment_crawler import SentimentCrawler
from app.models.competitor import Competitor, CompetitorProduct, CompetitorChange
from app.models.market_intelligence import MarketIntelligence
from app.models.sentiment import SentimentData
from app.models.crawler_task import CrawlerTask


class CrawlerService:
    """爬虫服务管理器"""
    
    def __init__(self, db: Session = None):
        self.db = db
        self.config = CrawlConfig(
            max_retries=3,
            retry_delay=2.0,
            request_timeout=30,
            delay_range=(1.0, 3.0),
            max_concurrent=5
        )
    
    async def run_competitor_crawl(self, competitor_name: str = None) -> Dict[str, Any]:
        """运行竞品爬虫"""
        results = {
            "success": True,
            "competitors": [],
            "products": [],
            "changes": [],
            "errors": []
        }
        
        try:
            async with CompetitorCrawler(config=self.config) as crawler:
                crawl_results = await crawler.crawl(competitor_name)
                
                for result in crawl_results:
                    if result.success and result.data:
                        await self._process_competitor_result(result.data, results)
                    else:
                        results["errors"].append({
                            "url": result.url,
                            "error": result.error
                        })
                        
        except Exception as e:
            logger.error(f"Competitor crawl error: {str(e)}")
            results["success"] = False
            results["errors"].append({"error": str(e)})
        
        return results
    
    async def run_news_crawl(self, region: str = None, category: str = None) -> Dict[str, Any]:
        """运行新闻爬虫"""
        results = {
            "success": True,
            "articles": [],
            "total_count": 0,
            "errors": []
        }
        
        try:
            async with NewsCrawler(config=self.config) as crawler:
                crawl_results = await crawler.crawl(region=region, category=category)
                
                for result in crawl_results:
                    if result.success and result.data:
                        items = result.data.get("items", [])
                        results["articles"].extend(items)
                        results["total_count"] += len(items)
                        
                        if self.db:
                            await self._save_news_items(items, result.data.get("region", "Global"))
                    else:
                        results["errors"].append({
                            "url": result.url,
                            "error": result.error
                        })
                        
        except Exception as e:
            logger.error(f"News crawl error: {str(e)}")
            results["success"] = False
            results["errors"].append({"error": str(e)})
        
        return results
    
    async def run_sentiment_crawl(self, platform: str = None, keywords: List[str] = None) -> Dict[str, Any]:
        """运行舆情爬虫"""
        results = {
            "success": True,
            "items": [],
            "total_count": 0,
            "by_platform": {},
            "errors": []
        }
        
        try:
            async with SentimentCrawler(config=self.config) as crawler:
                crawl_results = await crawler.crawl(platform=platform, keywords=keywords)
                
                for result in crawl_results:
                    if result.success and result.data:
                        platform_name = result.data.get("platform", "Unknown")
                        items = result.data.get("items", [])
                        
                        results["items"].extend(items)
                        results["total_count"] += len(items)
                        results["by_platform"][platform_name] = len(items)
                        
                        if self.db:
                            await self._save_sentiment_items(items, platform_name)
                    else:
                        results["errors"].append({
                            "url": result.url,
                            "error": result.error
                        })
                        
        except Exception as e:
            logger.error(f"Sentiment crawl error: {str(e)}")
            results["success"] = False
            results["errors"].append({"error": str(e)})
        
        return results
    
    async def _process_competitor_result(self, data: Dict, results: Dict):
        """处理竞品爬取结果"""
        competitor_name = data.get("competitor")
        crawl_type = data.get("type")
        
        if crawl_type == "homepage":
            results["competitors"].append({
                "name": competitor_name,
                "region": data.get("region"),
                "meta": data.get("meta"),
                "navigation": data.get("navigation"),
                "featured_products": data.get("featured_products")
            })
            
        elif crawl_type == "product_list":
            products = data.get("products", [])
            for product in products:
                product["competitor"] = competitor_name
                results["products"].append(product)
                
                if self.db:
                    await self._save_competitor_product(product, competitor_name)
                    
        elif crawl_type == "news_list":
            pass
    
    async def _save_competitor_product(self, product: Dict, competitor_name: str):
        """保存竞品产品到数据库"""
        if not self.db:
            return
        
        try:
            competitor = self.db.query(Competitor).filter(
                Competitor.name == competitor_name
            ).first()
            
            if not competitor:
                return
            
            existing = self.db.query(CompetitorProduct).filter(
                CompetitorProduct.competitor_id == competitor.id,
                CompetitorProduct.name == product.get("name")
            ).first()
            
            if existing:
                if product.get("price") and existing.pricing != product.get("price"):
                    change = CompetitorChange(
                        competitor_id=competitor.id,
                        change_type="price",
                        field_name="pricing",
                        old_value=str(existing.pricing),
                        new_value=str(product.get("price")),
                        detected_at=datetime.now()
                    )
                    self.db.add(change)
                    
                    existing.pricing = product.get("price")
                    existing.updated_at = datetime.now()
            else:
                new_product = CompetitorProduct(
                    competitor_id=competitor.id,
                    name=product.get("name", ""),
                    product_url=product.get("url", ""),
                    image_urls=[product.get("image")] if product.get("image") else [],
                    pricing=product.get("price"),
                    created_at=datetime.now(),
                    updated_at=datetime.now()
                )
                self.db.add(new_product)
            
            self.db.commit()
            
        except Exception as e:
            logger.error(f"Error saving competitor product: {str(e)}")
            self.db.rollback()
    
    async def _save_news_items(self, items: List[Dict], region: str):
        """保存新闻到数据库"""
        if not self.db:
            return
        
        try:
            for item in items[:20]:
                existing = self.db.query(MarketIntelligence).filter(
                    MarketIntelligence.title == item.get("title"),
                    MarketIntelligence.source_url == item.get("link")
                ).first()
                
                if not existing:
                    intelligence = MarketIntelligence(
                        region=region,
                        title=item.get("title", ""),
                        content=item.get("summary", ""),
                        source_url=item.get("link", ""),
                        source_type="news",
                        created_at=datetime.now()
                    )
                    self.db.add(intelligence)
            
            self.db.commit()
            
        except Exception as e:
            logger.error(f"Error saving news items: {str(e)}")
            self.db.rollback()
    
    async def _save_sentiment_items(self, items: List[Dict], platform: str):
        """保存舆情数据到数据库"""
        if not self.db:
            return
        
        try:
            for item in items[:20]:
                content = item.get("content") or item.get("title", "")
                
                existing = self.db.query(SentimentData).filter(
                    SentimentData.platform == platform,
                    SentimentData.content == content
                ).first()
                
                if not existing:
                    sentiment = SentimentData(
                        platform=platform,
                        region=item.get("region", "Global"),
                        content=content,
                        author=item.get("author", ""),
                        post_url=item.get("url", ""),
                        engagement_score=item.get("score", 0) or item.get("engagement", 0),
                        created_at=datetime.now()
                    )
                    self.db.add(sentiment)
            
            self.db.commit()
            
        except Exception as e:
            logger.error(f"Error saving sentiment items: {str(e)}")
            self.db.rollback()
    
    def create_task(self, task_type: str, config: Dict) -> CrawlerTask:
        """创建爬虫任务"""
        if not self.db:
            return None
        
        task = CrawlerTask(
            task_name=config.get("name", f"{task_type} crawl task"),
            task_type=task_type,
            target_url=config.get("url", ""),
            target_platform=config.get("platform", ""),
            target_region=config.get("region", ""),
            status="pending",
            schedule_type=config.get("schedule_type", "once"),
            created_at=datetime.now()
        )
        
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        
        return task
    
    def update_task_status(self, task_id: int, status: str, **kwargs):
        """更新任务状态"""
        if not self.db:
            return
        
        task = self.db.query(CrawlerTask).filter(CrawlerTask.id == task_id).first()
        
        if task:
            task.status = status
            
            if status == "running":
                task.started_at = datetime.now()
            elif status in ["completed", "failed"]:
                task.completed_at = datetime.now()
            
            for key, value in kwargs.items():
                if hasattr(task, key):
                    setattr(task, key, value)
            
            self.db.commit()
    
    @staticmethod
    def get_supported_competitors() -> List[str]:
        """获取支持的竞品列表"""
        return list(COMPETITOR_CONFIGS.keys())
    
    @staticmethod
    def get_supported_platforms() -> List[str]:
        """获取支持的平台列表"""
        return SentimentCrawler.get_supported_platforms()
    
    @staticmethod
    def get_supported_regions() -> List[str]:
        """获取支持的地区列表"""
        return NewsCrawler.get_supported_regions()
