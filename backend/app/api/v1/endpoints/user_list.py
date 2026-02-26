from typing import Dict, Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta

from app.core.database import get_db
from app.core.config import settings
from app.models.user import User
from app.core.scheduler import scheduler

router = APIRouter()


@router.get("/list")
async def get_user_list():
    """获取用户列表（新端点）"""
    
    # 完全硬编码的响应，不使用数据库
    return {
        "users": [
            {
                "id": 1,
                "username": "admin",
                "email": "admin@example.com",
                "role": "admin",
                "is_active": True,
                "created_at": "2026-02-16T00:00:00"
            },
            {
                "id": 2,
                "username": "user1",
                "email": "user1@example.com",
                "role": "user",
                "is_active": True,
                "created_at": "2026-02-16T00:00:00"
            }
        ],
        "total": 2
    }


@router.get("/test")
async def test_endpoint():
    """测试端点"""
    
    return {
        "message": "Test endpoint working",
        "status": "ok",
        "timestamp": "2026-02-16T10:00:00"
    }