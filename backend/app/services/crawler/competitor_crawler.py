from typing import List, Dict, Any
from bs4 import BeautifulSoup
import json
from datetime import datetime
from loguru import logger

from app.services.crawler.base import BaseCrawler, CrawlResult


class CompetitorCrawler(BaseCrawler):
    """竞品官网爬虫"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.selectors = {
            "product_name": ["h1", ".product-title", ".product-name", "[data-testid='product-name']"],
            "price": [".price", ".product-price", "[data-price]", ".current-price"],
            "specifications": [".specs", ".specifications", ".product-specs", "#specifications"],
            "description": [".description", ".product-description", ".overview", "#description"]
        }
    
    async def crawl(self, competitor_config: Dict[str, Any]) -> List[CrawlResult]:
        """
        爬取竞品网站
        
        Args:
            competitor_config: {
                "name": "Micromart",
                "website": "https://www.micromart.com",
                "product_pages": ["/products/abc", "/products/xyz"],
                "news_pages": ["/news", "/press"]
            }
        """
        results = []
        base_url = competitor_config.get("website", "")
        
        # 爬取产品页面
        product_pages = competitor_config.get("product_pages", [])
        for page in product_pages:
            url = f"{base_url}{page}" if not page.startswith("http") else page
            result = await self.crawl_product_page(url, competitor_config["name"])
            results.append(result)
        
        # 爬取新闻页面
        news_pages = competitor_config.get("news_pages", [])
        for page in news_pages:
            url = f"{base_url}{page}" if not page.startswith("http") else page
            result = await self.crawl_news_page(url, competitor_config["name"])
            results.append(result)
        
        return results
    
    async def crawl_product_page(self, url: str, competitor_name: str) -> CrawlResult:
        """爬取产品详情页"""
        result = await self.fetch(url)
        
        if not result.success:
            return result
        
        try:
            soup = BeautifulSoup(result.data, 'html.parser')
            
            product_data = {
                "competitor": competitor_name,
                "url": url,
                "crawled_at": datetime.now().isoformat(),
                "type": "product"
            }
            
            # 提取产品名称
            for selector in self.selectors["product_name"]:
                element = soup.select_one(selector)
                if element:
                    product_data["name"] = element.get_text(strip=True)
                    break
            
            # 提取价格
            for selector in self.selectors["price"]:
                element = soup.select_one(selector)
                if element:
                    price_text = element.get_text(strip=True)
                    product_data["price"] = self._parse_price(price_text)
                    break
            
            # 提取规格参数
            specs = {}
            for selector in self.selectors["specifications"]:
                spec_table = soup.select_one(selector)
                if spec_table:
                    specs = self._parse_specifications(spec_table)
                    break
            product_data["specifications"] = specs
            
            # 提取描述
            for selector in self.selectors["description"]:
                element = soup.select_one(selector)
                if element:
                    product_data["description"] = element.get_text(strip=True)
                    break
            
            result.data = product_data
            logger.info(f"Successfully crawled product from {competitor_name}: {url}")
            
        except Exception as e:
            logger.error(f"Error parsing product page {url}: {str(e)}")
            result.error = str(e)
        
        return result
    
    async def crawl_news_page(self, url: str, competitor_name: str) -> CrawlResult:
        """爬取新闻/公告页面"""
        result = await self.fetch(url)
        
        if not result.success:
            return result
        
        try:
            soup = BeautifulSoup(result.data, 'html.parser')
            
            news_items = []
            # 常见新闻列表选择器
            article_selectors = ["article", ".news-item", ".press-release", ".blog-post"]
            
            for selector in article_selectors:
                articles = soup.select(selector)
                for article in articles[:10]:  # 限制数量
                    news_item = self._parse_news_article(article)
                    if news_item:
                        news_item["competitor"] = competitor_name
                        news_item["source_url"] = url
                        news_items.append(news_item)
            
            result.data = {
                "competitor": competitor_name,
                "url": url,
                "type": "news",
                "crawled_at": datetime.now().isoformat(),
                "items": news_items
            }
            
            logger.info(f"Successfully crawled news from {competitor_name}: {len(news_items)} items")
            
        except Exception as e:
            logger.error(f"Error parsing news page {url}: {str(e)}")
            result.error = str(e)
        
        return result
    
    def _parse_price(self, price_text: str) -> Dict[str, Any]:
        """解析价格文本"""
        import re
        
        prices = {}
        # 匹配各种价格格式
        patterns = [
            r'\$([\d,]+\.?\d*)',
            r'€([\d,]+\.?\d*)',
            r'£([\d,]+\.?\d*)',
            r'([\d,]+\.?\d*)\s*USD',
            r'([\d,]+\.?\d*)\s*元'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, price_text)
            if matches:
                prices["raw"] = price_text
                prices["amount"] = float(matches[0].replace(",", ""))
                break
        
        return prices
    
    def _parse_specifications(self, spec_element) -> Dict[str, str]:
        """解析规格参数"""
        specs = {}
        
        # 尝试解析表格
        rows = spec_element.find_all("tr")
        if rows:
            for row in rows:
                cells = row.find_all(["td", "th"])
                if len(cells) >= 2:
                    key = cells[0].get_text(strip=True)
                    value = cells[1].get_text(strip=True)
                    specs[key] = value
        else:
            # 尝试解析 dl/dt/dd
            dts = spec_element.find_all("dt")
            dds = spec_element.find_all("dd")
            for dt, dd in zip(dts, dds):
                specs[dt.get_text(strip=True)] = dd.get_text(strip=True)
        
        return specs
    
    def _parse_news_article(self, article) -> Dict[str, Any]:
        """解析新闻文章"""
        news_item = {}
        
        # 标题
        title_elem = article.find(["h1", "h2", "h3", ".title", ".headline"])
        if title_elem:
            news_item["title"] = title_elem.get_text(strip=True)
        
        # 日期
        date_elem = article.find("time") or article.find(class_=["date", "published"])
        if date_elem:
            news_item["date"] = date_elem.get_text(strip=True)
        
        # 摘要
        summary_elem = article.find(["p", ".summary", ".excerpt", ".description"])
        if summary_elem:
            news_item["summary"] = summary_elem.get_text(strip=True)
        
        # 链接
        link_elem = article.find("a")
        if link_elem and link_elem.get("href"):
            news_item["url"] = link_elem["href"]
        
        return news_item if "title" in news_item else None
    
    def detect_changes(self, old_data: Dict, new_data: Dict) -> List[Dict[str, Any]]:
        """检测数据变更"""
        changes = []
        
        # 检测价格变更
        old_price = old_data.get("price", {}).get("amount")
        new_price = new_data.get("price", {}).get("amount")
        if old_price and new_price and old_price != new_price:
            changes.append({
                "type": "price",
                "field": "price",
                "old_value": old_price,
                "new_value": new_price,
                "significance": "high" if abs(new_price - old_price) / old_price > 0.1 else "medium"
            })
        
        # 检测规格变更
        old_specs = old_data.get("specifications", {})
        new_specs = new_data.get("specifications", {})
        
        for key in set(old_specs.keys()) | set(new_specs.keys()):
            old_val = old_specs.get(key)
            new_val = new_specs.get(key)
            if old_val != new_val:
                changes.append({
                    "type": "spec",
                    "field": key,
                    "old_value": old_val,
                    "new_value": new_val,
                    "significance": "high"
                })
        
        return changes
