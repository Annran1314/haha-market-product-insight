from typing import List, Dict, Any, Optional
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import feedparser
import hashlib
from loguru import logger

from app.services.crawler.base import BaseCrawler, CrawlResult, CrawlConfig


RSS_FEEDS = {
    "retail": [
        {"url": "https://www.retaildive.com/feeds/news/", "name": "Retail Dive", "region": "North America"},
        {"url": "https://www.vendingmarketwatch.com/rss", "name": "Vending Market Watch", "region": "North America"},
        {"url": "https://www.nrf.com/rss", "name": "National Retail Federation", "region": "North America"},
    ],
    "vending": [
        {"url": "https://www.vendingtimes.com/rss", "name": "Vending Times", "region": "North America"},
        {"url": "https://www.european-vending.com/rss", "name": "European Vending", "region": "Europe"},
    ],
    "technology": [
        {"url": "https://www.artificialintelligence-news.com/feed/", "name": "AI News", "region": "Global"},
        {"url": "https://venturebeat.com/category/ai/feed/", "name": "VentureBeat AI", "region": "North America"},
        {"url": "https://www.techcrunch.com/feed/", "name": "TechCrunch", "region": "North America"},
    ],
    "payment": [
        {"url": "https://www.pymnts.com/feed/", "name": "PYMNTS", "region": "North America"},
        {"url": "https://www.finextra.com/rss/channel.aspx?channel=payments", "name": "Finextra Payments", "region": "Europe"},
    ]
}

NEWS_SOURCES = {
    "North America": [
        {"name": "Retail Dive", "url": "https://www.retaildive.com", "category": "retail"},
        {"name": "Vending Times", "url": "https://www.vendingtimes.com", "category": "vending"},
        {"name": "TechCrunch", "url": "https://www.techcrunch.com", "category": "technology"},
    ],
    "Europe": [
        {"name": "European Vending", "url": "https://www.european-vending.com", "category": "vending"},
        {"name": "Retail Week", "url": "https://www.retailweek.com", "category": "retail"},
    ],
    "China": [
        {"name": "36Kr", "url": "https://www.36kr.com", "category": "technology"},
        {"name": "零售老板内参", "url": "https://www.retailboss.cn", "category": "retail"},
    ],
    "Southeast Asia": [
        {"name": "Tech in Asia", "url": "https://www.techinasia.com", "category": "technology"},
        {"name": "e27", "url": "https://e27.co", "category": "technology"},
    ],
    "Japan Korea": [
        {"name": "Japan Retail News", "url": "https://japanretailnews.com", "category": "retail"},
    ],
    "ANZ": [
        {"name": "Inside Retail Asia", "url": "https://insideretail.asia", "category": "retail"},
    ],
    "Middle East": [
        {"name": "Retail Middle East", "url": "https://www.retailmiddleeast.com", "category": "retail"},
    ]
}

KEYWORDS = [
    "vending machine", "自动售货机", "smart retail", "无人零售",
    "retail technology", "零售科技", "cashless payment", "无现金支付",
    "AI retail", "人工智能零售", "self-checkout", "自助结账",
    "micromarket", "微型市场", "smart cabinet", "智能柜"
]


class NewsCrawler(BaseCrawler):
    """新闻和行业资讯爬虫 - 增强版"""
    
    def __init__(self, config: CrawlConfig = None, **kwargs):
        super().__init__(config=config, **kwargs)
        self.keywords = KEYWORDS
        self._seen_hashes = set()
    
    async def crawl(self, region: str = None, category: str = None, **kwargs) -> List[CrawlResult]:
        """
        爬取新闻资讯
        
        Args:
            region: 地区
            category: 类别 (retail, vending, technology, payment)
        """
        results = []
        
        rss_results = await self.crawl_rss_feeds(category)
        results.extend(rss_results)
        
        if region:
            region_results = await self.crawl_region_news(region, category)
            results.extend(region_results)
        
        return results
    
    async def crawl_rss_feeds(self, category: str = None) -> List[CrawlResult]:
        """爬取RSS订阅源"""
        results = []
        
        feeds_to_crawl = []
        if category and category in RSS_FEEDS:
            feeds_to_crawl = RSS_FEEDS[category]
        else:
            for cat_feeds in RSS_FEEDS.values():
                feeds_to_crawl.extend(cat_feeds)
        
        for feed_info in feeds_to_crawl:
            try:
                result = await self._crawl_single_rss(feed_info)
                if result:
                    results.append(result)
            except Exception as e:
                logger.error(f"Error crawling RSS {feed_info['url']}: {str(e)}")
        
        return results
    
    async def _crawl_single_rss(self, feed_info: Dict) -> Optional[CrawlResult]:
        """爬取单个RSS源"""
        feed_url = feed_info["url"]
        
        try:
            feed = feedparser.parse(feed_url)
            
            if feed.bozo and feed.bozo_exception:
                logger.warning(f"RSS feed has issues: {feed_url} - {feed.bozo_exception}")
            
            items = []
            for entry in feed.entries[:30]:
                item = self._parse_rss_entry(entry, feed_info)
                if item and self._is_relevant(item):
                    item_hash = self._get_item_hash(item)
                    if item_hash not in self._seen_hashes:
                        self._seen_hashes.add(item_hash)
                        items.append(item)
            
            return CrawlResult(
                success=True,
                data={
                    "type": "rss",
                    "source": feed_info.get("name", "Unknown"),
                    "region": feed_info.get("region", "Global"),
                    "url": feed_url,
                    "items": items,
                    "item_count": len(items),
                    "crawled_at": datetime.now().isoformat()
                },
                url=feed_url
            )
            
        except Exception as e:
            logger.error(f"Error parsing RSS feed {feed_url}: {str(e)}")
            return CrawlResult(success=False, error=str(e), url=feed_url)
    
    def _parse_rss_entry(self, entry, feed_info: Dict) -> Dict:
        """解析RSS条目"""
        item = {
            "title": entry.get("title", ""),
            "link": entry.get("link", ""),
            "summary": self._clean_html(entry.get("summary", ""))[:500],
            "published": entry.get("published", "") or entry.get("updated", ""),
            "source": feed_info.get("name", "Unknown"),
            "region": feed_info.get("region", "Global"),
        }
        
        if hasattr(entry, "tags"):
            item["tags"] = [tag.term for tag in entry.tags]
        
        if hasattr(entry, "content"):
            item["content"] = entry.content[0].value if entry.content else ""
        
        author = entry.get("author", "")
        if author:
            item["author"] = author
        
        return item if item["title"] else None
    
    async def crawl_region_news(self, region: str, category: str = None) -> List[CrawlResult]:
        """爬取特定地区的新闻"""
        results = []
        
        sources = NEWS_SOURCES.get(region, [])
        
        for source in sources:
            if category and source.get("category") != category:
                continue
            
            result = await self.crawl_news_site(source, region)
            if result:
                results.append(result)
        
        return results
    
    async def crawl_news_site(self, source: Dict, region: str) -> Optional[CrawlResult]:
        """爬取单个新闻网站"""
        url = source.get("url", "")
        
        if not url:
            return None
        
        result = await self.fetch(url)
        
        if not result.success:
            return result
        
        try:
            soup = BeautifulSoup(result.data, 'html.parser')
            
            articles = self._extract_articles(soup, source)
            
            relevant_articles = []
            for article in articles:
                if self._is_relevant(article):
                    article_hash = self._get_item_hash(article)
                    if article_hash not in self._seen_hashes:
                        self._seen_hashes.add(article_hash)
                        relevant_articles.append(article)
            
            result.data = {
                "type": "news_site",
                "source": source.get("name"),
                "region": region,
                "url": url,
                "items": relevant_articles,
                "item_count": len(relevant_articles),
                "crawled_at": datetime.now().isoformat()
            }
            
            logger.info(f"Crawled news site: {source.get('name')}, got {len(relevant_articles)} articles")
            
        except Exception as e:
            logger.error(f"Error parsing news site {url}: {str(e)}")
            result.error = str(e)
        
        return result
    
    def _extract_articles(self, soup: BeautifulSoup, source: Dict) -> List[Dict]:
        """从页面提取文章列表"""
        articles = []
        
        article_selectors = [
            "article",
            ".news-item", ".article-item", ".post",
            ".entry", ".story", ".content-item",
            "[class*='article']", "[class*='news']"
        ]
        
        for selector in article_selectors:
            elements = soup.select(selector)
            
            if elements:
                for elem in elements[:20]:
                    article = self._parse_article_element(elem, source)
                    if article and article.get("title"):
                        articles.append(article)
                
                if articles:
                    break
        
        return articles
    
    def _parse_article_element(self, elem, source: Dict) -> Optional[Dict]:
        """解析单个文章元素"""
        article = {"source": source.get("name")}
        
        title_elem = elem.find(["h1", "h2", "h3", "h4"])
        if title_elem:
            article["title"] = title_elem.get_text(strip=True)
        
        link_elem = elem.find("a", href=True)
        if link_elem:
            href = link_elem["href"]
            if not href.startswith("http"):
                href = source.get("url", "") + href
            article["link"] = href
        
        summary_elem = elem.find(["p", ".summary", ".excerpt", ".description"])
        if summary_elem:
            article["summary"] = summary_elem.get_text(strip=True)[:300]
        
        date_elem = elem.find("time") or elem.find(class_=["date", "published", "time"])
        if date_elem:
            article["published"] = date_elem.get_text(strip=True)
        
        img_elem = elem.find("img")
        if img_elem:
            article["image"] = img_elem.get("src", "") or img_elem.get("data-src", "")
        
        return article if article.get("title") else None
    
    def _is_relevant(self, item: Dict) -> bool:
        """检查文章是否相关"""
        content = f"{item.get('title', '')} {item.get('summary', '')}".lower()
        
        for keyword in self.keywords:
            if keyword.lower() in content:
                return True
        
        return False
    
    def _get_item_hash(self, item: Dict) -> str:
        """获取文章唯一哈希"""
        unique_str = f"{item.get('title', '')}{item.get('link', '')}"
        return hashlib.md5(unique_str.encode()).hexdigest()
    
    def _clean_html(self, html: str) -> str:
        """清理HTML标签"""
        if not html:
            return ""
        
        soup = BeautifulSoup(html, 'html.parser')
        return soup.get_text(strip=True)
    
    async def search_news(self, query: str, days: int = 7) -> List[Dict]:
        """搜索新闻"""
        results = []
        
        crawl_results = await self.crawl_rss_feeds()
        
        cutoff_date = datetime.now() - timedelta(days=days)
        
        for crawl_result in crawl_results:
            if crawl_result.success and crawl_result.data:
                items = crawl_result.data.get("items", [])
                
                for item in items:
                    content = f"{item.get('title', '')} {item.get('summary', '')}"
                    if query.lower() in content.lower():
                        results.append(item)
        
        results.sort(key=lambda x: x.get("published", ""), reverse=True)
        
        return results[:50]
    
    async def get_trending_topics(self, days: int = 7) -> List[Dict]:
        """获取热门话题"""
        all_items = []
        
        crawl_results = await self.crawl_rss_feeds()
        
        for result in crawl_results:
            if result.success and result.data:
                all_items.extend(result.data.get("items", []))
        
        word_freq = {}
        for item in all_items:
            title = item.get("title", "")
            words = title.lower().split()
            for word in words:
                if len(word) > 3:
                    word_freq[word] = word_freq.get(word, 0) + 1
        
        trending = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:20]
        
        return [{"keyword": k, "count": c} for k, c in trending]
    
    @classmethod
    def get_supported_regions(cls) -> List[str]:
        """获取支持的地区列表"""
        return list(NEWS_SOURCES.keys())
    
    @classmethod
    def get_supported_categories(cls) -> List[str]:
        """获取支持的类别列表"""
        return list(RSS_FEEDS.keys())
