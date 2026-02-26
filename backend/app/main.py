from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
import json
import traceback

from app.core.config import settings
from app.core.database import engine, Base
from app.core.rate_limit import RateLimitMiddleware
from app.core.xss_protection import XSSProtectionMiddleware
from app.api.v1.router import api_router


class UTF8ResponseMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        if response.headers.get("content-type", "").startswith("application/json"):
            response.headers["content-type"] = "application/json; charset=utf-8"
        return response


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="HAHA 全球市场竞品情报系统",
    description="从情报感知到战略决策的闭环引擎",
    version="1.0.0",
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None
)

app.add_middleware(UTF8ResponseMiddleware)

# 暂时注释掉XSS保护中间件进行测试
# app.add_middleware(
#     XSSProtectionMiddleware
# )

# 暂时注释掉速率限制中间件进行测试
# app.add_middleware(
#     RateLimitMiddleware,
#     requests_per_minute=60,
#     requests_per_hour=1000,
#     burst_size=10
# )

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.DEBUG else ["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    max_age=3600,
)

app.include_router(api_router, prefix="/api/v1")


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    error_detail = traceback.format_exc()
    print(f"ERROR: {error_detail}")
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc), "traceback": error_detail}
    )


@app.get("/")
async def root():
    return {
        "message": "HAHA 全球市场竞品情报系统 API",
        "version": "1.0.0",
        "docs": "/docs" if settings.DEBUG else "disabled"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "version": "1.0.0",
        "debug": settings.DEBUG
    }
