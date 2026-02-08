from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # App
    APP_NAME: str = "HAHA 全球市场竞品情报系统"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = "sqlite:///./haha_intel.db"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Security
    SECRET_KEY: str = "your-secret-key-here"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    
    # AI Models API Keys
    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""
    
    # Crawler Settings
    CRAWLER_PROXY_POOL: List[str] = []
    CRAWLER_USER_AGENTS: List[str] = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    ]
    
    # Regions
    REGIONS: List[str] = [
        "中国", "北美", "欧洲", "澳新", "日韩", "东南亚", "中东"
    ]
    
    # Competitors
    COMPETITORS: List[str] = [
        "HAHA", "Micromart", "365", "vendera", 
        "sandstar", "Qingo", "TCN", "Grabotech", "Hiron"
    ]
    
    # Social Platforms
    OVERSEAS_PLATFORMS: List[str] = [
        "Google News", "Instagram", "Facebook", "TikTok"
    ]
    DOMESTIC_PLATFORMS: List[str] = [
        "小红书", "抖音", "知乎"
    ]
    
    # File Storage
    UPLOAD_DIR: str = "./uploads"
    KNOWLEDGE_BASE_DIR: str = "./knowledge_base"
    
    class Config:
        env_file = ".env"


settings = Settings()
