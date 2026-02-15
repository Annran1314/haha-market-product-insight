from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
import aiohttp
import asyncio
from loguru import logger
import random
import time
from urllib.parse import urlparse, urljoin


@dataclass
class CrawlResult:
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None
    url: Optional[str] = None
    metadata: Optional[Dict] = None
    status_code: Optional[int] = None
    response_time: Optional[float] = None


@dataclass
class CrawlConfig:
    max_retries: int = 3
    retry_delay: float = 2.0
    request_timeout: int = 30
    delay_range: tuple = (1.0, 3.0)
    max_concurrent: int = 5
    respect_robots: bool = True


class BaseCrawler(ABC):
    """爬虫基类 - 增强版"""
    
    DEFAULT_USER_AGENTS = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
    ]
    
    DEFAULT_HEADERS = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1",
        "Cache-Control": "max-age=0",
    }
    
    def __init__(
        self,
        proxy_pool: List[str] = None,
        user_agents: List[str] = None,
        config: CrawlConfig = None
    ):
        self.proxy_pool = proxy_pool or []
        self.user_agents = user_agents or self.DEFAULT_USER_AGENTS
        self.config = config or CrawlConfig()
        self.session: Optional[aiohttp.ClientSession] = None
        self._request_count = 0
        self._last_request_time = 0
    
    async def __aenter__(self):
        connector = aiohttp.TCPConnector(
            limit=self.config.max_concurrent,
            limit_per_host=2,
            enable_cleanup_closed=True
        )
        
        timeout = aiohttp.ClientTimeout(
            total=self.config.request_timeout,
            connect=10,
            sock_read=30
        )
        
        self.session = aiohttp.ClientSession(
            connector=connector,
            timeout=timeout,
            headers=self._get_base_headers()
        )
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    def _get_base_headers(self) -> Dict[str, str]:
        """获取基础请求头"""
        headers = self.DEFAULT_HEADERS.copy()
        headers["User-Agent"] = random.choice(self.user_agents)
        return headers
    
    def get_random_headers(self, url: str = None) -> Dict[str, str]:
        """获取随机请求头"""
        headers = self._get_base_headers()
        
        if url:
            parsed = urlparse(url)
            headers["Host"] = parsed.netloc
            headers["Origin"] = f"{parsed.scheme}://{parsed.netloc}"
            headers["Referer"] = f"{parsed.scheme}://{parsed.netloc}/"
        
        return headers
    
    def get_random_proxy(self) -> Optional[str]:
        """获取随机代理"""
        if self.proxy_pool:
            return random.choice(self.proxy_pool)
        return None
    
    async def _apply_rate_limit(self):
        """应用请求速率限制"""
        min_delay = self.config.delay_range[0]
        max_delay = self.config.delay_range[1]
        
        elapsed = time.time() - self._last_request_time
        required_delay = random.uniform(min_delay, max_delay)
        
        if elapsed < required_delay:
            await asyncio.sleep(required_delay - elapsed)
        
        self._last_request_time = time.time()
        self._request_count += 1
    
    async def fetch(
        self,
        url: str,
        method: str = "GET",
        params: Dict = None,
        data: Dict = None,
        json_data: Dict = None,
        headers: Dict = None,
        **kwargs
    ) -> CrawlResult:
        """获取页面内容 - 带重试机制"""
        
        for attempt in range(self.config.max_retries):
            await self._apply_rate_limit()
            
            request_headers = self.get_random_headers(url)
            if headers:
                request_headers.update(headers)
            
            proxy = self.get_random_proxy()
            start_time = time.time()
            
            try:
                request_kwargs = {
                    "headers": request_headers,
                    "proxy": proxy,
                    "ssl": False,
                    "allow_redirects": True,
                    **kwargs
                }
                
                if params:
                    request_kwargs["params"] = params
                if data:
                    request_kwargs["data"] = data
                if json_data:
                    request_kwargs["json"] = json_data
                
                async with self.session.request(method, url, **request_kwargs) as response:
                    response_time = time.time() - start_time
                    
                    if response.status == 200:
                        content = await response.text()
                        return CrawlResult(
                            success=True,
                            data=content,
                            url=url,
                            status_code=response.status,
                            response_time=response_time
                        )
                    
                    elif response.status == 429:
                        retry_after = int(response.headers.get("Retry-After", 60))
                        logger.warning(f"Rate limited, waiting {retry_after}s")
                        await asyncio.sleep(retry_after)
                        continue
                    
                    elif response.status in [403, 406]:
                        logger.warning(f"Access denied: {response.status}, trying different approach")
                        await asyncio.sleep(self.config.retry_delay * 2)
                        continue
                    
                    else:
                        return CrawlResult(
                            success=False,
                            error=f"HTTP {response.status}",
                            url=url,
                            status_code=response.status,
                            response_time=response_time
                        )
                        
            except asyncio.TimeoutError:
                logger.warning(f"Timeout on attempt {attempt + 1} for {url}")
                if attempt < self.config.max_retries - 1:
                    await asyncio.sleep(self.config.retry_delay)
                continue
                
            except aiohttp.ClientError as e:
                logger.error(f"Client error on attempt {attempt + 1} for {url}: {str(e)}")
                if attempt < self.config.max_retries - 1:
                    await asyncio.sleep(self.config.retry_delay)
                continue
                
            except Exception as e:
                logger.error(f"Unexpected error fetching {url}: {str(e)}")
                return CrawlResult(success=False, error=str(e), url=url)
        
        return CrawlResult(
            success=False,
            error=f"Max retries ({self.config.max_retries}) exceeded",
            url=url
        )
    
    async def fetch_json(self, url: str, **kwargs) -> CrawlResult:
        """获取JSON API响应"""
        result = await self.fetch(url, **kwargs)
        
        if result.success and result.data:
            try:
                import json
                result.data = json.loads(result.data)
            except json.JSONDecodeError as e:
                result.success = False
                result.error = f"JSON decode error: {str(e)}"
        
        return result
    
    @abstractmethod
    async def crawl(self, **kwargs) -> List[CrawlResult]:
        """执行爬取任务"""
        pass
    
    async def crawl_multiple(
        self,
        urls: List[str],
        delay: float = None
    ) -> List[CrawlResult]:
        """批量爬取URL"""
        results = []
        
        for url in urls:
            result = await self.fetch(url)
            results.append(result)
            
            if delay:
                await asyncio.sleep(delay)
        
        return results
    
    async def crawl_concurrent(
        self,
        urls: List[str],
        max_concurrent: int = None
    ) -> List[CrawlResult]:
        """并发爬取URL"""
        max_concurrent = max_concurrent or self.config.max_concurrent
        semaphore = asyncio.Semaphore(max_concurrent)
        
        async def limited_fetch(url: str) -> CrawlResult:
            async with semaphore:
                return await self.fetch(url)
        
        tasks = [limited_fetch(url) for url in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        return [
            r if isinstance(r, CrawlResult) else CrawlResult(success=False, error=str(r), url=urls[i])
            for i, r in enumerate(results)
        ]
    
    def get_stats(self) -> Dict[str, Any]:
        """获取爬虫统计信息"""
        return {
            "total_requests": self._request_count,
            "proxy_pool_size": len(self.proxy_pool),
            "user_agents_count": len(self.user_agents),
        }
