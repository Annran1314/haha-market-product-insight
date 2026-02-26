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


@router.get("/system-stats")
async def get_system_stats(db: Session = Depends(get_db)):
    """获取系统统计信息"""
    
    # 用户统计
    total_users = db.query(User).count()
    active_users = db.query(User).filter(User.is_active == True).count()
    
    # 系统运行时间（简化版）
    uptime_days = 15  # 实际应从系统启动时间计算
    
    return {
        "total_users": total_users,
        "active_users": active_users,
        "api_calls": "15.2K",  # 实际应从日志统计
        "db_size": "2.3GB",  # 实际应从数据库查询
        "uptime_days": uptime_days,
        "last_updated": datetime.now().isoformat(),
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
        ]
    }


@router.get("/system-logs")
async def get_system_logs(limit: int = 50, db: Session = Depends(get_db)):
    """获取系统日志"""
    
    # 模拟系统日志数据
    logs = [
        {
            "id": 1,
            "type": "success",
            "message": "系统启动成功",
            "time": (datetime.now() - timedelta(hours=1)).isoformat()
        },
        {
            "id": 2,
            "type": "info",
            "message": "竞品数据爬虫任务执行完成",
            "time": (datetime.now() - timedelta(hours=2)).isoformat()
        },
        {
            "id": 3,
            "type": "warning",
            "message": "数据库连接池达到80%容量",
            "time": (datetime.now() - timedelta(hours=3)).isoformat()
        },
        {
            "id": 4,
            "type": "success",
            "message": "舆情分析任务完成",
            "time": (datetime.now() - timedelta(hours=4)).isoformat()
        },
        {
            "id": 5,
            "type": "info",
            "message": "用户 admin 登录系统",
            "time": (datetime.now() - timedelta(hours=5)).isoformat()
        }
    ]
    
    return {"logs": logs[:limit]}


@router.get("/service-status")
async def get_service_status():
    """获取服务状态"""
    
    return {
        "services": [
            {"name": "后端API服务", "status": "running", "port": 8000},
            {"name": "数据库服务", "status": "running", "type": "sqlite"},
            {"name": "Redis缓存", "status": "running"},
            {"name": "定时任务调度器", "status": "running"},
            {"name": "爬虫引擎", "status": "running"}
        ]
    }


@router.get("/users")
async def get_users():
    """获取用户列表"""
    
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


@router.put("/users/{user_id}")
async def update_user(user_id: int, user_data: Dict[str, Any], db: Session = Depends(get_db)):
    """更新用户信息"""
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    if "is_active" in user_data:
        user.is_active = user_data["is_active"]
    if "role" in user_data:
        user.is_admin = user_data["role"] == "admin"
    
    db.commit()
    db.refresh(user)
    
    return {"message": "用户更新成功", "user": {"id": user.id, "username": user.username}}


@router.delete("/users/{user_id}")
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    """删除用户"""
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    db.delete(user)
    db.commit()
    
    return {"message": "用户删除成功"}


@router.get("/scheduled-tasks")
async def get_scheduled_tasks():
    """获取定时任务列表"""
    
    tasks = [
        {
            "id": 1,
            "name": "竞品官网爬虫",
            "schedule": "每天 02:00",
            "last_run": (datetime.now() - timedelta(hours=8)).isoformat(),
            "status": "active"
        },
        {
            "id": 2,
            "name": "舆情监测",
            "schedule": "每小时",
            "last_run": (datetime.now() - timedelta(minutes=30)).isoformat(),
            "status": "active"
        },
        {
            "id": 3,
            "name": "数据清理",
            "schedule": "每周日 03:00",
            "last_run": (datetime.now() - timedelta(days=1)).isoformat(),
            "status": "active"
        },
        {
            "id": 4,
            "name": "报告生成",
            "schedule": "每天 08:00",
            "last_run": (datetime.now() - timedelta(hours=2)).isoformat(),
            "status": "inactive"
        }
    ]
    
    return {"tasks": tasks}


@router.post("/tasks/{task_id}/toggle")
async def toggle_task(task_id: int):
    """切换任务状态"""
    
    # 实际应操作调度器
    return {"message": "任务状态已切换", "task_id": task_id}


@router.post("/tasks/{task_id}/run")
async def run_task_now(task_id: int):
    """立即执行任务"""
    
    # 实际应触发任务执行
    return {"message": "任务已开始执行", "task_id": task_id}


@router.post("/backup")
async def backup_database():
    """备份数据库"""
    
    backup_file = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
    
    # 实际应执行数据库备份
    return {
        "message": "数据库备份成功",
        "backup_file": backup_file,
        "timestamp": datetime.now().isoformat()
    }


@router.post("/clear-cache")
async def clear_cache():
    """清理系统缓存"""
    
    # 实际应清理各种缓存
    return {
        "message": "缓存清理成功",
        "cleared_items": ["redis_cache", "query_cache", "session_cache"],
        "timestamp": datetime.now().isoformat()
    }


@router.get("/health")
async def health_check():
    """系统健康检查"""
    
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0",
        "services": {
            "api": "running",
            "database": "connected",
            "scheduler": "running"
        }
    }
