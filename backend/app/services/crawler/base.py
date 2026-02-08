from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import aiohttp
import asyncio
from loguru import logger
import random


@dataclass
class CrawlResult:
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None
    url: Optional[str] = None
    metadata: Optional[Dict] = None


class BaseCrawler(ABC):
    """爬虫基类"""
    
    def __init__(self, proxy_pool: List[str] = None, user_agents: List[str] = None):
        self.proxy_pool = proxy_pool or []
        self.user_agents = user_agents or [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        ]
        self.session: Optional[aiohttp.ClientSession] = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    def get_random_headers(self) -> Dict[str, str]:
        """获取随机请求头"""
        return {
            "User-Agent": random.choice(self.user_agents),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1"
        }
    
    def get_random_proxy(self) -> Optional[str]:
        """获取随机代理"""
        if self.proxy_pool:
            return random.choice(self.proxy_pool)
        return None
    
    async def fetch(self, url: str, **kwargs) -> CrawlResult:
        """获取页面内容"""
        try:
            headers = self.get_random_headers()
            proxy = self.get_random_proxy()
            
            async with self.session.get(
                url, 
                headers=headers, 
                proxy=proxy,
                timeout=aiohttp.ClientTimeout(total=30),
                **kwargs
            ) as response:
                if response.status == 200:
                    content = await response.text()
                    return CrawlResult(success=True, data=content, url=url)
                else:
                    return CrawlResult(
                        success=False, 
                        error=f"HTTP {response.status}", 
                        url=url
                    )
        except Exception as e:
            logger.error(f"Error fetching {url}: {str(e)}")
            return CrawlResult(success=False, error=str(e), url=url)
    
    @abstractmethod
    async def crawl(self, **kwargs) -> List[CrawlResult]:
        """执行爬取任务"""
        pass
    
    async def crawl_multiple(self, urls: List[str], delay: float = 1.0) -> List[CrawlResult]:
        """批量爬取URL"""
        results = []
        for url in urls:
            result = await self.fetch(url)
            results.append(result)
            if delay > 0:
                await asyncio.sleep(delay)
        return results
