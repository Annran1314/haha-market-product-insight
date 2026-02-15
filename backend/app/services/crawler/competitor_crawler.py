from typing import List, Dict, Any, Optional
from bs4 import BeautifulSoup
import json
import re
from datetime import datetime
from loguru import logger

from app.services.crawler.base import BaseCrawler, CrawlResult, CrawlConfig


COMPETITOR_CONFIGS = {
    "Micromart": {
        "name": "Micromart",
        "region": "North America",
        "website": "https://www.micromart.com",
        "product_pages": ["/products", "/solutions"],
        "news_pages": ["/news", "/press"],
        "selectors": {
            "product_name": ["h1.product-title", ".product-name", "h1"],
            "price": [".price", ".product-price", "[data-price]"],
            "specifications": [".specs", ".specifications", "#specs"],
            "description": [".description", ".product-desc", "#description"]
        }
    },
    "365": {
        "name": "365",
        "region": "Europe",
        "website": "https://www.365retail.com",
        "product_pages": ["/products", "/solutions"],
        "news_pages": ["/news"],
        "selectors": {
            "product_name": ["h1", ".product-title"],
            "price": [".price"],
            "specifications": [".specs"],
            "description": [".description"]
        }
    },
    "vendera": {
        "name": "vendera",
        "region": "ANZ",
        "website": "https://www.vendera.com.au",
        "product_pages": ["/products"],
        "news_pages": ["/news"],
        "selectors": {
            "product_name": ["h1", ".title"],
            "price": [".price"],
            "specifications": [".specs"],
            "description": [".content"]
        }
    },
    "sandstar": {
        "name": "sandstar",
        "region": "Japan Korea",
        "website": "https://www.sandstar.jp",
        "product_pages": ["/en/products", "/products"],
        "news_pages": ["/en/news", "/news"],
        "selectors": {
            "product_name": ["h1", ".product-name"],
            "price": [".price"],
            "specifications": [".spec-list"],
            "description": [".product-info"]
        }
    },
    "Qingo": {
        "name": "Qingo",
        "region": "Southeast Asia",
        "website": "https://www.qingo.sg",
        "product_pages": ["/products"],
        "news_pages": ["/blog"],
        "selectors": {
            "product_name": ["h1", ".title"],
            "price": [".price"],
            "specifications": [".specs"],
            "description": [".description"]
        }
    },
    "TCN": {
        "name": "TCN",
        "region": "China",
        "website": "https://www.tcn.com.cn",
        "product_pages": ["/products", "/chanpin"],
        "news_pages": ["/news", "/xinwen"],
        "selectors": {
            "product_name": ["h1", ".product-title", ".chanpin-name"],
            "price": [".price", ".jiage"],
            "specifications": [".specs", ".guige"],
            "description": [".description", ".jieshao"]
        }
    },
    "Grabotech": {
        "name": "Grabotech",
        "region": "China",
        "website": "https://www.grabotech.com",
        "product_pages": ["/products"],
        "news_pages": ["/news"],
        "selectors": {
            "product_name": ["h1", ".title"],
            "price": [".price"],
            "specifications": [".specs"],
            "description": [".desc"]
        }
    },
    "Hiron": {
        "name": "Hiron",
        "region": "China",
        "website": "https://www.hiron.com",
        "product_pages": ["/products"],
        "news_pages": ["/news"],
        "selectors": {
            "product_name": ["h1", ".product-name"],
            "price": [".price"],
            "specifications": [".specs"],
            "description": [".description"]
        }
    }
}


class CompetitorCrawler(BaseCrawler):
    """竞品官网爬虫 - 增强版"""
    
    def __init__(self, config: CrawlConfig = None, **kwargs):
        super().__init__(config=config, **kwargs)
        self.default_selectors = {
            "product_name": ["h1", ".product-title", ".product-name", "[data-testid='product-name']"],
            "price": [".price", ".product-price", "[data-price]", ".current-price"],
            "specifications": [".specs", ".specifications", ".product-specs", "#specifications"],
            "description": [".description", ".product-description", ".overview", "#description"]
        }
    
    async def crawl(self, competitor_name: str = None, **kwargs) -> List[CrawlResult]:
        """
        爬取竞品网站
        
        Args:
            competitor_name: 竞品名称，如果为None则爬取所有竞品
        """
        results = []
        
        if competitor_name:
            configs = {competitor_name: COMPETITOR_CONFIGS.get(competitor_name)}
        else:
            configs = COMPETITOR_CONFIGS
        
        for name, config in configs.items():
            if not config:
                logger.warning(f"No config found for competitor: {name}")
                continue
            
            logger.info(f"Crawling competitor: {name}")
            
            competitor_results = await self.crawl_competitor(config)
            results.extend(competitor_results)
        
        return results
    
    async def crawl_competitor(self, config: Dict[str, Any]) -> List[CrawlResult]:
        """爬取单个竞品的所有页面"""
        results = []
        base_url = config.get("website", "")
        
        if not base_url:
            return results
        
        product_pages = config.get("product_pages", [])
        for page in product_pages:
            url = f"{base_url}{page}" if not page.startswith("http") else page
            result = await self.crawl_product_page(url, config)
            results.append(result)
        
        news_pages = config.get("news_pages", [])
        for page in news_pages:
            url = f"{base_url}{page}" if not page.startswith("http") else page
            result = await self.crawl_news_page(url, config)
            results.append(result)
        
        homepage_result = await self.crawl_homepage(base_url, config)
        results.append(homepage_result)
        
        return results
    
    async def crawl_homepage(self, url: str, config: Dict[str, Any]) -> CrawlResult:
        """爬取首页获取基本信息"""
        result = await self.fetch(url)
        
        if not result.success:
            return result
        
        try:
            soup = BeautifulSoup(result.data, 'html.parser')
            
            data = {
                "competitor": config.get("name"),
                "region": config.get("region"),
                "url": url,
                "type": "homepage",
                "crawled_at": datetime.now().isoformat(),
                "meta": self._extract_meta_info(soup),
                "navigation": self._extract_navigation(soup),
                "featured_products": self._extract_featured_products(soup)
            }
            
            result.data = data
            logger.info(f"Crawled homepage for {config.get('name')}")
            
        except Exception as e:
            logger.error(f"Error parsing homepage {url}: {str(e)}")
            result.error = str(e)
        
        return result
    
    async def crawl_product_page(self, url: str, config: Dict[str, Any]) -> CrawlResult:
        """爬取产品详情页"""
        result = await self.fetch(url)
        
        if not result.success:
            return result
        
        try:
            soup = BeautifulSoup(result.data, 'html.parser')
            selectors = config.get("selectors", self.default_selectors)
            
            product_data = {
                "competitor": config.get("name"),
                "region": config.get("region"),
                "url": url,
                "crawled_at": datetime.now().isoformat(),
                "type": "product_list"
            }
            
            products = self._extract_product_list(soup, selectors)
            product_data["products"] = products
            product_data["product_count"] = len(products)
            
            result.data = product_data
            logger.info(f"Crawled product page for {config.get('name')}: {len(products)} products")
            
        except Exception as e:
            logger.error(f"Error parsing product page {url}: {str(e)}")
            result.error = str(e)
        
        return result
    
    async def crawl_news_page(self, url: str, config: Dict[str, Any]) -> CrawlResult:
        """爬取新闻/公告页面"""
        result = await self.fetch(url)
        
        if not result.success:
            return result
        
        try:
            soup = BeautifulSoup(result.data, 'html.parser')
            
            news_items = self._extract_news_list(soup)
            
            result.data = {
                "competitor": config.get("name"),
                "region": config.get("region"),
                "url": url,
                "type": "news_list",
                "crawled_at": datetime.now().isoformat(),
                "items": news_items,
                "item_count": len(news_items)
            }
            
            logger.info(f"Crawled news for {config.get('name')}: {len(news_items)} items")
            
        except Exception as e:
            logger.error(f"Error parsing news page {url}: {str(e)}")
            result.error = str(e)
        
        return result
    
    def _extract_meta_info(self, soup: BeautifulSoup) -> Dict[str, str]:
        """提取页面元信息"""
        meta = {}
        
        title = soup.find("title")
        if title:
            meta["title"] = title.get_text(strip=True)
        
        description = soup.find("meta", attrs={"name": "description"})
        if description:
            meta["description"] = description.get("content", "")
        
        keywords = soup.find("meta", attrs={"name": "keywords"})
        if keywords:
            meta["keywords"] = keywords.get("content", "")
        
        return meta
    
    def _extract_navigation(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        """提取导航菜单"""
        nav_items = []
        
        nav = soup.find("nav") or soup.find(class_=["nav", "navigation", "menu"])
        if nav:
            for link in nav.find_all("a", href=True):
                nav_items.append({
                    "text": link.get_text(strip=True),
                    "href": link["href"]
                })
        
        return nav_items[:20]
    
    def _extract_featured_products(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        """提取首页特色产品"""
        products = []
        
        product_selectors = [
            ".featured-product", ".product-card", ".product-item",
            "[class*='product']", ".item"
        ]
        
        for selector in product_selectors:
            elements = soup.select(selector)
            if elements:
                for elem in elements[:10]:
                    product = {}
                    
                    title = elem.find(["h2", "h3", "h4", ".title", ".name"])
                    if title:
                        product["name"] = title.get_text(strip=True)
                    
                    link = elem.find("a", href=True)
                    if link:
                        product["url"] = link["href"]
                    
                    img = elem.find("img")
                    if img:
                        product["image"] = img.get("src", "")
                    
                    if product:
                        products.append(product)
                
                if products:
                    break
        
        return products
    
    def _extract_product_list(self, soup: BeautifulSoup, selectors: Dict) -> List[Dict]:
        """提取产品列表"""
        products = []
        
        product_containers = soup.select(".product, .product-item, .product-card, [class*='product']")
        
        for container in product_containers[:30]:
            product = {}
            
            name_selectors = selectors.get("product_name", self.default_selectors["product_name"])
            for selector in name_selectors:
                elem = container.select_one(selector)
                if elem:
                    product["name"] = elem.get_text(strip=True)
                    break
            
            if not product.get("name"):
                title = container.find(["h2", "h3", "h4"])
                if title:
                    product["name"] = title.get_text(strip=True)
            
            price_selectors = selectors.get("price", self.default_selectors["price"])
            for selector in price_selectors:
                elem = container.select_one(selector)
                if elem:
                    product["price"] = self._parse_price(elem.get_text(strip=True))
                    break
            
            link = container.find("a", href=True)
            if link:
                product["url"] = link["href"]
            
            img = container.find("img")
            if img:
                product["image"] = img.get("src", "") or img.get("data-src", "")
            
            if product.get("name"):
                products.append(product)
        
        return products
    
    def _extract_news_list(self, soup: BeautifulSoup) -> List[Dict]:
        """提取新闻列表"""
        news_items = []
        
        article_selectors = [
            "article", ".news-item", ".press-release", ".blog-post",
            ".post", ".news-article", "[class*='news']"
        ]
        
        for selector in article_selectors:
            articles = soup.select(selector)
            
            for article in articles[:20]:
                news_item = {}
                
                title = article.find(["h1", "h2", "h3", "h4"])
                if title:
                    news_item["title"] = title.get_text(strip=True)
                
                link = article.find("a", href=True)
                if link:
                    news_item["url"] = link["href"]
                
                date_elem = article.find("time") or article.find(class_=["date", "published", "time"])
                if date_elem:
                    news_item["date"] = date_elem.get_text(strip=True)
                
                summary = article.find(["p", ".summary", ".excerpt"])
                if summary:
                    news_item["summary"] = summary.get_text(strip=True)[:200]
                
                if news_item.get("title"):
                    news_item["source"] = "competitor_website"
                    news_items.append(news_item)
            
            if news_items:
                break
        
        return news_items
    
    def _parse_price(self, price_text: str) -> Dict[str, Any]:
        """解析价格文本"""
        prices = {"raw": price_text}
        
        patterns = [
            (r'\$([\d,]+\.?\d*)', 'USD'),
            (r'€([\d,]+\.?\d*)', 'EUR'),
            (r'£([\d,]+\.?\d*)', 'GBP'),
            (r'([\d,]+\.?\d*)\s*USD', 'USD'),
            (r'([\d,]+\.?\d*)\s*元', 'CNY'),
            (r'¥([\d,]+\.?\d*)', 'CNY'),
        ]
        
        for pattern, currency in patterns:
            matches = re.findall(pattern, price_text)
            if matches:
                try:
                    prices["amount"] = float(matches[0].replace(",", ""))
                    prices["currency"] = currency
                except ValueError:
                    pass
                break
        
        return prices
    
    def detect_changes(self, old_data: Dict, new_data: Dict) -> List[Dict[str, Any]]:
        """检测数据变更"""
        changes = []
        
        old_price = old_data.get("price", {}).get("amount")
        new_price = new_data.get("price", {}).get("amount")
        if old_price and new_price and old_price != new_price:
            change_pct = abs(new_price - old_price) / old_price
            changes.append({
                "type": "price",
                "field": "price",
                "old_value": old_price,
                "new_value": new_price,
                "change_percent": round(change_pct * 100, 2),
                "significance": "high" if change_pct > 0.1 else "medium"
            })
        
        old_specs = old_data.get("specifications", {})
        new_specs = new_data.get("specifications", {})
        
        for key in set(old_specs.keys()) | set(new_specs.keys()):
            old_val = old_specs.get(key)
            new_val = new_specs.get(key)
            if old_val != new_val:
                changes.append({
                    "type": "specification",
                    "field": key,
                    "old_value": old_val,
                    "new_value": new_val,
                    "significance": "high"
                })
        
        return changes
    
    @classmethod
    def get_supported_competitors(cls) -> List[str]:
        """获取支持的竞品列表"""
        return list(COMPETITOR_CONFIGS.keys())
    
    @classmethod
    def get_competitor_config(cls, name: str) -> Optional[Dict[str, Any]]:
        """获取竞品配置"""
        return COMPETITOR_CONFIGS.get(name)
