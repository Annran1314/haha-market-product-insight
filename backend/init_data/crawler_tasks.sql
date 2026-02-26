-- 爬虫任务初始化数据

-- 清空现有爬虫任务数据
DELETE FROM crawler_tasks;

-- 插入爬虫任务数据
INSERT INTO crawler_tasks (task_name, task_type, target_url, target_platform, target_region, status, progress, items_crawled, items_saved, error_message, schedule_type, cron_expression, logs, created_at, started_at, completed_at, next_run_at) VALUES
-- 1. 竞品官网爬虫 - 已完成
('Micromart官网爬虫', 'competitor', 'https://micromart.com', 'website', '北美', 'completed', 100.0, 15, 15, NULL, 'daily', '0 2 * * *', '["开始爬取Micromart官网", "爬取产品页面10个", "爬取新闻页面5个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 2 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 2. 竞品官网爬虫 - 已完成
('365官网爬虫', 'competitor', 'https://365retail.com', 'website', '欧洲', 'completed', 100.0, 12, 12, NULL, 'daily', '0 3 * * *', '["开始爬取365官网", "爬取产品页面8个", "爬取新闻页面4个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 3 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 3. 竞品官网爬虫 - 已完成
('sandstar官网爬虫', 'competitor', 'https://sandstar.jp', 'website', '日韩', 'completed', 100.0, 10, 10, NULL, 'daily', '0 4 * * *', '["开始爬取sandstar官网", "爬取产品页面6个", "爬取新闻页面4个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 4 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 4. 竞品官网爬虫 - 已完成
('Qingo官网爬虫', 'competitor', 'https://qingo.sg', 'website', '东南亚', 'completed', 100.0, 8, 8, NULL, 'daily', '0 5 * * *', '["开始爬取Qingo官网", "爬取产品页面5个", "爬取新闻页面3个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 5 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 5. 竞品官网爬虫 - 已完成
('Hiron官网爬虫', 'competitor', 'https://hiron.global', 'website', '全球', 'completed', 100.0, 9, 9, NULL, 'daily', '0 6 * * *', '["开始爬取Hiron官网", "爬取产品页面6个", "爬取新闻页面3个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 6 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 6. 社交媒体爬虫 - 已完成
('Instagram舆情爬虫', 'sentiment', 'https://instagram.com', 'Instagram', '全球', 'completed', 100.0, 50, 45, NULL, 'hourly', '0 * * * *', '["开始爬取Instagram", "搜索相关关键词", "爬取50条帖子", "过滤无效数据", "保存45条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 30 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 7. 社交媒体爬虫 - 已完成
('TikTok舆情爬虫', 'sentiment', 'https://tiktok.com', 'TikTok', '全球', 'completed', 100.0, 60, 52, NULL, 'hourly', '15 * * * *', '["开始爬取TikTok", "搜索相关关键词", "爬取60条视频", "过滤无效数据", "保存52条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 25 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 8. 社交媒体爬虫 - 已完成
('小红书舆情爬虫', 'sentiment', 'https://xiaohongshu.com', '小红书', '中国', 'completed', 100.0, 40, 35, NULL, 'hourly', '30 * * * *', '["开始爬取小红书", "搜索相关关键词", "爬取40条笔记", "过滤无效数据", "保存35条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 20 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 9. 社交媒体爬虫 - 已完成
('抖音舆情爬虫', 'sentiment', 'https://douyin.com', '抖音', '中国', 'completed', 100.0, 70, 62, NULL, 'hourly', '45 * * * *', '["开始爬取抖音", "搜索相关关键词", "爬取70条视频", "过滤无效数据", "保存62条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 35 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 10. 社交媒体爬虫 - 失败
('Facebook舆情爬虫', 'sentiment', 'https://facebook.com', 'Facebook', '全球', 'failed', 50.0, 25, 0, 'API rate limit exceeded', 'hourly', '0 * * * *', '["开始爬取Facebook", "搜索相关关键词", "爬取25条帖子", "遇到API限制", "任务失败"]', NOW() - INTERVAL '2 hours', NOW() - INTERVAL '2 hours 15 minutes', NULL, NOW() + INTERVAL '1 hour'),

-- 11. 新闻爬虫 - 已完成
('Google News爬虫', 'market', 'https://news.google.com', 'Google News', '全球', 'completed', 100.0, 30, 28, NULL, 'every_6_hours', '0 */6 * * *', '["开始爬取Google News", "搜索相关关键词", "爬取30条新闻", "过滤无效数据", "保存28条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 45 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 12. 新闻爬虫 - 已完成
('行业新闻网站爬虫', 'market', 'https://retailtechnews.com', 'news_website', '全球', 'completed', 100.0, 20, 18, NULL, 'every_6_hours', '30 */6 * * *', '["开始爬取行业新闻", "爬取20条新闻", "过滤无效数据", "保存18条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 30 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 13. 新闻爬虫 - 进行中
('科技新闻爬虫', 'market', 'https://techcrunch.com', 'news_website', '全球', 'running', 60.0, 15, 0, NULL, 'every_6_hours', '0 */6 * * *', '["开始爬取科技新闻", "搜索相关关键词", "已爬取15条新闻", "正在处理数据"]', NOW() - INTERVAL '30 minutes', NOW() - INTERVAL '30 minutes', NULL, NOW() + INTERVAL '5 hours 30 minutes'),

-- 14. 新闻爬虫 - 失败
('财经新闻爬虫', 'market', 'https://bloomberg.com', 'news_website', '全球', 'failed', 30.0, 10, 0, 'Connection timeout', 'every_6_hours', '30 */6 * * *', '["开始爬取财经新闻", "尝试连接网站", "连接超时", "任务失败"]', NOW() - INTERVAL '7 hours', NOW() - INTERVAL '7 hours 10 minutes', NULL, NOW() + INTERVAL '5 hours'),

-- 15. 新闻爬虫 - 已完成
('零售新闻爬虫', 'market', 'https://retaildive.com', 'news_website', '全球', 'completed', 100.0, 25, 22, NULL, 'every_6_hours', '0 */6 * * *', '["开始爬取零售新闻", "爬取25条新闻", "过滤无效数据", "保存22条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 40 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 16. 竞品官网爬虫 - 已完成
('EasyGo官网爬虫', 'competitor', 'https://easygo.com', 'website', '北美', 'completed', 100.0, 14, 14, NULL, 'daily', '0 7 * * *', '["开始爬取EasyGo官网", "爬取产品页面9个", "爬取新闻页面5个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 7 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 17. 竞品官网爬虫 - 已完成
('SmartBuy官网爬虫', 'competitor', 'https://smartbuy.eu', 'website', '欧洲', 'completed', 100.0, 11, 11, NULL, 'daily', '0 8 * * *', '["开始爬取SmartBuy官网", "爬取产品页面7个", "爬取新闻页面4个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 8 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 18. 竞品官网爬虫 - 已完成
('TechMart官网爬虫', 'competitor', 'https://techmart.co.jp', 'website', '日韩', 'completed', 100.0, 13, 13, NULL, 'daily', '0 9 * * *', '["开始爬取TechMart官网", "爬取产品页面8个", "爬取新闻页面5个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 9 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 19. 竞品官网爬虫 - 已完成
('AsiaShop官网爬虫', 'competitor', 'https://asiashop.sg', 'website', '东南亚', 'completed', 100.0, 9, 9, NULL, 'daily', '0 10 * * *', '["开始爬取AsiaShop官网", "爬取产品页面6个", "爬取新闻页面3个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 10 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 20. 竞品官网爬虫 - 已完成
('GlobalRetail官网爬虫', 'competitor', 'https://globalretail.com', 'website', '全球', 'completed', 100.0, 12, 12, NULL, 'daily', '0 11 * * *', '["开始爬取GlobalRetail官网", "爬取产品页面8个", "爬取新闻页面4个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 11 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 21. 竞品官网爬虫 - 运行中
('NextGen官网爬虫', 'competitor', 'https://nextgenretail.com', 'website', '北美', 'running', 75.0, 10, 0, NULL, 'daily', '0 12 * * *', '["开始爬取NextGen官网", "爬取产品页面7个", "爬取新闻页面3个", "正在处理数据"]', NOW() - INTERVAL '30 minutes', NOW() - INTERVAL '30 minutes', NULL, NOW() + INTERVAL '23 hours 30 minutes'),

-- 22. 竞品官网爬虫 - 失败
('FutureShop官网爬虫', 'competitor', 'https://futureshop.com', 'website', '欧洲', 'failed', 40.0, 5, 0, 'Website maintenance', 'daily', '0 13 * * *', '["开始爬取FutureShop官网", "尝试连接网站", "网站维护中", "任务失败"]', NOW() - INTERVAL '2 days', NOW() - INTERVAL '2 days 1 hour', NULL, NOW() + INTERVAL '1 day'),

-- 23. 社交媒体爬虫 - 已完成
('Twitter舆情爬虫', 'sentiment', 'https://twitter.com', 'Twitter', '全球', 'completed', 100.0, 45, 40, NULL, 'hourly', '10 * * * *', '["开始爬取Twitter", "搜索相关关键词", "爬取45条推文", "过滤无效数据", "保存40条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 25 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 24. 社交媒体爬虫 - 已完成
('LinkedIn舆情爬虫', 'sentiment', 'https://linkedin.com', 'LinkedIn', '全球', 'completed', 100.0, 35, 30, NULL, 'hourly', '20 * * * *', '["开始爬取LinkedIn", "搜索相关关键词", "爬取35条帖子", "过滤无效数据", "保存30条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 20 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 25. 社交媒体爬虫 - 已完成
('YouTube舆情爬虫', 'sentiment', 'https://youtube.com', 'YouTube', '全球', 'completed', 100.0, 55, 48, NULL, 'hourly', '35 * * * *', '["开始爬取YouTube", "搜索相关关键词", "爬取55条视频", "过滤无效数据", "保存48条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 30 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 26. 社交媒体爬虫 - 已完成
('微博舆情爬虫', 'sentiment', 'https://weibo.com', '微博', '中国', 'completed', 100.0, 65, 58, NULL, 'hourly', '50 * * * *', '["开始爬取微博", "搜索相关关键词", "爬取65条微博", "过滤无效数据", "保存58条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 35 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 27. 社交媒体爬虫 - 运行中
('知乎舆情爬虫', 'sentiment', 'https://zhihu.com', '知乎', '中国', 'running', 65.0, 30, 0, NULL, 'hourly', '55 * * * *', '["开始爬取知乎", "搜索相关关键词", "爬取30条问答", "正在处理数据"]', NOW() - INTERVAL '20 minutes', NOW() - INTERVAL '20 minutes', NULL, NOW() + INTERVAL '40 minutes'),

-- 28. 社交媒体爬虫 - 失败
('Pinterest舆情爬虫', 'sentiment', 'https://pinterest.com', 'Pinterest', '全球', 'failed', 60.0, 20, 0, 'Login required', 'hourly', '0 * * * *', '["开始爬取Pinterest", "尝试访问页面", "需要登录", "任务失败"]', NOW() - INTERVAL '3 hours', NOW() - INTERVAL '3 hours 15 minutes', NULL, NOW() + INTERVAL '1 hour'),

-- 29. 新闻爬虫 - 已完成
('Bloomberg新闻爬虫', 'market', 'https://bloomberg.com', 'news_website', '全球', 'completed', 100.0, 22, 20, NULL, 'every_6_hours', '15 */6 * * *', '["开始爬取Bloomberg", "爬取22条新闻", "过滤无效数据", "保存20条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 35 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 30. 新闻爬虫 - 已完成
('Reuters新闻爬虫', 'market', 'https://reuters.com', 'news_website', '全球', 'completed', 100.0, 28, 25, NULL, 'every_6_hours', '45 */6 * * *', '["开始爬取Reuters", "爬取28条新闻", "过滤无效数据", "保存25条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 45 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 31. 新闻爬虫 - 已完成
('CNBC新闻爬虫', 'market', 'https://cnbc.com', 'news_website', '全球', 'completed', 100.0, 24, 21, NULL, 'every_6_hours', '0 */6 * * *', '["开始爬取CNBC", "爬取24条新闻", "过滤无效数据", "保存21条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 30 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 32. 新闻爬虫 - 已完成
('Financial Times爬虫', 'market', 'https://ft.com', 'news_website', '全球', 'completed', 100.0, 18, 16, NULL, 'every_6_hours', '30 */6 * * *', '["开始爬取Financial Times", "爬取18条新闻", "过滤无效数据", "保存16条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 25 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 33. 新闻爬虫 - 运行中
('Wall Street Journal爬虫', 'market', 'https://wsj.com', 'news_website', '全球', 'running', 55.0, 12, 0, NULL, 'every_6_hours', '0 */6 * * *', '["开始爬取Wall Street Journal", "爬取12条新闻", "正在处理数据"]', NOW() - INTERVAL '2 hours', NOW() - INTERVAL '2 hours', NULL, NOW() + INTERVAL '4 hours'),

-- 34. 新闻爬虫 - 失败
('New York Times爬虫', 'market', 'https://nytimes.com', 'news_website', '全球', 'failed', 25.0, 8, 0, 'Paywall detected', 'every_6_hours', '30 */6 * * *', '["开始爬取New York Times", "尝试访问页面", "遇到付费墙", "任务失败"]', NOW() - INTERVAL '8 hours', NOW() - INTERVAL '8 hours 10 minutes', NULL, NOW() + INTERVAL '4 hours'),

-- 35. 新闻爬虫 - 已完成
('TechRadar爬虫', 'market', 'https://techradar.com', 'news_website', '全球', 'completed', 100.0, 26, 23, NULL, 'every_6_hours', '15 */6 * * *', '["开始爬取TechRadar", "爬取26条新闻", "过滤无效数据", "保存23条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 40 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 36. 新闻爬虫 - 已完成
('Wired爬虫', 'market', 'https://wired.com', 'news_website', '全球', 'completed', 100.0, 21, 19, NULL, 'every_6_hours', '45 */6 * * *', '["开始爬取Wired", "爬取21条新闻", "过滤无效数据", "保存19条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 35 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 37. 竞品官网爬虫 - 已完成
('QuickMart官网爬虫', 'competitor', 'https://quickmart.com', 'website', '北美', 'completed', 100.0, 13, 13, NULL, 'daily', '0 14 * * *', '["开始爬取QuickMart官网", "爬取产品页面8个", "爬取新闻页面5个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 14 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 38. 竞品官网爬虫 - 已完成
('ValueShop官网爬虫', 'competitor', 'https://valueshop.eu', 'website', '欧洲', 'completed', 100.0, 10, 10, NULL, 'daily', '0 15 * * *', '["开始爬取ValueShop官网", "爬取产品页面6个", "爬取新闻页面4个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 15 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 39. 竞品官网爬虫 - 已完成
('JapanTech官网爬虫', 'competitor', 'https://japantech.jp', 'website', '日韩', 'completed', 100.0, 12, 12, NULL, 'daily', '0 16 * * *', '["开始爬取JapanTech官网", "爬取产品页面7个", "爬取新闻页面5个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 16 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 40. 竞品官网爬虫 - 已完成
('SEAShop官网爬虫', 'competitor', 'https://seashop.asia', 'website', '东南亚', 'completed', 100.0, 8, 8, NULL, 'daily', '0 17 * * *', '["开始爬取SEAShop官网", "爬取产品页面5个", "爬取新闻页面3个", "数据处理完成", "任务完成"]', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day 17 hours', NOW() - INTERVAL '1 day', NOW() + INTERVAL '1 day'),

-- 41. 社交媒体爬虫 - 已完成
('Reddit舆情爬虫', 'sentiment', 'https://reddit.com', 'Reddit', '全球', 'completed', 100.0, 40, 35, NULL, 'hourly', '5 * * * *', '["开始爬取Reddit", "搜索相关关键词", "爬取40条帖子", "过滤无效数据", "保存35条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 20 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 42. 社交媒体爬虫 - 已完成
('Facebook舆情爬虫2', 'sentiment', 'https://facebook.com', 'Facebook', '全球', 'completed', 100.0, 35, 32, NULL, 'hourly', '25 * * * *', '["开始爬取Facebook", "搜索相关关键词", "爬取35条帖子", "过滤无效数据", "保存32条有效数据", "任务完成"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour 25 minutes', NOW() - INTERVAL '1 hour', NOW() + INTERVAL '1 hour'),

-- 43. 新闻爬虫 - 已完成
('Business Insider爬虫', 'market', 'https://businessinsider.com', 'news_website', '全球', 'completed', 100.0, 23, 20, NULL, 'every_6_hours', '0 */6 * * *', '["开始爬取Business Insider", "爬取23条新闻", "过滤无效数据", "保存20条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 30 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 44. 新闻爬虫 - 已完成
('Forbes爬虫', 'market', 'https://forbes.com', 'news_website', '全球', 'completed', 100.0, 19, 17, NULL, 'every_6_hours', '30 */6 * * *', '["开始爬取Forbes", "爬取19条新闻", "过滤无效数据", "保存17条有效数据", "任务完成"]', NOW() - INTERVAL '6 hours', NOW() - INTERVAL '6 hours 25 minutes', NOW() - INTERVAL '6 hours', NOW() + INTERVAL '6 hours'),

-- 45. 新闻爬虫 - 运行中
('The Verge爬虫', 'market', 'https://theverge.com', 'news_website', '全球', 'running', 70.0, 14, 0, NULL, 'every_6_hours', '15 */6 * * *', '["开始爬取The Verge", "爬取14条新闻", "正在处理数据"]', NOW() - INTERVAL '1 hour', NOW() - INTERVAL '1 hour', NULL, NOW() + INTERVAL '5 hours');

-- 验证插入结果
SELECT COUNT(*) AS task_count FROM crawler_tasks;
SELECT status, COUNT(*) AS count FROM crawler_tasks GROUP BY status;
SELECT task_type, COUNT(*) AS count FROM crawler_tasks GROUP BY task_type;
