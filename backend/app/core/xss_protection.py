import re
import html
from typing import Dict, Any, Optional
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from loguru import logger


class XSSProtection:
    """XSS防护工具"""
    
    DANGEROUS_PATTERNS = [
        r'<script[^>]*>.*?</script>',
        r'javascript:',
        r'on\w+\s*=',
        r'<iframe[^>]*>',
        r'<object[^>]*>',
        r'<embed[^>]*>',
        r'<form[^>]*>',
        r'expression\s*\(',
        r'vbscript:',
        r'data:text/html',
    ]
    
    @staticmethod
    def sanitize_string(value: str) -> str:
        """清理字符串中的危险内容"""
        if not isinstance(value, str):
            return value
        
        sanitized = html.escape(value)
        
        for pattern in XSSProtection.DANGEROUS_PATTERNS:
            sanitized = re.sub(pattern, '', sanitized, flags=re.IGNORECASE)
        
        return sanitized
    
    @staticmethod
    def sanitize_dict(data: Dict) -> Dict:
        """递归清理字典中的所有字符串"""
        if not isinstance(data, dict):
            return data
        
        result = {}
        for key, value in data.items():
            if isinstance(value, str):
                result[key] = XSSProtection.sanitize_string(value)
            elif isinstance(value, dict):
                result[key] = XSSProtection.sanitize_dict(value)
            elif isinstance(value, list):
                result[key] = XSSProtection.sanitize_list(value)
            else:
                result[key] = value
        
        return result
    
    @staticmethod
    def sanitize_list(data: list) -> list:
        """递归清理列表中的所有字符串"""
        if not isinstance(data, list):
            return data
        
        result = []
        for item in data:
            if isinstance(item, str):
                result.append(XSSProtection.sanitize_string(item))
            elif isinstance(item, dict):
                result.append(XSSProtection.sanitize_dict(item))
            elif isinstance(item, list):
                result.append(XSSProtection.sanitize_list(item))
            else:
                result.append(item)
        
        return result
    
    @staticmethod
    def contains_xss(value: str) -> bool:
        """检查字符串是否包含XSS攻击"""
        if not isinstance(value, str):
            return False
        
        for pattern in XSSProtection.DANGEROUS_PATTERNS:
            if re.search(pattern, value, re.IGNORECASE):
                return True
        
        return False
    
    @staticmethod
    def validate_input(data: Any, max_length: int = 10000) -> tuple:
        """验证输入数据"""
        if isinstance(data, str):
            if len(data) > max_length:
                return False, f"输入长度超过限制 ({max_length})"
            
            if XSSProtection.contains_xss(data):
                return False, "输入包含不安全内容"
        
        elif isinstance(data, dict):
            for key, value in data.items():
                is_valid, error = XSSProtection.validate_input(value, max_length)
                if not is_valid:
                    return False, error
        
        elif isinstance(data, list):
            for item in data:
                is_valid, error = XSSProtection.validate_input(item, max_length)
                if not is_valid:
                    return False, error
        
        return True, None


class XSSProtectionMiddleware(BaseHTTPMiddleware):
    """XSS防护中间件"""
    
    async def dispatch(self, request: Request, call_next):
        if request.method in ["POST", "PUT", "PATCH"]:
            try:
                content_type = request.headers.get("content-type", "")
                
                if "application/json" in content_type:
                    body = await request.body()
                    
                    if body:
                        import json
                        try:
                            data = json.loads(body)
                            
                            if isinstance(data, dict):
                                data = XSSProtection.sanitize_dict(data)
                            elif isinstance(data, list):
                                data = XSSProtection.sanitize_list(data)
                            
                            import asyncio
                            from starlette.datastructures import Bytes
                            
                            new_body = json.dumps(data).encode()
                            
                            async def receive():
                                return {"type": "http.request", "body": new_body}
                            
                            request._receive = receive
                            
                        except json.JSONDecodeError:
                            pass
                
            except Exception as e:
                logger.warning(f"XSS middleware error: {e}")
        
        response = await call_next(request)
        
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Content-Security-Policy"] = "default-src 'self'"
        
        return response


def sanitize_input(data: Any) -> Any:
    """清理输入数据"""
    if isinstance(data, str):
        return XSSProtection.sanitize_string(data)
    elif isinstance(data, dict):
        return XSSProtection.sanitize_dict(data)
    elif isinstance(data, list):
        return XSSProtection.sanitize_list(data)
    return data


def validate_input(data: Any, max_length: int = 10000) -> tuple:
    """验证输入数据"""
    return XSSProtection.validate_input(data, max_length)
