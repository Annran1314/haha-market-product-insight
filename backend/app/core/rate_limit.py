from typing import Dict, Optional
from datetime import datetime, timedelta
from collections import defaultdict
import time
from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from loguru import logger

from app.core.cache import cache


class RateLimiter:
    """API限流器"""
    
    def __init__(
        self,
        requests_per_minute: int = 60,
        requests_per_hour: int = 1000,
        burst_size: int = 10
    ):
        self.requests_per_minute = requests_per_minute
        self.requests_per_hour = requests_per_hour
        self.burst_size = burst_size
        self._memory_store: Dict[str, list] = defaultdict(list)
    
    def _get_client_key(self, request: Request) -> str:
        """获取客户端标识"""
        forwarded = request.headers.get("X-Forwarded-For")
        if forwarded:
            return forwarded.split(",")[0].strip()
        
        real_ip = request.headers.get("X-Real-IP")
        if real_ip:
            return real_ip
        
        if request.client:
            return request.client.host
        
        return "unknown"
    
    def _clean_old_requests(self, requests: list, window_seconds: int) -> list:
        """清理过期请求记录"""
        cutoff = time.time() - window_seconds
        return [r for r in requests if r > cutoff]
    
    def is_allowed(self, request: Request) -> tuple:
        """检查是否允许请求"""
        client_key = self._get_client_key(request)
        current_time = time.time()
        
        cache_key = f"rate_limit:{client_key}"
        
        if cache._redis_client:
            try:
                minute_key = f"{cache_key}:minute"
                hour_key = f"{cache_key}:hour"
                
                minute_count = cache._redis_client.get(minute_key)
                hour_count = cache._redis_client.get(hour_key)
                
                minute_count = int(minute_count) if minute_count else 0
                hour_count = int(hour_count) if hour_count else 0
                
                if minute_count >= self.requests_per_minute:
                    return False, f"超过每分钟请求限制 ({self.requests_per_minute})"
                
                if hour_count >= self.requests_per_hour:
                    return False, f"超过每小时请求限制 ({self.requests_per_hour})"
                
                pipe = cache._redis_client.pipeline()
                pipe.incr(minute_key)
                pipe.expire(minute_key, 60)
                pipe.incr(hour_key)
                pipe.expire(hour_key, 3600)
                pipe.execute()
                
                return True, None
                
            except Exception as e:
                logger.warning(f"Redis rate limit error: {e}, using memory fallback")
        
        requests = self._memory_store[client_key]
        
        requests = self._clean_old_requests(requests, 3600)
        
        minute_ago = current_time - 60
        minute_requests = len([r for r in requests if r > minute_ago])
        
        if minute_requests >= self.requests_per_minute:
            return False, f"超过每分钟请求限制 ({self.requests_per_minute})"
        
        if len(requests) >= self.requests_per_hour:
            return False, f"超过每小时请求限制 ({self.requests_per_hour})"
        
        requests.append(current_time)
        self._memory_store[client_key] = requests
        
        return True, None


class RateLimitMiddleware(BaseHTTPMiddleware):
    """API限流中间件"""
    
    EXEMPT_PATHS = [
        "/docs",
        "/openapi.json",
        "/redoc",
        "/health",
        "/api/v1/admin/health"
    ]
    
    def __init__(self, app, **kwargs):
        super().__init__(app)
        self.limiter = RateLimiter(**kwargs)
    
    async def dispatch(self, request: Request, call_next):
        path = request.url.path
        
        for exempt_path in self.EXEMPT_PATHS:
            if path.startswith(exempt_path):
                return await call_next(request)
        
        if path.startswith("/api/"):
            is_allowed, error_msg = self.limiter.is_allowed(request)
            
            if not is_allowed:
                logger.warning(f"Rate limit exceeded for {request.client.host if request.client else 'unknown'}: {error_msg}")
                
                return JSONResponse(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    content={
                        "detail": error_msg,
                        "type": "rate_limit_exceeded"
                    },
                    headers={
                        "Retry-After": "60",
                        "X-RateLimit-Limit": str(self.limiter.requests_per_minute),
                        "X-RateLimit-Remaining": "0"
                    }
                )
        
        response = await call_next(request)
        
        response.headers["X-RateLimit-Limit"] = str(self.limiter.requests_per_minute)
        response.headers["X-RateLimit-Remaining"] = str(
            max(0, self.limiter.requests_per_minute - 1)
        )
        
        return response


def setup_rate_limit(app, **kwargs):
    """配置限流中间件"""
    app.add_middleware(RateLimitMiddleware, **kwargs)
