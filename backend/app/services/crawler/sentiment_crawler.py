from typing import List, Dict, Any
from bs4 import BeautifulSoup
import json
import re
from datetime import datetime, timedelta
from loguru import logger

from app.services.crawler.base import BaseCrawler, CrawlResult


class SentimentCrawler(BaseCrawler):
    """舆情监测爬虫 - 社交媒体和新闻平台"""
    
    PLATFORM_CONFIGS = {
        "小红书": {
            "base_url": "https://www.xiaohongshu.com",
            "search_endpoint": "/search_result",
            "selectors": {
                "posts": ".note-item",
                "title": ".title",
                "content": ".desc",
                "author": ".author",
                "likes": ".like-count"
            }
        },
        "抖音": {
            "base_url": "https://www.douyin.com",
            "search_endpoint": "/search",
            "selectors": {
                "videos": ".video-item",
                "title": ".title",
                "author": ".author-name",
                "views": ".view-count"
            }
        },
        "知乎": {
            "base_url": "https://www.zhihu.com",
            "search_endpoint": "/search",
            "selectors": {
                "answers": ".ContentItem",
                "title": ".ContentItem-title",
                "content": ".RichContent-inner",
                "author": ".AuthorInfo-name"
            }
        },
        "Google News": {
            "base_url": "https://news.google.com",
            "search_endpoint": "/search",
            "selectors": {
                "articles": "article",
                "title": "h3",
                "source": ".wEwyrc",
                "time": "time"
            }
        }
    }
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.keywords = ["HAHA", "自动售货机", "vending machine", "Micromart", "sandstar"]
    
    async def crawl(self, platform: str, keywords: List[str] = None, **kwargs) -> List[CrawlResult]:
        """
        爬取指定平台的舆情数据
        
        Args:
            platform: 平台名称 (小红书, 抖音, Google News等)
            keywords: 搜索关键词列表
        """
        keywords = keywords or self.keywords
        config = self.PLATFORM_CONFIGS.get(platform)
        
        if not config:
            return [CrawlResult(success=False, error=f"Unknown platform: {platform}")]
        
        results = []
        
        for keyword in keywords:
            result = await self.crawl_platform(platform, keyword, config)
            results.append(result)
        
        return results
    
    async def crawl_platform(self, platform: str, keyword: str, config: Dict) -> CrawlResult:
        """爬取单个平台的数据"""
        # 构建搜索URL
        search_url = f"{config['base_url']}{config['search_endpoint']}"
        
        # 不同平台的搜索参数不同
        params = self._build_search_params(platform, keyword)
        
        try:
            result = await self.fetch(search_url, params=params)
            
            if not result.success:
                return result
            
            # 解析内容
            parsed_data = self._parse_platform_content(
                platform, 
                result.data, 
                config.get("selectors", {})
            )
            
            result.data = {
                "platform": platform,
                "keyword": keyword,
                "crawled_at": datetime.now().isoformat(),
                "items": parsed_data
            }
            
            logger.info(f"Crawled {len(parsed_data)} items from {platform} for keyword: {keyword}")
            
        except Exception as e:
            logger.error(f"Error crawling {platform}: {str(e)}")
            result = CrawlResult(success=False, error=str(e))
        
        return result
    
    def _build_search_params(self, platform: str, keyword: str) -> Dict[str, str]:
        """构建搜索参数"""
        params_map = {
            "小红书": {"keyword": keyword, "type": "note"},
            "抖音": {"keyword": keyword, "type": "video"},
            "知乎": {"q": keyword, "type": "content"},
            "Google News": {"q": keyword, "hl": "zh-CN"}
        }
        return params_map.get(platform, {"q": keyword})
    
    def _parse_platform_content(self, platform: str, html: str, selectors: Dict) -> List[Dict]:
        """解析平台内容"""
        soup = BeautifulSoup(html, 'html.parser')
        items = []
        
        if platform == "小红书":
            items = self._parse_xiaohongshu(soup, selectors)
        elif platform == "抖音":
            items = self._parse_douyin(soup, selectors)
        elif platform == "知乎":
            items = self._parse_zhihu(soup, selectors)
        elif platform == "Google News":
            items = self._parse_google_news(soup, selectors)
        
        return items
    
    def _parse_xiaohongshu(self, soup: BeautifulSoup, selectors: Dict) -> List[Dict]:
        """解析小红书内容"""
        items = []
        posts = soup.select(selectors.get("posts", ".note-item"))
        
        for post in posts[:20]:  # 限制数量
            item = {
                "platform": "小红书",
                "type": "post"
            }
            
            title = post.select_one(selectors.get("title", ".title"))
            if title:
                item["title"] = title.get_text(strip=True)
            
            content = post.select_one(selectors.get("content", ".desc"))
            if content:
                item["content"] = content.get_text(strip=True)
            
            author = post.select_one(selectors.get("author", ".author"))
            if author:
                item["author"] = author.get_text(strip=True)
            
            likes = post.select_one(selectors.get("likes", ".like-count"))
            if likes:
                item["engagement"] = self._parse_engagement(likes.get_text(strip=True))
            
            if "content" in item:
                items.append(item)
        
        return items
    
    def _parse_douyin(self, soup: BeautifulSoup, selectors: Dict) -> List[Dict]:
        """解析抖音内容"""
        items = []
        videos = soup.select(selectors.get("videos", ".video-item"))
        
        for video in videos[:20]:
            item = {
                "platform": "抖音",
                "type": "video"
            }
            
            title = video.select_one(selectors.get("title", ".title"))
            if title:
                item["title"] = title.get_text(strip=True)
            
            author = video.select_one(selectors.get("author", ".author-name"))
            if author:
                item["author"] = author.get_text(strip=True)
            
            views = video.select_one(selectors.get("views", ".view-count"))
            if views:
                item["engagement"] = self._parse_engagement(views.get_text(strip=True))
            
            if "title" in item:
                items.append(item)
        
        return items
    
    def _parse_zhihu(self, soup: BeautifulSoup, selectors: Dict) -> List[Dict]:
        """解析知乎内容"""
        items = []
        answers = soup.select(selectors.get("answers", ".ContentItem"))
        
        for answer in answers[:20]:
            item = {
                "platform": "知乎",
                "type": "answer"
            }
            
            title = answer.select_one(selectors.get("title", ".ContentItem-title"))
            if title:
                item["title"] = title.get_text(strip=True)
            
            content = answer.select_one(selectors.get("content", ".RichContent-inner"))
            if content:
                item["content"] = content.get_text(strip=True)[:500]  # 限制长度
            
            author = answer.select_one(selectors.get("author", ".AuthorInfo-name"))
            if author:
                item["author"] = author.get_text(strip=True)
            
            if "content" in item:
                items.append(item)
        
        return items
    
    def _parse_google_news(self, soup: BeautifulSoup, selectors: Dict) -> List[Dict]:
        """解析Google News内容"""
        items = []
        articles = soup.select(selectors.get("articles", "article"))
        
        for article in articles[:20]:
            item = {
                "platform": "Google News",
                "type": "news"
            }
            
            title = article.select_one(selectors.get("title", "h3"))
            if title:
                item["title"] = title.get_text(strip=True)
            
            source = article.select_one(selectors.get("source", ".wEwyrc"))
            if source:
                item["source"] = source.get_text(strip=True)
            
            time_elem = article.select_one(selectors.get("time", "time"))
            if time_elem:
                item["published_at"] = time_elem.get_text(strip=True)
            
            if "title" in item:
                items.append(item)
        
        return items
    
    def _parse_engagement(self, text: str) -> int:
        """解析互动数据"""
        text = text.lower().replace(",", "")
        
        multipliers = {
            'k': 1000,
            'w': 10000,
            '万': 10000,
            'm': 1000000
        }
        
        for suffix, multiplier in multipliers.items():
            if suffix in text:
                try:
                    num = float(text.replace(suffix, "").strip())
                    return int(num * multiplier)
                except:
                    pass
        
        try:
            return int(float(text))
        except:
            return 0
    
    async def crawl_social_platforms(self, platforms: List[str] = None) -> Dict[str, List[CrawlResult]]:
        """批量爬取多个社交平台"""
        platforms = platforms or ["小红书", "知乎", "Google News"]
        
        results = {}
        for platform in platforms:
            platform_results = await self.crawl(platform)
            results[platform] = platform_results
        
        return results
