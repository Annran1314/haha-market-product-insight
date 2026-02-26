-- HAHA 全球市场竞品情报系统 - 主初始化文件
-- 执行顺序：用户 → 竞品 → 市场情报 → 舆情 → 销售对垒卡片 → 知识库 → 爬虫任务

-- 设置执行参数
PRAGMA foreign_keys = OFF;

-- 1. 用户数据
.read init_data/users.sql

-- 2. 竞品和产品数据
.read init_data/competitors.sql

-- 3. 市场情报和报告数据
.read init_data/market_intelligence.sql

-- 4. 舆情数据和情感分析
.read init_data/sentiment_data.sql

-- 5. 销售对垒卡片和产品对比
.read init_data/battle_cards.sql

-- 6. 知识库数据
.read init_data/knowledge_base.sql

-- 7. 爬虫任务数据
.read init_data/crawler_tasks.sql

-- 恢复外键约束
PRAGMA foreign_keys = ON;

-- 验证总数据量
SELECT '用户数量' AS table_name, COUNT(*) AS count FROM users
UNION ALL
SELECT '竞品数量' AS table_name, COUNT(*) AS count FROM competitors
UNION ALL
SELECT '竞品产品数量' AS table_name, COUNT(*) AS count FROM competitor_products
UNION ALL
SELECT '竞品变更数量' AS table_name, COUNT(*) AS count FROM competitor_changes
UNION ALL
SELECT '市场情报数量' AS table_name, COUNT(*) AS count FROM market_intelligences
UNION ALL
SELECT '市场报告数量' AS table_name, COUNT(*) AS count FROM market_reports
UNION ALL
SELECT '舆情数据数量' AS table_name, COUNT(*) AS count FROM sentiment_data
UNION ALL
SELECT '情感分析数量' AS table_name, COUNT(*) AS count FROM sentiment_analyses
UNION ALL
SELECT '销售对垒卡片数量' AS table_name, COUNT(*) AS count FROM battle_cards
UNION ALL
SELECT '产品对比数量' AS table_name, COUNT(*) AS count FROM product_comparisons
UNION ALL
SELECT '知识文档数量' AS table_name, COUNT(*) AS count FROM knowledge_documents
UNION ALL
SELECT '知识分块数量' AS table_name, COUNT(*) AS count FROM knowledge_chunks
UNION ALL
SELECT '爬虫任务数量' AS table_name, COUNT(*) AS count FROM crawler_tasks;

-- 初始化完成信息
SELECT '初始化完成！' AS message, datetime('now') AS timestamp;
