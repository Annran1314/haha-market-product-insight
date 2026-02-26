-- 用户初始化数据
-- 密码格式：bcrypt加密，对应明文密码为 admin123 或 password123

-- 清空现有用户数据
DELETE FROM users;

-- 插入用户数据
INSERT INTO users (username, email, hashed_password, is_active, is_admin, created_at, updated_at) VALUES
('admin', 'admin@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, true, NOW(), NOW()),
('analyst', 'analyst@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
('product', 'product@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
('sales', 'sales@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
-- 新增用户
('marketing', 'marketing@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
('tech', 'tech@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
('finance', 'finance@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
('hr', 'hr@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
('operations', 'operations@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
('support', 'support@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
('intern', 'intern@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW()),
('guest', 'guest@haha.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BoWBPfGK2e', true, false, NOW(), NOW());

-- 验证插入结果
SELECT COUNT(*) AS user_count FROM users;
