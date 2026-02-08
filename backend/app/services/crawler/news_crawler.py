from typing import List, Dict, Any
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import feedparser
from loguru import logger

from app.services.crawler.base import BaseCrawler, CrawlResult


class NewsCrawler(BaseCrawler):
    """新闻和行业资讯爬虫"""
    
    RSS_FEEDS = {
        "零售科技": [
            "https://www.retaildive.com/feeds/news/",
            "https://www.vendingmarketwatch.com/rss"
        ],
        "AI技术": [
            "https://www.artificialintelligence-news.com/feed/",
            "https://venturebeat.com/category/ai/feed/"
        ],
        "支付行业": [
            "https://www.pymnts.com/feed/"
        ]
    }
    
    NEWS_SOURCES = {
        "北美": [
            {"name": "Retail Dive", "url": "https://www.retaildive.com", "category": "retail"},
            {"name": "Vending Times", "url": "https://www.vendingtimes.com", "category": "vending"}
        ],
        "中国": [
            {"name": "零售老板内参", "url": "https://www.retailboss.cn", "category": "retail"},
            {"name": "自动售货机网", "url": "http://www.zdshj.com", "category": "vending"}
        ],
        "欧洲": [
            {"name": "European Vending", "url": "https://www.european-vending.com", "category": "vending"}
        ]
    }
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.keywords = ["vending machine", "自动售货机", "retail technology", "无人零售"]
    
    async def crawl(self, region: str = None, category: str = None, **kwargs) -> List[CrawlResult]:
        """
        爬取新闻资讯
        
        Args:
            region: 地区 (北美, 中国, 欧洲等)
            category: 类别 (retail, vending, technology)
        """
        results = []
        
        # 爬取RSS源
        rss_results = await self.crawl_rss_feeds(category)
        results.extend(rss_results)
        
        # 爬取特定地区新闻源
        if region:
            region_results = await self.crawl_region_news(region, category)
            results.extend(region_results)
        
        return results
    
    async def crawl_rss_feeds(self, category: str = None) -> List[CrawlResult]:
        """爬取RSS订阅源"""
        results = []
        
        feeds_to_crawl = []
        if category and category in self.RSS_FEEDS:
            feeds_to_crawl = self.RSS_FEEDS[category]
        else:
            for cat_feeds in self.RSS_FEEDS.values():
                feeds_to_crawl.extend(cat_feeds)
        
        for feed_url in feeds_to_crawl:
            try:
                feed = feedparser.parse(feed_url)
                
                items = []
                for entry in feed.entries[:20]:  # 限制数量
                    item = {
                        "title": entry.get("title", ""),
                        "link": entry.get("link", ""),
                        "summary": entry.get("summary", ""),
                        "published": entry.get("published", ""),
                        "source": feed.feed.get("title", "Unknown")
                    }
                    items.append(item)
                
                result = CrawlResult(
                    success=True,
                    data={
                        "type": "rss",
                        "source": feed_url,
                        "items": items,
                        "crawled_at": datetime.now().isoformat()
                    },
                    url=feed_url
                )
                results.append(result)
                
                logger.info(f"Crawled RSS feed: {feed_url}, got {len(items)} items")
                
            except Exception as e:
                logger.error(f"Error crawling RSS feed {feed_url}: {str(e)}")
                results.append(CrawlResult(success=False, error=str(e), url=feed_url))
        
        return results
    
    async def crawl_region_news(self, region: str, category: str = None) -> List[CrawlResult]:
        """爬取特定地区的新闻"""
        results = []
        
        sources = self.NEWS_SOURCES.get(region, [])
        
        for source in sources:
            if category and source.get("category") != category:
                continue
            
            result = await self.crawl_news_site(source)
            results.append(result)
        
        return results
    
    async def crawl_news_site(self, source: Dict[str, str]) -> CrawlResult:
        """爬取单个新闻网站"""
        url = source.get("url", "")
        
        result = await self.fetch(url)
        
        if not result.success:
            return result
        
        try:
            soup = BeautifulSoup(result.data, 'html.parser')
            
            # 提取新闻列表
            articles = self._extract_articles(soup, source)
            
            result.data = {
                "type": "news_site",
                "source": source.get("name"),
                "region": self._get_region_by_source(source.get("name")),
                "items": articles,
                "crawled_at": datetime.now().isoformat()
            }
            
            logger.info(f"Crawled news site: {source.get('name')}, got {len(articles)} articles")
            
        except Exception as e:
            logger.error(f"Error parsing news site {url}: {str(e)}")
            result.error = str(e)
        
        return result
    
    def _extract_articles(self, soup: BeautifulSoup, source: Dict) -> List[Dict]:
        """从页面提取文章列表"""
        articles = []
        
        # 常见文章选择器
        article_selectors = [
            "article",
            ".news-item",
            ".article-item",
            ".post",
            ".entry"
        ]
        
        for selector in article_selectors:
            elements = soup.select(selector)
            
            for elem in elements[:15]:  # 限制数量
                article = self._parse_article_element(elem)
                if article:
                    article["source"] = source.get("name")
                    articles.append(article)
            
            if articles:
                break
        
        return articles
    
    def _parse_article_element(self, elem) -> Dict:
        """解析单个文章元素"""
        article = {}
        
        # 标题
        title_elem = elem.find(["h1", "h2", "h3", ".title", ".headline"])
        if title_elem:
            article["title"] = title_elem.get_text(strip=True)
        
        # 链接
        link_elem = elem.find("a")
        if link_elem:
            article["url"] = link_elem.get("href", "")
        
        # 摘要
        summary_elem = elem.find(["p", ".summary", ".excerpt", ".description"])
        if summary_elem:
            article["summary"] = summary_elem.get_text(strip=True)[:200]
        
        # 日期
        date_elem = elem.find("time") or elem.find(class_=["date", "published", "time"])
        if date_elem:
            article["published_at"] = date_elem.get_text(strip=True)
        
        # 图片
        img_elem = elem.find("img")
        if img_elem:
            article["image_url"] = img_elem.get("src", "")
        
        return article if "title" in article else None
    
    def _get_region_by_source(self, source_name: str) -> str:
        """根据来源获取地区"""
        for region, sources in self.NEWS_SOURCES.items():
            for source in sources:
                if source.get("name") == source_name:
                    return region
        return "Unknown"
    
    async def search_industry_news(self, query: str, days: int = 7) -> List[Dict]:
        """搜索行业新闻"""
        results = []
        
        # 计算日期范围
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        # 爬取所有RSS源
        crawl_results = await self.crawl_rss_feeds()
        
        for crawl_result in crawl_results:
            if crawl_result.success and crawl_result.data:
                items = crawl_result.data.get("items", [])
                
                for item in items:
                    # 检查是否包含关键词
                    content = f"{item.get('title', '')} {item.get('summary', '')}"
                    if query.lower() in content.lower():
                        results.append(item)
        
        # 按日期排序
        results.sort(key=lambda x: x.get("published", ""), reverse=True)
        
        return results[:50]  # 限制返回数量
