import json
import hashlib
from typing import Any, Optional, Dict, List
from datetime import timedelta
import redis
from loguru import logger

from app.core.config import settings


class CacheService:
    """Redis缓存服务"""
    
    _instance = None
    _redis_client = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._redis_client is None:
            try:
                self._redis_client = redis.Redis(
                    host=getattr(settings, 'REDIS_HOST', 'localhost'),
                    port=getattr(settings, 'REDIS_PORT', 6379),
                    db=getattr(settings, 'REDIS_DB', 0),
                    password=getattr(settings, 'REDIS_PASSWORD', None),
                    decode_responses=True,
                    socket_timeout=5,
                    socket_connect_timeout=5
                )
                self._redis_client.ping()
                logger.info("Redis connection established")
            except Exception as e:
                logger.warning(f"Redis connection failed: {e}, using in-memory cache fallback")
                self._redis_client = None
                self._memory_cache = {}
    
    def _get_cache_key(self, prefix: str, *args, **kwargs) -> str:
        """生成缓存键"""
        key_parts = [prefix]
        
        for arg in args:
            if arg is not None:
                key_parts.append(str(arg))
        
        for k, v in sorted(kwargs.items()):
            if v is not None:
                key_parts.append(f"{k}:{v}")
        
        key = ":".join(key_parts)
        
        if len(key) > 200:
            key_hash = hashlib.md5(key.encode()).hexdigest()
            return f"{prefix}:{key_hash}"
        
        return key
    
    def get(self, key: str) -> Optional[Any]:
        """获取缓存"""
        try:
            if self._redis_client:
                value = self._redis_client.get(key)
                if value:
                    return json.loads(value)
            else:
                cache_item = self._memory_cache.get(key)
                if cache_item:
                    import time
                    if cache_item['expires_at'] > time.time():
                        return cache_item['value']
                    else:
                        del self._memory_cache[key]
            return None
        except Exception as e:
            logger.error(f"Cache get error: {e}")
            return None
    
    def set(self, key: str, value: Any, ttl: int = 300) -> bool:
        """设置缓存"""
        try:
            if self._redis_client:
                self._redis_client.setex(key, ttl, json.dumps(value, default=str))
            else:
                import time
                self._memory_cache[key] = {
                    'value': value,
                    'expires_at': time.time() + ttl
                }
                if len(self._memory_cache) > 1000:
                    self._cleanup_memory_cache()
            return True
        except Exception as e:
            logger.error(f"Cache set error: {e}")
            return False
    
    def delete(self, key: str) -> bool:
        """删除缓存"""
        try:
            if self._redis_client:
                self._redis_client.delete(key)
            else:
                self._memory_cache.pop(key, None)
            return True
        except Exception as e:
            logger.error(f"Cache delete error: {e}")
            return False
    
    def delete_pattern(self, pattern: str) -> int:
        """删除匹配模式的所有缓存"""
        try:
            if self._redis_client:
                keys = self._redis_client.keys(pattern)
                if keys:
                    return self._redis_client.delete(*keys)
            else:
                import fnmatch
                keys_to_delete = [k for k in self._memory_cache if fnmatch.fnmatch(k, pattern)]
                for k in keys_to_delete:
                    del self._memory_cache[k]
                return len(keys_to_delete)
            return 0
        except Exception as e:
            logger.error(f"Cache delete pattern error: {e}")
            return 0
    
    def _cleanup_memory_cache(self):
        """清理内存缓存"""
        import time
        current_time = time.time()
        expired_keys = [
            k for k, v in self._memory_cache.items() 
            if v['expires_at'] <= current_time
        ]
        for k in expired_keys:
            del self._memory_cache[k]
    
    def cache_response(self, prefix: str, ttl: int = 300):
        """缓存装饰器"""
        def decorator(func):
            async def wrapper(*args, **kwargs):
                cache_key = self._get_cache_key(prefix, *args, **kwargs)
                
                cached = self.get(cache_key)
                if cached is not None:
                    return cached
                
                result = await func(*args, **kwargs)
                
                self.set(cache_key, result, ttl)
                
                return result
            return wrapper
        return decorator
    
    def get_or_set(self, key: str, func, ttl: int = 300) -> Any:
        """获取或设置缓存"""
        cached = self.get(key)
        if cached is not None:
            return cached
        
        result = func()
        self.set(key, result, ttl)
        return result
    
    async def aget_or_set(self, key: str, func, ttl: int = 300) -> Any:
        """异步获取或设置缓存"""
        cached = self.get(key)
        if cached is not None:
            return cached
        
        result = await func()
        self.set(key, result, ttl)
        return result
    
    def incr(self, key: str, amount: int = 1) -> int:
        """计数器增加"""
        try:
            if self._redis_client:
                return self._redis_client.incrby(key, amount)
            else:
                current = self._memory_cache.get(key, {'value': 0})['value']
                new_value = current + amount
                self._memory_cache[key] = {'value': new_value, 'expires_at': float('inf')}
                return new_value
        except Exception as e:
            logger.error(f"Cache incr error: {e}")
            return 0
    
    def get_stats(self) -> Dict:
        """获取缓存统计"""
        try:
            if self._redis_client:
                info = self._redis_client.info()
                return {
                    'type': 'redis',
                    'connected_clients': info.get('connected_clients', 0),
                    'used_memory_human': info.get('used_memory_human', '0B'),
                    'total_keys': self._redis_client.dbsize(),
                    'uptime_in_seconds': info.get('uptime_in_seconds', 0)
                }
            else:
                return {
                    'type': 'memory',
                    'total_keys': len(self._memory_cache),
                    'max_keys': 1000
                }
        except Exception as e:
            return {'type': 'error', 'error': str(e)}


cache = CacheService()


CACHE_PREFIXES = {
    'dashboard': 'dash',
    'competitor': 'comp',
    'market': 'mkt',
    'sentiment': 'sent',
    'product': 'prod',
    'knowledge': 'know',
    'crawler': 'craw'
}

CACHE_TTLS = {
    'dashboard_overview': 60,
    'dashboard_charts': 300,
    'competitor_list': 600,
    'competitor_detail': 300,
    'market_intelligence': 300,
    'sentiment_data': 180,
    'product_analysis': 600,
    'knowledge_search': 3600,
    'crawler_status': 30
}


def get_cache_key(prefix: str, *args, **kwargs) -> str:
    """生成缓存键"""
    return cache._get_cache_key(prefix, *args, **kwargs)


def cache_result(prefix: str, ttl: int = 300):
    """缓存结果装饰器"""
    return cache.cache_response(prefix, ttl)
