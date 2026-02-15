-- 创建数据库
CREATE DATABASE haha_intel;

-- 创建专用用户
CREATE USER haha_user WITH PASSWORD 'haha2024secure';

-- 授予权限
GRANT ALL PRIVILEGES ON DATABASE haha_intel TO haha_user;

-- 连接到 haha_intel 数据库后执行
\c haha_intel

-- 授予 schema 权限
GRANT ALL ON SCHEMA public TO haha_user;

-- 创建 UUID 扩展
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
