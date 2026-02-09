# 数据库配置指南

## 1. 数据库选择

### 推荐数据库：PostgreSQL

**推荐理由**：
- **功能强大**：支持复杂查询、JSON数据类型、全文搜索等高级特性
- **可靠性高**：事务处理和数据一致性保证更好
- **扩展性好**：支持分区表、外部数据集成等特性
- **开源免费**：无licensing成本
- **适合市场情报系统**：能够处理复杂的数据分析和存储需求

## 2. PostgreSQL安装指南

### Windows系统安装

1. **下载安装包**
   - 访问 [PostgreSQL官网](https://www.postgresql.org/download/windows/)
   - 下载最新版本的安装包

2. **运行安装程序**
   - 双击安装包，按照向导进行安装
   - 记住设置的超级用户密码
   - 保持默认端口 5432

3. **验证安装**
   - 打开命令提示符
   - 输入 `psql --version` 检查版本

### Linux系统安装

1. **使用包管理器安装**
   ```bash
   # Ubuntu/Debian
   sudo apt update
   sudo apt install postgresql postgresql-contrib
   
   # CentOS/RHEL
   sudo yum install postgresql-server postgresql-contrib
   sudo postgresql-setup --initdb
   sudo systemctl start postgresql
   sudo systemctl enable postgresql
   ```

2. **设置密码**
   ```bash
   sudo -u postgres psql
   \password postgres
   ```

## 3. 数据库配置

### 3.1 创建数据库和用户

1. **登录PostgreSQL**
   ```bash
   psql -U postgres -h localhost
   ```

2. **创建用户**
   ```sql
   CREATE USER admin WITH PASSWORD 'password';
   ALTER USER admin WITH SUPERUSER;
   ```

3. **创建数据库**
   ```sql
   CREATE DATABASE haha_intel OWNER admin;
   ```

4. **退出**
   ```sql
   \q
   ```

### 3.2 配置环境变量

1. **创建.env文件**
   ```bash
   cp .env.example .env
   ```

2. **编辑.env文件**
   ```
   # Database
   DATABASE_URL=postgresql://admin:password@localhost:5432/haha_intel
   ```

## 4. 数据库迁移

### 4.1 使用Alembic进行迁移

1. **安装Alembic**
   ```bash
   pip install alembic
   ```

2. **初始化Alembic**
   ```bash
   alembic init alembic
   ```

3. **配置alembic.ini**
   - 修改 `sqlalchemy.url` 为 PostgreSQL 连接字符串

4. **配置env.py**
   - 确保正确导入模型和配置

5. **创建迁移脚本**
   ```bash
   alembic revision --autogenerate -m "Initial migration"
   ```

6. **执行迁移**
   ```bash
   alembic upgrade head
   ```

### 4.2 自动创建表结构

系统启动时会自动创建表结构（如果使用SQLite）：
```python
# 在 main.py 中
Base.metadata.create_all(bind=engine)
```

## 5. 不同环境配置

### 5.1 开发环境

```
# .env
DATABASE_URL=sqlite:///./haha_intel.db
```

### 5.2 测试环境

```
# .env
DATABASE_URL=postgresql://admin:password@localhost:5432/haha_intel_test
```

### 5.3 生产环境

```
# .env
DATABASE_URL=postgresql://admin:password@postgres-server:5432/haha_intel
```

## 6. 性能优化

### 6.1 连接池配置

```python
# 在 database.py 中
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {},
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
    pool_recycle=3600
)
```

### 6.2 索引优化

为频繁查询的字段添加索引：

```python
# 在模型中
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)  # 添加索引
    email = Column(String, unique=True, index=True)     # 添加索引
```

### 6.3 查询优化

- 使用 `selectinload` 或 `joinedload` 减少N+1查询
- 避免在循环中执行数据库操作
- 使用批量插入和更新

## 7. 备份与恢复

### 7.1 备份数据库

```bash
# 备份整个数据库
pg_dump -U admin -d haha_intel > backup.sql

# 备份特定表
pg_dump -U admin -d haha_intel -t users > users_backup.sql
```

### 7.2 恢复数据库

```bash
# 恢复数据库
psql -U admin -d haha_intel < backup.sql
```

## 8. 常见问题与解决方案

### 8.1 连接失败

**问题**：`psycopg2.OperationalError: connection refused`

**解决方案**：
- 检查PostgreSQL服务是否运行
- 验证连接字符串是否正确
- 确认防火墙是否允许端口5432

### 8.2 权限错误

**问题**：`psycopg2.errors.InsufficientPrivilege`

**解决方案**：
- 确保用户有正确的权限
- 检查数据库所有者设置

### 8.3 迁移失败

**问题**：`alembic.util.exc.CommandError: Can't locate revision identified by`

**解决方案**：
- 检查迁移脚本是否正确
- 确保所有模型都已正确导入
- 考虑重新初始化迁移环境

### 8.4 性能问题

**问题**：查询速度慢

**解决方案**：
- 添加适当的索引
- 优化查询语句
- 考虑使用缓存
- 调整PostgreSQL配置参数

## 9. 数据库监控

### 9.1 内置工具

- **pgAdmin**：图形化管理工具
- **psql**：命令行工具
- **pg_stat_statements**：查询统计

### 9.2 监控指标

- 连接数
- 查询执行时间
- 缓存命中率
- 磁盘使用情况

## 10. 部署建议

### 10.1 开发环境

- 使用SQLite，无需额外配置
- 快速启动和测试

### 10.2 生产环境

- 使用PostgreSQL
- 配置定期备份
- 设置监控
- 考虑使用PostgreSQL集群以提高可用性

## 11. 代码示例

### 11.1 数据库连接测试

```python
from sqlalchemy import create_engine
from app.core.config import settings

try:
    engine = create_engine(settings.DATABASE_URL)
    with engine.connect() as connection:
        print("数据库连接成功!")
except Exception as e:
    print(f"数据库连接失败: {e}")
```

### 11.2 执行查询

```python
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User

db = next(get_db())
try:
    # 查询所有用户
    users = db.query(User).all()
    print(f"找到 {len(users)} 个用户")
    
    # 创建新用户
    new_user = User(
        username="testuser",
        email="test@example.com",
        hashed_password="hashed_password"
    )
    db.add(new_user)
    db.commit()
    print("用户创建成功!")
except Exception as e:
    db.rollback()
    print(f"操作失败: {e}")
finally:
    db.close()
```

## 12. 总结

PostgreSQL是市场情报系统的理想选择，它提供了强大的功能和可靠的性能。通过本指南，您可以：

1. 安装和配置PostgreSQL
2. 设置数据库连接
3. 使用Alembic进行数据库迁移
4. 优化数据库性能
5. 解决常见问题

正确配置和使用PostgreSQL将为系统提供稳定、高效的数据存储和处理能力，支持市场情报系统的持续发展。