-- 舆情数据和情感分析初始化数据

-- 清空现有舆情相关数据
DELETE FROM sentiment_analyses;
DELETE FROM sentiment_data;

-- 插入舆情数据
INSERT INTO sentiment_data (platform, region, content, author, post_url, post_date, engagement_score, raw_data, created_at) VALUES
-- Instagram 数据
('Instagram', '北美', 'Just tried the new HAHA Pro vending machine. The AI recognition is amazing! It accurately identified all my items and the payment was seamless. #SmartRetail #HAHA', 'user_john', 'https://instagram.com/p/haha-pro-review', NOW() - INTERVAL '3 days', 150, '{}', NOW()),
('Instagram', '欧洲', 'The 365 smart cabinet near my office is so convenient. Love the contactless payment option and the selection is great. #Convenience #SmartRetail', 'sarah_eu', 'https://instagram.com/p/365-cabinet', NOW() - INTERVAL '5 days', 89, '{}', NOW()),

-- Facebook 数据
('Facebook', '中国', 'HAHA just installed a new smart vending machine in our office building. It''s so cool - it remembers my preferences and suggests products I might like. Highly recommend!', 'li_wei', 'https://facebook.com/post/haha-office', NOW() - INTERVAL '2 days', 203, '{}', NOW()),
('Facebook', '日韩', 'Sandstar''s new vision recognition technology is impressive, but the price is a bit high for small businesses. Still, the technology is amazing.', 'taro_japan', 'https://facebook.com/post/sandstar-review', NOW() - INTERVAL '4 days', 127, '{}', NOW()),

-- TikTok 数据
('TikTok', '东南亚', 'Qingo vending machine in Singapore - super affordable and easy to use! Just scan the QR code and you''re good to go. #TikTok #SmartRetail', 'tiktok_user', 'https://tiktok.com/@user/video/qingo-review', NOW() - INTERVAL '1 day', 2500, '{}', NOW()),
('TikTok', '澳新', 'Vendera''s customer service is top-notch! Had an issue with my vending machine and they responded within hours. Great support!', 'aussie_user', 'https://tiktok.com/@aussie/video/vendera-service', NOW() - INTERVAL '6 days', 956, '{}', NOW()),

-- 小红书数据
('小红书', '中国', 'HAHA智能售货机体验分享：颜值高，功能全，支付方便，识别准确率高，强烈推荐给办公室和商场使用！#智能零售 #HAHA', '小红书用户', 'https://xiaohongshu.com/post/haha-review', NOW() - INTERVAL '3 days', 328, '{}', NOW()),
('小红书', '中国', '体验了Micromart的智能售货机，技术确实不错，但是价格有点贵，而且售后服务响应有点慢。#智能零售 #Micromart', '购物达人', 'https://xiaohongshu.com/post/micromart-review', NOW() - INTERVAL '7 days', 156, '{}', NOW()),

-- 抖音数据
('抖音', '中国', 'HAHA新一代智能售货机太牛了！AI视觉识别准确率超高，支付速度快，界面也很友好，必须给个赞！#抖音 #智能零售', '抖音用户', 'https://douyin.com/video/haha-new', NOW() - INTERVAL '2 days', 5890, '{}', NOW()),
('抖音', '中国', 'TCN的智能售货机外观不错，但是功能有点单一，希望能增加更多支付方式和AI功能。#抖音 #智能零售', '科技爱好者', 'https://douyin.com/video/tcn-review', NOW() - INTERVAL '5 days', 1245, '{}', NOW()),

-- 知乎数据
('知乎', '中国', '如何评价HAHA的智能零售解决方案？从技术角度来看，他们的AI视觉识别技术确实领先行业，而且产品稳定性也不错，值得推荐。', '技术专家', 'https://zhihu.com/question/haha-evaluation', NOW() - INTERVAL '4 days', 89, '{}', NOW()),
('知乎', '中国', '作为便利店老板，我使用过多个品牌的智能售货机，HAHA的性价比最高，功能齐全，售后服务也很到位。', '便利店老板', 'https://zhihu.com/question/vending-machines', NOW() - INTERVAL '6 days', 123, '{}', NOW()),

-- Google News 数据
('Google News', '全球', 'Smart retail market continues to grow with new innovations from companies like HAHA, Micromart, and Sandstar. The industry is expected to reach $1 trillion by 2030.', 'news_aggregator', 'https://news.google.com/article/smart-retail-growth', NOW() - INTERVAL '10 days', 45, '{}', NOW()),
('Google News', '全球', 'AI-powered vending machines are becoming more popular in urban areas, with HAHA leading the market in China and Micromart dominating in North America.', 'tech_reporter', 'https://news.google.com/article/ai-vending', NOW() - INTERVAL '12 days', 67, '{}', NOW()),

-- Instagram 数据（额外）
('Instagram', '中东', 'MideastVend''s premium smart cabinet is absolutely stunning! The gold finish and advanced features make it perfect for luxury malls. #LuxuryRetail #MideastVend', 'dubai_influencer', 'https://instagram.com/p/mideastvend-premium', NOW() - INTERVAL '4 days', 320, '{}', NOW()),
('Instagram', '澳新', 'PacificVend''s tourism-focused vending machine saved my day at the airport. Multiple payment options and great selection! #TravelEssentials #PacificVend', 'travel_blogger', 'https://instagram.com/p/pacificvend-airport', NOW() - INTERVAL '7 days', 189, '{}', NOW()),
('Instagram', '东南亚', 'AsiaVend''s mobile payment integration is so convenient for us in Singapore. No more fumbling for cash! #Cashless #AsiaVend', 'sg_foodie', 'https://instagram.com/p/asiavend-payment', NOW() - INTERVAL '2 days', 256, '{}', NOW()),
('Instagram', '欧洲', 'NordicRetail''s eco-friendly smart cabinet is a game-changer. Love that it''s made from recycled materials! #SustainableRetail #NordicRetail', 'eco_influencer', 'https://instagram.com/p/nordicretail-eco', NOW() - INTERVAL '6 days', 412, '{}', NOW()),

-- Facebook 数据（额外）
('Facebook', '北美', 'GlobalVend''s partnership with our convenience store chain has been fantastic. Their smart vending machines have increased sales by 30%!', 'store_owner', 'https://facebook.com/post/globalvend-partnership', NOW() - INTERVAL '3 days', 156, '{}', NOW()),
('Facebook', '欧洲', 'EuroShop''s customer service is exceptional. They helped us customize our smart retail solution to fit our specific needs.', 'retail_manager', 'https://facebook.com/post/euroshop-service', NOW() - INTERVAL '5 days', 98, '{}', NOW()),
('Facebook', '澳新', 'AusVend''s local support team is incredible. They respond quickly and always solve our issues efficiently.', 'cafe_owner', 'https://facebook.com/post/ausvend-support', NOW() - INTERVAL '4 days', 123, '{}', NOW()),
('Facebook', '中东', 'MideastVend''s government connections helped us secure a contract for our smart city project. Impressive network!', 'project_manager', 'https://facebook.com/post/mideastvend-government', NOW() - INTERVAL '6 days', 87, '{}', NOW()),

-- TikTok 数据（额外）
('TikTok', '中国', 'FutureVend''s AI prediction system is mind-blowing! It stocked exactly what I wanted before I even knew I wanted it. #AI #FutureVend', 'tech_enthusiast', 'https://tiktok.com/@tech/video/futurevend-ai', NOW() - INTERVAL '1 day', 8900, '{}', NOW()),
('TikTok', '北美', 'RapidVend''s quick deployment service is perfect for our pop-up events. They set up in under an hour! #EventTech #RapidVend', 'event_planner', 'https://tiktok.com/@event/video/rapidvend-setup', NOW() - INTERVAL '3 days', 3456, '{}', NOW()),
('TikTok', '欧洲', 'EcoVend''s energy-efficient smart cabinet has reduced our electricity bills by 40%. Game-changer for small businesses! #EnergySaving #EcoVend', 'small_business', 'https://tiktok.com/@smallbiz/video/ecovend-energy', NOW() - INTERVAL '2 days', 5678, '{}', NOW()),
('TikTok', '日韩', 'NipponTech''s robot vending machine is so cool! It greets customers and helps with product selection. #Robotics #NipponTech', 'tech_tok', 'https://tiktok.com/@tech/video/nippontech-robot', NOW() - INTERVAL '4 days', 7890, '{}', NOW()),

-- 小红书数据（额外）
('小红书', '中国', 'SmartVend的智能售货机外观设计很时尚，放在我们公司大厅很有科技感，员工都很喜欢使用。#智能零售 #SmartVend', '办公室主任', 'https://xiaohongshu.com/post/smartvend-office', NOW() - INTERVAL '3 days', 289, '{}', NOW()),
('小红书', '中国', 'TechVend的视觉识别技术确实很强大，识别速度快而且准确率高，就是价格有点高，适合预算充足的企业。#智能零售 #TechVend', '科技评测', 'https://xiaohongshu.com/post/techvend-vision', NOW() - INTERVAL '5 days', 198, '{}', NOW()),
('小红书', '中国', 'AsiaVend的移动支付集成做得很好，支持各种本地支付方式，在东南亚出差时使用非常方便。#智能零售 #AsiaVend', '商务人士', 'https://xiaohongshu.com/post/asiavend-payment', NOW() - INTERVAL '7 days', 156, '{}', NOW()),
('小红书', '中国', 'HiTechVend的专业智能售货机功能非常强大，适合我们这种大型商场使用，售后服务也很到位。#智能零售 #HiTechVend', '商场经理', 'https://xiaohongshu.com/post/hitechvend-mall', NOW() - INTERVAL '4 days', 312, '{}', NOW()),

-- 抖音数据（额外）
('抖音', '中国', 'GlobalVend的全球布局能力很强，我们在多个国家的分店都使用他们的智能售货机，管理起来很方便。#抖音 #智能零售', '连锁品牌', 'https://douyin.com/video/globalvend-global', NOW() - INTERVAL '2 days', 4567, '{}', NOW()),
('抖音', '中国', 'NextVend的元宇宙零售解决方案太酷了！可以虚拟试用产品，未来感十足，强烈推荐科技爱好者体验。#抖音 #智能零售', '科技博主', 'https://douyin.com/video/nextvend-metaverse', NOW() - INTERVAL '1 day', 9876, '{}', NOW()),
('抖音', '中国', 'KORetail的智能柜在韩国很受欢迎，功能齐全，外观时尚，适合高端场所使用。#抖音 #智能零售', '韩国留学生', 'https://douyin.com/video/koretail-korea', NOW() - INTERVAL '3 days', 2345, '{}', NOW()),
('抖音', '中国', 'SEAVend的东南亚定制版智能售货机很适合当地市场，支持多种语言和支付方式，非常贴心。#抖音 #智能零售', '海外创业者', 'https://douyin.com/video/seavend-seasia', NOW() - INTERVAL '4 days', 1890, '{}', NOW()),

-- 知乎数据（额外）
('知乎', '中国', '从技术角度分析，FutureVend的AI预测系统采用了先进的机器学习算法，预测准确率达到95%以上，确实处于行业领先水平。', 'AI专家', 'https://zhihu.com/question/futurevend-ai', NOW() - INTERVAL '3 days', 156, '{}', NOW()),
('知乎', '中国', '作为连锁便利店的技术总监，我认为RapidVend的快速部署方案非常适合我们的扩张需求，大大降低了我们的运营成本。', '技术总监', 'https://zhihu.com/question/rapidvend-deployment', NOW() - INTERVAL '5 days', 189, '{}', NOW()),
('知乎', '中国', 'EcoVend的环保智能零售解决方案不仅符合可持续发展理念，而且长期运营成本更低，值得企业考虑。', ' sustainability专家', 'https://zhihu.com/question/ecovend-sustainable', NOW() - INTERVAL '4 days', 123, '{}', NOW()),
('知乎', '中国', 'NextVend的元宇宙零售技术虽然还处于早期阶段，但代表了行业的未来发展方向，值得关注和投资。', '投资分析师', 'https://zhihu.com/question/nextvend-metaverse', NOW() - INTERVAL '6 days', 98, '{}', NOW()),

-- Google News 数据（额外）
('Google News', '全球', 'NextVend''s metaverse retail solution represents the future of smart retail, blending virtual and physical shopping experiences.', 'tech_analyst', 'https://news.google.com/article/nextvend-metaverse', NOW() - INTERVAL '8 days', 56, '{}', NOW()),
('Google News', '全球', 'EcoVend leads sustainable smart retail movement with energy-efficient solutions that reduce carbon footprint by 30%.', 'environmental_reporter', 'https://news.google.com/article/ecovend-sustainable', NOW() - INTERVAL '9 days', 78, '{}', NOW()),
('Google News', '全球', 'RapidVend''s quick deployment technology is revolutionizing pop-up retail, allowing brands to set up smart vending machines in under an hour.', 'retail_reporter', 'https://news.google.com/article/rapidvend-deployment', NOW() - INTERVAL '7 days', 65, '{}', NOW()),
('Google News', '全球', 'Smart retail market in Southeast Asia grows by 28% in 2026, led by local players like AsiaVend and SEAVend.', 'asia_reporter', 'https://news.google.com/article/se-asia-smart-retail', NOW() - INTERVAL '11 days', 43, '{}', NOW());

-- 插入情感分析数据
INSERT INTO sentiment_analyses (sentiment_data_id, aspect_scores, overall_sentiment, mentioned_brands, mentioned_products, summary, comparison_insights, created_at) VALUES
-- Instagram 分析
(1, '{"稳定性": 0.8, "外观": 0.9, "维护便利性": 0.7, "性价比": 0.8, "用户体验": 0.9, "售后服务": 0.8}', 0.85, '["HAHA"]', '["HAHA Pro"]', '用户对HAHA Pro智能售货机的AI识别功能和支付体验给予高度评价，整体情感非常正面。', 'HAHA Pro在AI识别准确性和支付便利性方面表现出色，相比竞品具有明显优势。', NOW()),
(2, '{"稳定性": 0.7, "外观": 0.8, "维护便利性": 0.6, "性价比": 0.7, "用户体验": 0.8, "售后服务": 0.6}', 0.75, '["365"]', '["365 Smart Cabinet"]', '用户对365智能柜的便利性和非接触支付功能表示满意，整体情感正面。', '365智能柜在便利性方面表现良好，但在维护便利性和售后服务方面还有提升空间。', NOW()),

-- Facebook 分析
(3, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.8, "性价比": 0.9, "用户体验": 0.9, "售后服务": 0.9}', 0.9, '["HAHA"]', '["HAHA Smart Vending Machine"]', '用户对HAHA智能售货机的个性化推荐功能和整体体验给予高度评价，情感非常正面。', 'HAHA智能售货机在个性化推荐和用户体验方面表现突出，明显优于市场平均水平。', NOW()),
(4, '{"稳定性": 0.8, "外观": 0.9, "维护便利性": 0.7, "性价比": 0.5, "用户体验": 0.8, "售后服务": 0.6}', 0.7, '["Sandstar"]', '["Sandstar Vision"]', '用户对Sandstar的视觉识别技术表示认可，但对价格表示担忧，整体情感中性偏正面。', 'Sandstar在技术创新方面领先，但价格较高，可能影响中小企业的采用意愿。', NOW()),

-- TikTok 分析
(5, '{"稳定性": 0.7, "外观": 0.8, "维护便利性": 0.8, "性价比": 0.9, "用户体验": 0.8, "售后服务": 0.7}', 0.8, '["Qingo"]', '["Qingo Go"]', '用户对Qingo售货机的价格和使用便利性给予正面评价，情感积极。', 'Qingo在性价比和使用便利性方面表现出色，适合东南亚市场的价格敏感用户。', NOW()),
(6, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.9, "性价比": 0.8, "用户体验": 0.7, "售后服务": 0.95}', 0.85, '["vendera"]', '["Vendera Max"]', '用户对vendera的客户服务给予高度评价，整体情感非常正面。', 'vendera在售后服务方面表现突出，这是其核心竞争优势之一。', NOW()),

-- 小红书分析
(7, '{"稳定性": 0.9, "外观": 0.9, "维护便利性": 0.8, "性价比": 0.8, "用户体验": 0.9, "售后服务": 0.8}', 0.85, '["HAHA"]', '["HAHA智能售货机"]', '用户对HAHA智能售货机的外观、功能和支付体验给予高度评价，情感非常正面。', 'HAHA智能售货机在外观设计和用户体验方面表现出色，适合高端场所使用。', NOW()),
(8, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.6, "性价比": 0.5, "用户体验": 0.7, "售后服务": 0.4}', 0.6, '["Micromart"]', '["Micromart Pro"]', '用户对Micromart的技术表示认可，但对价格和售后服务表示不满，整体情感中性偏负面。', 'Micromart在技术方面有优势，但价格较高且售后服务响应慢，影响用户满意度。', NOW()),

-- 抖音分析
(9, '{"稳定性": 0.9, "外观": 0.9, "维护便利性": 0.8, "性价比": 0.8, "用户体验": 0.95, "售后服务": 0.8}', 0.9, '["HAHA"]', '["HAHA新一代智能售货机"]', '用户对HAHA新一代智能售货机的AI识别准确率和支付速度给予高度评价，情感非常正面。', 'HAHA新一代智能售货机在AI技术应用方面处于行业领先地位，用户体验出色。', NOW()),
(10, '{"稳定性": 0.7, "外观": 0.8, "维护便利性": 0.6, "性价比": 0.7, "用户体验": 0.6, "售后服务": 0.6}', 0.65, '["TCN"]', '["TCN智能售货机"]', '用户对TCN智能售货机的外观表示认可，但对功能单一表示不满，整体情感中性。', 'TCN智能售货机在外观设计方面有优势，但功能不够丰富，需要加强AI功能和支付方式支持。', NOW()),

-- 知乎分析
(11, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.8, "性价比": 0.8, "用户体验": 0.9, "售后服务": 0.8}', 0.85, '["HAHA"]', '["HAHA智能零售解决方案"]', '技术专家对HAHA的AI视觉识别技术和产品稳定性给予高度评价，情感非常正面。', 'HAHA在AI技术方面处于行业领先地位，产品稳定性和可靠性得到专业人士认可。', NOW()),
(12, '{"稳定性": 0.9, "外观": 0.7, "维护便利性": 0.8, "性价比": 0.9, "用户体验": 0.8, "售后服务": 0.9}', 0.85, '["HAHA"]', '["HAHA智能售货机"]', '便利店老板对HAHA智能售货机的性价比和售后服务给予高度评价，情感非常正面。', 'HAHA智能售货机在性价比和售后服务方面表现突出，特别适合商业场所使用。', NOW()),

-- Google News 分析
(13, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.7, "性价比": 0.8, "用户体验": 0.8, "售后服务": 0.7}', 0.75, '["HAHA", "Micromart", "Sandstar"]', '["智能零售解决方案"]', '新闻报道对智能零售市场的增长和技术创新给予正面评价，提到HAHA、Micromart和Sandstar等领先企业。', 'HAHA在智能零售技术方面处于领先地位，与Micromart和Sandstar共同推动行业发展。', NOW()),
(14, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.7, "性价比": 0.8, "用户体验": 0.8, "售后服务": 0.7}', 0.75, '["HAHA", "Micromart"]', '["AI-powered vending machines"]', '新闻报道对AI售货机的普及和市场格局给予正面评价，提到HAHA在中国市场领先，Micromart在北美市场占优。', 'HAHA和Micromart分别在不同地区市场占据领先地位，AI技术是行业发展的关键驱动力。', NOW()),

-- Instagram 分析（额外）
(15, '{"稳定性": 0.8, "外观": 0.95, "维护便利性": 0.7, "性价比": 0.6, "用户体验": 0.9, "售后服务": 0.8}', 0.8, '["MideastVend"]', '["MideastVend Premium Smart Cabinet"]', '用户对MideastVend高端智能柜的外观和功能给予高度评价，特别适合高端场所使用。', 'MideastVend在高端市场定位明确，外观设计和功能配置符合 luxury 客户需求。', NOW()),
(16, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.8, "性价比": 0.8, "用户体验": 0.9, "售后服务": 0.85}', 0.85, '["PacificVend"]', '["PacificVend Tourism Vending Machine"]', '用户对PacificVend旅游专用售货机的多支付选项和产品选择给予正面评价，适合机场等旅游场所。', 'PacificVend在旅游市场定位精准，多支付选项和产品选择满足游客需求。', NOW()),
(17, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.8, "性价比": 0.9, "用户体验": 0.9, "售后服务": 0.7}', 0.85, '["AsiaVend"]', '["AsiaVend Smart Vending Machine"]', '用户对AsiaVend的移动支付集成给予高度评价，特别适合新加坡等移动支付普及的地区。', 'AsiaVend在移动支付集成方面表现出色，符合东南亚市场需求。', NOW()),
(18, '{"稳定性": 0.8, "外观": 0.9, "维护便利性": 0.8, "性价比": 0.7, "用户体验": 0.8, "售后服务": 0.7}', 0.8, '["NordicRetail"]', '["NordicRetail Eco-friendly Smart Cabinet"]', '用户对NordicRetail环保智能柜的可持续材料和设计给予高度评价，符合环保理念。', 'NordicRetail在可持续发展方面表现突出，环保材料和设计是其核心竞争优势。', NOW()),

-- Facebook 分析（额外）
(19, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.9, "性价比": 0.8, "用户体验": 0.9, "售后服务": 0.85}', 0.87, '["GlobalVend"]', '["GlobalVend Smart Vending Machines"]', '便利店店主对GlobalVend的智能售货机提高销售额的效果给予高度评价，合作体验良好。', 'GlobalVend的智能售货机在提升销售方面效果显著，适合便利店等零售场景。', NOW()),
(20, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.8, "性价比": 0.7, "用户体验": 0.8, "售后服务": 0.95}', 0.82, '["EuroShop"]', '["EuroShop Smart Retail Solution"]', '零售经理对EuroShop的客户服务和定制化解决方案给予高度评价，服务体验出色。', 'EuroShop在客户服务和定制化方面表现突出，能够满足不同客户的特定需求。', NOW()),
(21, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.9, "性价比": 0.8, "用户体验": 0.7, "售后服务": 0.95}', 0.82, '["AusVend"]', '["AusVend Smart Vending Machine"]', '咖啡馆店主对AusVend的本地支持团队的响应速度和问题解决能力给予高度评价。', 'AusVend在本地支持和售后服务方面表现出色，这是其在澳新市场的竞争优势。', NOW()),
(22, '{"稳定性": 0.8, "外观": 0.8, "维护便利性": 0.7, "性价比": 0.7, "用户体验": 0.8, "售后服务": 0.7}', 0.75, '["MideastVend"]', '["MideastVend Smart City Solution"]', '项目经理对MideastVend的政府关系和网络给予正面评价，有助于获取智能城市项目。', 'MideastVend在政府关系和网络方面具有优势，适合参与大型智能城市项目。', NOW()),

-- TikTok 分析（额外）
(23, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.8, "性价比": 0.7, "用户体验": 0.95, "售后服务": 0.8}', 0.87, '["FutureVend"]', '["FutureVend AI Prediction System"]', '科技爱好者对FutureVend的AI预测系统给予高度评价，预测准确率和智能化程度令人印象深刻。', 'FutureVend在AI预测技术方面处于行业领先地位，智能化程度高。', NOW()),
(24, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.95, "性价比": 0.8, "用户体验": 0.8, "售后服务": 0.8}', 0.82, '["RapidVend"]', '["RapidVend Quick Deployment Service"]', '活动策划师对RapidVend的快速部署服务给予高度评价，特别适合快闪活动等临时场景。', 'RapidVend在快速部署方面表现突出，是其核心竞争优势。', NOW()),
(25, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.8, "性价比": 0.9, "用户体验": 0.8, "售后服务": 0.7}', 0.83, '["EcoVend"]', '["EcoVend Energy-efficient Smart Cabinet"]', '小企业主对EcoVend的节能智能柜降低电费的效果给予高度评价，长期运营成本优势明显。', 'EcoVend在能源效率方面表现突出，长期运营成本低是其核心优势。', NOW()),
(26, '{"稳定性": 0.8, "外观": 0.9, "维护便利性": 0.7, "性价比": 0.7, "用户体验": 0.95, "售后服务": 0.7}', 0.82, '["NipponTech"]', '["NipponTech Robot Vending Machine"]', '科技爱好者对NipponTech的机器人售货机的互动功能和用户体验给予高度评价，技术创新性强。', 'NipponTech在机器人技术和互动体验方面表现突出，技术创新性强。', NOW()),

-- 小红书分析（额外）
(27, '{"稳定性": 0.8, "外观": 0.95, "维护便利性": 0.8, "性价比": 0.8, "用户体验": 0.8, "售后服务": 0.7}', 0.82, '["SmartVend"]', '["SmartVend Smart Vending Machine"]', '办公室主任对SmartVend智能售货机的外观设计和科技感给予高度评价，适合办公场所使用。', 'SmartVend在外观设计和科技感方面表现突出，适合注重形象的办公场所。', NOW()),
(28, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.7, "性价比": 0.6, "用户体验": 0.9, "售后服务": 0.7}', 0.78, '["TechVend"]', '["TechVend Vision Recognition System"]', '科技评测对TechVend的视觉识别技术的速度和准确率给予高度评价，但对价格表示担忧。', 'TechVend在视觉识别技术方面处于领先地位，但价格较高，适合预算充足的企业。', NOW()),
(29, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.8, "性价比": 0.8, "用户体验": 0.9, "售后服务": 0.7}', 0.82, '["AsiaVend"]', '["AsiaVend Mobile Payment Integration"]', '商务人士对AsiaVend的移动支付集成给予高度评价，支持多种本地支付方式，适合东南亚出差使用。', 'AsiaVend在移动支付集成方面表现出色，适合支付方式多样的东南亚市场。', NOW()),
(30, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.8, "性价比": 0.8, "用户体验": 0.9, "售后服务": 0.9}', 0.87, '["HiTechVend"]', '["HiTechVend Professional Smart Vending Machine"]', '商场经理对HiTechVend的专业智能售货机的功能和售后服务给予高度评价，适合大型商场使用。', 'HiTechVend在专业功能和售后服务方面表现突出，适合大型商业场所。', NOW()),

-- 抖音分析（额外）
(31, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.9, "性价比": 0.8, "用户体验": 0.8, "售后服务": 0.85}', 0.85, '["GlobalVend"]', '["GlobalVend Global Smart Vending Machine"]', '连锁品牌对GlobalVend的全球布局能力和统一管理给予高度评价，适合跨国连锁企业。', 'GlobalVend在全球布局和统一管理方面表现突出，适合跨国连锁企业。', NOW()),
(32, '{"稳定性": 0.7, "外观": 0.95, "维护便利性": 0.7, "性价比": 0.7, "用户体验": 0.95, "售后服务": 0.7}', 0.81, '["NextVend"]', '["NextVend Metaverse Retail Solution"]', '科技博主对NextVend的元宇宙零售解决方案的创新性和未来感给予高度评价，技术前瞻性强。', 'NextVend在元宇宙零售技术方面处于前沿，技术前瞻性强。', NOW()),
(33, '{"稳定性": 0.8, "外观": 0.9, "维护便利性": 0.7, "性价比": 0.8, "用户体验": 0.8, "售后服务": 0.7}', 0.8, '["KORetail"]', '["KORetail Smart Cabinet"]', '韩国留学生对KORetail智能柜的功能和外观给予正面评价，适合韩国高端场所使用。', 'KORetail在功能和外观设计方面表现良好，适合韩国市场的高端场所。', NOW()),
(34, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.8, "性价比": 0.9, "用户体验": 0.8, "售后服务": 0.7}', 0.8, '["SEAVend"]', '["SEAVend Southeast Asia Custom Vending Machine"]', '海外创业者对SEAVend的东南亚定制版智能售货机的多语言和多支付支持给予高度评价，适合当地市场。', 'SEAVend在本地化定制方面表现突出，适合东南亚多元市场。', NOW()),

-- 知乎分析（额外）
(35, '{"稳定性": 0.9, "外观": 0.7, "维护便利性": 0.8, "性价比": 0.8, "用户体验": 0.95, "售后服务": 0.7}', 0.85, '["FutureVend"]', '["FutureVend AI Prediction System"]', 'AI专家对FutureVend的AI预测系统的算法和准确率给予高度评价，技术水平处于行业领先。', 'FutureVend在AI预测技术方面技术实力雄厚，算法先进。', NOW()),
(36, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.95, "性价比": 0.9, "用户体验": 0.8, "售后服务": 0.8}', 0.84, '["RapidVend"]', '["RapidVend Quick Deployment Solution"]', '技术总监对RapidVend的快速部署方案的成本效益和适合扩张需求给予高度评价。', 'RapidVend的快速部署方案在成本效益方面表现突出，适合企业扩张需求。', NOW()),
(37, '{"稳定性": 0.9, "外观": 0.8, "维护便利性": 0.8, "性价比": 0.9, "用户体验": 0.8, "售后服务": 0.7}', 0.83, '["EcoVend"]', '["EcoVend Sustainable Smart Retail Solution"]', '可持续发展专家对EcoVend的环保智能零售解决方案的理念和长期成本效益给予高度评价。', 'EcoVend在可持续发展方面表现突出，长期运营成本优势明显。', NOW()),
(38, '{"稳定性": 0.7, "外观": 0.9, "维护便利性": 0.7, "性价比": 0.6, "用户体验": 0.9, "售后服务": 0.7}', 0.76, '["NextVend"]', '["NextVend Metaverse Retail Technology"]', '投资分析师对NextVend的元宇宙零售技术的前瞻性和投资价值给予正面评价，认为代表行业未来方向。', 'NextVend的元宇宙零售技术具有前瞻性，代表行业未来发展方向。', NOW()),

-- Google News 分析（额外）
(39, '{"稳定性": 0.7, "外观": 0.8, "维护便利性": 0.7, "性价比": 0.7, "用户体验": 0.9, "售后服务": 0.7}', 0.77, '["NextVend"]', '["NextVend Metaverse Retail Solution"]', '新闻报道对NextVend的元宇宙零售解决方案的创新性和未来趋势给予正面评价，认为融合了虚拟和实体购物体验。', 'NextVend的元宇宙零售解决方案代表了智能零售的未来发展方向。', NOW()),
(40, '{"稳定性": 0.8, "外观": 0.8, "维护便利性": 0.8, "性价比": 0.8, "用户体验": 0.8, "售后服务": 0.7}', 0.8, '["EcoVend"]', '["EcoVend Energy-efficient Solutions"]', '新闻报道对EcoVend的节能解决方案减少碳足迹的效果给予正面评价，引领可持续智能零售运动。', 'EcoVend在可持续智能零售方面处于领先地位，节能效果显著。', NOW()),
(41, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.95, "性价比": 0.8, "用户体验": 0.8, "售后服务": 0.7}', 0.82, '["RapidVend"]', '["RapidVend Quick Deployment Technology"]', '新闻报道对RapidVend的快速部署技术革新快闪零售的效果给予正面评价，部署时间短。', 'RapidVend的快速部署技术正在革新快闪零售领域，部署效率高。', NOW()),
(42, '{"稳定性": 0.8, "外观": 0.7, "维护便利性": 0.7, "性价比": 0.8, "用户体验": 0.8, "售后服务": 0.7}', 0.77, '["AsiaVend", "SEAVend"]', '["Smart Retail Solutions"]', '新闻报道对东南亚智能零售市场的增长和本地企业的表现给予正面评价，增长率达到28%。', 'AsiaVend和SEAVend等本地企业在东南亚智能零售市场表现突出，市场增长率高。', NOW());

-- 验证插入结果
SELECT COUNT(*) AS sentiment_data_count FROM sentiment_data;
SELECT COUNT(*) AS sentiment_analysis_count FROM sentiment_analyses;
