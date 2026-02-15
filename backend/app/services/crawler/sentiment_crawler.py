from typing import List, Dict, Any, Optional
from bs4 import BeautifulSoup
import json
import re
import hashlib
from datetime import datetime
from loguru import logger

from app.services.crawler.base import BaseCrawler, CrawlResult, CrawlConfig


PLATFORM_CONFIGS = {
    "Google News": {
        "base_url": "https://news.google.com",
        "search_endpoint": "/search",
        "region": "Global",
        "type": "news"
    },
    "Reddit": {
        "base_url": "https://www.reddit.com",
        "search_endpoint": "/search.json",
        "region": "Global",
        "type": "social"
    },
    "Twitter": {
        "base_url": "https://twitter.com",
        "search_endpoint": "/search",
        "region": "Global",
        "type": "social"
    },
    "Instagram": {
        "base_url": "https://www.instagram.com",
        "search_endpoint": "/explore/tags",
        "region": "Global",
        "type": "social"
    },
    "TikTok": {
        "base_url": "https://www.tiktok.com",
        "search_endpoint": "/search",
        "region": "Global",
        "type": "video"
    },
    "YouTube": {
        "base_url": "https://www.youtube.com",
        "search_endpoint": "/results",
        "region": "Global",
        "type": "video"
    },
    "小红书": {
        "base_url": "https://www.xiaohongshu.com",
        "search_endpoint": "/search_result",
        "region": "China",
        "type": "social"
    },
    "知乎": {
        "base_url": "https://www.zhihu.com",
        "search_endpoint": "/search",
        "region": "China",
        "type": "qa"
    },
    "微博": {
        "base_url": "https://weibo.com",
        "search_endpoint": "/search",
        "region": "China",
        "type": "social"
    },
    "抖音": {
        "base_url": "https://www.douyin.com",
        "search_endpoint": "/search",
        "region": "China",
        "type": "video"
    }
}

DEFAULT_KEYWORDS = [
    "HAHA", "haha vending", "haha smart retail",
    "Micromart", "365 retail", "vendera", "sandstar", "Qingo",
    "vending machine", "smart vending", "retail technology",
    "自动售货机", "智能零售", "无人零售", "智能柜"
]


class SentimentCrawler(BaseCrawler):
    """舆情监测爬虫 - 增强版"""
    
    def __init__(self, config: CrawlConfig = None, **kwargs):
        super().__init__(config=config, **kwargs)
        self.keywords = DEFAULT_KEYWORDS
        self._seen_hashes = set()
    
    async def crawl(self, platform: str = None, keywords: List[str] = None, **kwargs) -> List[CrawlResult]:
        """
        爬取舆情数据
        
        Args:
            platform: 平台名称，如果为None则爬取所有平台
            keywords: 搜索关键词列表
        """
        keywords = keywords or self.keywords
        results = []
        
        if platform:
            platforms = {platform: PLATFORM_CONFIGS.get(platform)}
        else:
            platforms = PLATFORM_CONFIGS
        
        for platform_name, config in platforms.items():
            if not config:
                logger.warning(f"No config found for platform: {platform_name}")
                continue
            
            for keyword in keywords[:5]:
                try:
                    result = await self.crawl_platform(platform_name, keyword, config)
                    if result:
                        results.append(result)
                except Exception as e:
                    logger.error(f"Error crawling {platform_name}: {str(e)}")
        
        return results
    
    async def crawl_platform(self, platform: str, keyword: str, config: Dict) -> Optional[CrawlResult]:
        """爬取单个平台的数据"""
        base_url = config.get("base_url", "")
        search_endpoint = config.get("search_endpoint", "")
        
        if not base_url:
            return None
        
        platform_type = config.get("type", "social")
        
        if platform == "Google News":
            return await self._crawl_google_news(keyword, config)
        elif platform == "Reddit":
            return await self._crawl_reddit(keyword, config)
        elif platform == "YouTube":
            return await self._crawl_youtube(keyword, config)
        else:
            search_url = f"{base_url}{search_endpoint}"
            params = self._build_search_params(platform, keyword)
            
            result = await self.fetch(search_url, params=params)
            
            if not result.success:
                return result
            
            items = self._parse_platform_content(platform, result.data)
            
            result.data = {
                "platform": platform,
                "platform_type": platform_type,
                "keyword": keyword,
                "region": config.get("region", "Global"),
                "crawled_at": datetime.now().isoformat(),
                "items": items,
                "item_count": len(items)
            }
            
            return result
    
    async def _crawl_google_news(self, keyword: str, config: Dict) -> CrawlResult:
        """爬取Google News"""
        search_url = f"{config['base_url']}/search"
        params = {"q": keyword, "hl": "en", "gl": "US"}
        
        result = await self.fetch(search_url, params=params)
        
        if not result.success:
            return result
        
        try:
            soup = BeautifulSoup(result.data, 'html.parser')
            items = []
            
            articles = soup.select("article")
            for article in articles[:20]:
                item = {}
                
                title_elem = article.select_one("h3, h4")
                if title_elem:
                    item["title"] = title_elem.get_text(strip=True)
                
                link_elem = article.find("a", href=True)
                if link_elem:
                    href = link_elem["href"]
                    if href.startswith("./"):
                        href = "https://news.google.com" + href[1:]
                    item["url"] = href
                
                source_elem = article.select_one("[data-source], .wEwyrc")
                if source_elem:
                    item["source"] = source_elem.get_text(strip=True)
                
                time_elem = article.find("time")
                if time_elem:
                    item["published_at"] = time_elem.get("datetime", "") or time_elem.get_text(strip=True)
                
                if item.get("title"):
                    item["platform"] = "Google News"
                    item["type"] = "news"
                    items.append(item)
            
            result.data = {
                "platform": "Google News",
                "platform_type": "news",
                "keyword": keyword,
                "region": "Global",
                "crawled_at": datetime.now().isoformat(),
                "items": items,
                "item_count": len(items)
            }
            
        except Exception as e:
            logger.error(f"Error parsing Google News: {str(e)}")
            result.error = str(e)
        
        return result
    
    async def _crawl_reddit(self, keyword: str, config: Dict) -> CrawlResult:
        """爬取Reddit"""
        search_url = f"{config['base_url']}/search.json"
        params = {"q": keyword, "sort": "relevance", "limit": 25}
        
        result = await self.fetch_json(search_url, params=params)
        
        if not result.success:
            return result
        
        try:
            items = []
            data = result.data
            
            if data and "data" in data and "children" in data["data"]:
                for child in data["data"]["children"]:
                    post = child.get("data", {})
                    
                    item = {
                        "platform": "Reddit",
                        "type": "post",
                        "title": post.get("title", ""),
                        "url": f"https://www.reddit.com{post.get('permalink', '')}",
                        "author": post.get("author", ""),
                        "score": post.get("score", 0),
                        "num_comments": post.get("num_comments", 0),
                        "published_at": datetime.fromtimestamp(post.get("created_utc", 0)).isoformat(),
                        "subreddit": post.get("subreddit", ""),
                        "content": post.get("selftext", "")[:500]
                    }
                    
                    if item["title"]:
                        items.append(item)
            
            result.data = {
                "platform": "Reddit",
                "platform_type": "social",
                "keyword": keyword,
                "region": "Global",
                "crawled_at": datetime.now().isoformat(),
                "items": items,
                "item_count": len(items)
            }
            
        except Exception as e:
            logger.error(f"Error parsing Reddit: {str(e)}")
            result.error = str(e)
        
        return result
    
    async def _crawl_youtube(self, keyword: str, config: Dict) -> CrawlResult:
        """爬取YouTube"""
        search_url = f"{config['base_url']}/results"
        params = {"search_query": keyword}
        
        result = await self.fetch(search_url, params=params)
        
        if not result.success:
            return result
        
        try:
            items = []
            
            video_pattern = r'videoId":"([a-zA-Z0-9_-]{11})"'
            title_pattern = r'"title":{"runs":\[{"text":"([^"]+)"'
            
            video_ids = re.findall(video_pattern, result.data)
            titles = re.findall(title_pattern, result.data)
            
            for i, video_id in enumerate(video_ids[:20]):
                item = {
                    "platform": "YouTube",
                    "type": "video",
                    "title": titles[i] if i < len(titles) else "",
                    "url": f"https://www.youtube.com/watch?v={video_id}",
                    "video_id": video_id
                }
                items.append(item)
            
            result.data = {
                "platform": "YouTube",
                "platform_type": "video",
                "keyword": keyword,
                "region": "Global",
                "crawled_at": datetime.now().isoformat(),
                "items": items,
                "item_count": len(items)
            }
            
        except Exception as e:
            logger.error(f"Error parsing YouTube: {str(e)}")
            result.error = str(e)
        
        return result
    
    def _build_search_params(self, platform: str, keyword: str) -> Dict[str, str]:
        """构建搜索参数"""
        params_map = {
            "小红书": {"keyword": keyword, "type": "note"},
            "抖音": {"keyword": keyword, "type": "video"},
            "知乎": {"q": keyword, "type": "content"},
            "微博": {"q": keyword},
            "TikTok": {"q": keyword},
            "Instagram": {"q": keyword},
            "Twitter": {"q": keyword},
        }
        return params_map.get(platform, {"q": keyword})
    
    def _parse_platform_content(self, platform: str, html: str) -> List[Dict]:
        """解析平台内容"""
        soup = BeautifulSoup(html, 'html.parser')
        items = []
        
        if platform in ["小红书", "知乎", "微博"]:
            items = self._parse_chinese_social(soup, platform)
        elif platform in ["Instagram", "TikTok", "Twitter"]:
            items = self._parse_western_social(soup, platform)
        
        return items
    
    def _parse_chinese_social(self, soup: BeautifulSoup, platform: str) -> List[Dict]:
        """解析中文社交平台"""
        items = []
        
        content_selectors = {
            "小红书": [".note-item", ".note", "[data-note-id]"],
            "知乎": [".ContentItem", ".List-item", ".Card"],
            "微博": [".card-wrap", ".WB_cardwrap", "[mid]"]
        }
        
        selectors = content_selectors.get(platform, [".item"])
        
        for selector in selectors:
            elements = soup.select(selector)
            
            for elem in elements[:20]:
                item = {"platform": platform}
                
                title = elem.find(["h1", "h2", "h3", "h4"])
                if title:
                    item["title"] = title.get_text(strip=True)
                
                content = elem.find(["p", ".content", ".text", ".desc"])
                if content:
                    item["content"] = content.get_text(strip=True)[:500]
                
                author = elem.find(class_=["author", "user", "name"])
                if author:
                    item["author"] = author.get_text(strip=True)
                
                link = elem.find("a", href=True)
                if link:
                    item["url"] = link["href"]
                
                if item.get("title") or item.get("content"):
                    items.append(item)
            
            if items:
                break
        
        return items
    
    def _parse_western_social(self, soup: BeautifulSoup, platform: str) -> List[Dict]:
        """解析西方社交平台"""
        items = []
        
        content_selectors = {
            "Instagram": ["article", ".post", "[data-post]"],
            "TikTok": [".video-item", "[data-video]", ".tiktok-video"],
            "Twitter": ["article", "[data-testid='tweet']", ".tweet"]
        }
        
        selectors = content_selectors.get(platform, [".item"])
        
        for selector in selectors:
            elements = soup.select(selector)
            
            for elem in elements[:20]:
                item = {"platform": platform}
                
                text = elem.find(["p", ".text", ".content", "[data-text]"])
                if text:
                    item["content"] = text.get_text(strip=True)[:500]
                
                author = elem.find(class_=["author", "username", "handle"])
                if author:
                    item["author"] = author.get_text(strip=True)
                
                link = elem.find("a", href=True)
                if link:
                    item["url"] = link["href"]
                
                if item.get("content"):
                    items.append(item)
            
            if items:
                break
        
        return items
    
    def _parse_engagement(self, text: str) -> int:
        """解析互动数据"""
        text = text.lower().replace(",", "").strip()
        
        multipliers = {
            'k': 1000,
            'w': 10000,
            '万': 10000,
            'm': 1000000,
            'b': 1000000000
        }
        
        for suffix, multiplier in multipliers.items():
            if suffix in text:
                try:
                    num = float(text.replace(suffix, "").strip())
                    return int(num * multiplier)
                except ValueError:
                    pass
        
        try:
            return int(float(text))
        except ValueError:
            return 0
    
    async def crawl_all_platforms(self, keywords: List[str] = None) -> Dict[str, List[CrawlResult]]:
        """批量爬取所有平台"""
        keywords = keywords or self.keywords
        
        results = {}
        for platform in PLATFORM_CONFIGS.keys():
            platform_results = await self.crawl(platform, keywords)
            results[platform] = platform_results
        
        return results
    
    async def get_brand_mentions(self, brand: str, days: int = 7) -> List[Dict]:
        """获取品牌提及"""
        all_items = []
        
        results = await self.crawl_all_platforms([brand])
        
        for platform, platform_results in results.items():
            for result in platform_results:
                if result.success and result.data:
                    items = result.data.get("items", [])
                    for item in items:
                        item["platform"] = platform
                        all_items.append(item)
        
        all_items.sort(key=lambda x: x.get("published_at", ""), reverse=True)
        
        return all_items[:100]
    
    @classmethod
    def get_supported_platforms(cls) -> List[str]:
        """获取支持的平台列表"""
        return list(PLATFORM_CONFIGS.keys())
    
    @classmethod
    def get_platform_config(cls, platform: str) -> Optional[Dict[str, Any]]:
        """获取平台配置"""
        return PLATFORM_CONFIGS.get(platform)
