# HAHA 市场&产品洞察系统 - 生产部署指南

## 1. 环境要求

### 服务器要求
- CPU: 4核+
- 内存: 8GB+
- 存储: 100GB+
- 操作系统: Ubuntu 22.04 / CentOS 8+

### 软件要求
- Docker 24.0+
- Docker Compose 2.20+
- PostgreSQL 18
- Redis 7.0+

---

## 2. 快速部署

### 2.1 克隆项目
```bash
git clone <repository-url>
cd haha-intel
```

### 2.2 配置环境变量
```bash
cp backend/.env.example backend/.env
```

编辑 `.env` 文件：
```env
DEBUG=false
SECRET_KEY=your-production-secret-key-here
DATABASE_URL=postgresql://haha_user:password@postgres:5432/haha_intel
REDIS_URL=redis://redis:6379/0

OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
```

### 2.3 启动服务
```bash
docker-compose up -d
```

### 2.4 初始化数据库
```bash
docker-compose exec backend alembic upgrade head
docker-compose exec backend python scripts/init_data.py
```

---

## 3. HTTPS 配置

### 3.1 使用 Let's Encrypt (推荐)

#### 安装 Certbot
```bash
sudo apt update
sudo apt install certbot python3-certbot-nginx
```

#### 获取证书
```bash
sudo certbot certonly --standalone -d your-domain.com
```

#### 自动续期
```bash
sudo crontab -e
# 添加以下行
0 0 1 * * certbot renew --quiet --post-hook "docker-compose restart nginx"
```

### 3.2 使用自签名证书 (开发环境)

```bash
mkdir -p deploy/nginx/ssl
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout deploy/nginx/ssl/privkey.pem \
  -out deploy/nginx/ssl/fullchain.pem \
  -subj "/CN=localhost"
```

---

## 4. Nginx 配置

### 4.1 配置文件位置
- 主配置: `deploy/nginx/nginx.conf`
- SSL证书: `deploy/nginx/ssl/`

### 4.2 重载配置
```bash
docker-compose exec nginx nginx -s reload
```

### 4.3 测试配置
```bash
docker-compose exec nginx nginx -t
```

---

## 5. 日志配置

### 5.1 日志位置
- 后端日志: `/var/log/haha-intel/backend/`
- Nginx日志: `/var/log/haha-intel/nginx/`
- 爬虫日志: `/var/log/haha-intel/crawler/`

### 5.2 日志轮转
创建 `/etc/logrotate.d/haha-intel`:
```
/var/log/haha-intel/**/*.log {
    daily
    rotate 30
    compress
    delaycompress
    missingok
    notifempty
    create 0640 www-data www-data
    sharedscripts
    postrotate
        docker-compose restart backend
    endscript
}
```

---

## 6. 监控配置

### 6.1 Prometheus + Grafana

#### docker-compose.monitoring.yml
```yaml
version: '3.8'

services:
  prometheus:
    image: prom/prometheus:latest
    volumes:
      - ./deploy/monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    ports:
      - "9090:9090"
    
  grafana:
    image: grafana/grafana:latest
    volumes:
      - grafana_data:/var/lib/grafana
    ports:
      - "3001:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin

volumes:
  prometheus_data:
  grafana_data:
```

### 6.2 健康检查端点
- 后端: `http://localhost:8000/health`
- 数据库: `pg_isready -h localhost -p 5432`
- Redis: `redis-cli ping`

---

## 7. 备份策略

### 7.1 数据库备份
```bash
pg_dump -U haha_user -d haha_intel > backup_$(date +%Y%m%d).sql
```

### 7.2 自动备份脚本
```bash
#!/bin/bash
BACKUP_DIR="/backup/haha-intel"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

docker-compose exec -T postgres pg_dump -U haha_user haha_intel > $BACKUP_DIR/db_$DATE.sql

find $BACKUP_DIR -name "*.sql" -mtime +7 -delete
```

---

## 8. 安全加固

### 8.1 防火墙配置
```bash
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw allow 22/tcp
sudo ufw enable
```

### 8.2 安全检查清单
- [ ] 更改默认密码
- [ ] 配置 HTTPS
- [ ] 启用防火墙
- [ ] 配置 API 限流
- [ ] 设置安全响应头
- [ ] 定期更新依赖

---

## 9. 故障排查

### 9.1 常见问题

#### 后端无法启动
```bash
docker-compose logs backend
```

#### 数据库连接失败
```bash
docker-compose exec postgres psql -U haha_user -d haha_intel
```

#### Nginx 502 错误
```bash
docker-compose ps
docker-compose logs nginx
```

### 9.2 性能调优
```bash
# 查看资源使用
docker stats

# 查看日志
docker-compose logs -f --tail=100
```

---

## 10. 更新部署

```bash
git pull
docker-compose build
docker-compose up -d
docker-compose exec backend alembic upgrade head
```
