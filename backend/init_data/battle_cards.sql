-- 销售对垒卡片和产品对比初始化数据

-- 清空现有销售对垒卡片相关数据
DELETE FROM product_comparisons;
DELETE FROM battle_cards;

-- 插入销售对垒卡片数据
INSERT INTO battle_cards (title, target_competitor, target_region, haha_product, comparison_dimensions, haha_advantages, haha_disadvantages, competitor_advantages, competitor_disadvantages, advantage_scripts, weakness_responses, product_optimization, next_gen_definition, swot_data, radar_data, created_by, created_at, updated_at) VALUES
-- 1. HAHA vs Micromart（北美市场）
('HAHA vs Micromart 北美市场对垒卡片', 'Micromart', '北美', 'HAHA Pro', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "市场份额"]', 
 '["价格优势", "AI技术领先", "用户体验优秀", "售后服务响应快"]', 
 '["北美市场品牌知名度较低", "本地服务网络有待加强"]', 
 '["北美市场品牌知名度高", "本地服务网络完善", "渠道资源丰富"]', 
 '["价格较高", "AI功能更新慢", "售后服务响应慢"]', 
 '["HAHA Pro价格比Micromart Pro低300美元，性价比更高", "HAHA的AI视觉识别准确率达到99.9%，领先行业", "HAHA的用户界面更加直观友好，操作简单", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '["关于品牌知名度：HAHA是全球智能零售领域的技术领导者，正在快速扩大北美市场份额", "关于本地服务：HAHA正在北美建立完善的服务网络，计划年内覆盖主要城市"]', 
 '1. 加强北美市场品牌推广
2. 扩大本地服务网络覆盖
3. 针对北美消费者习惯优化产品功能', 
 '1. 基于北美市场需求的下一代智能零售解决方案
2. 整合北美支付生态和会员系统
3. 开发适合北美消费者的AI个性化推荐功能', 
 '{"strengths": ["技术领先", "价格优势", "用户体验"], "weaknesses": ["品牌知名度", "本地服务"], "opportunities": ["市场增长", "技术合作"], "threats": ["竞争加剧", "政策变化"]}', 
 '{"haha": [9, 9.5, 10, 9, 9, 7], "competitor": [7, 8.5, 8, 8, 7, 9], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "市场份额"]}', 
 1, NOW(), NOW()),

-- 2. HAHA vs 365（欧洲市场）
('HAHA vs 365 欧洲市场对垒卡片', '365', '欧洲', 'HAHA Pro', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "可持续发展"]', 
 '["AI技术领先", "价格优势", "用户体验优秀", "技术创新能力强"]', 
 '["欧洲市场品牌知名度较低", "可持续发展认证有待加强"]', 
 '["欧洲市场品牌知名度高", "本地服务网络完善", "可持续发展认证齐全"]', 
 '["AI功能相对落后", "价格较高", "技术创新速度慢"]', 
 '["HAHA Pro的AI视觉识别技术领先365至少12个月", "HAHA Pro价格比365 Smart Cabinet低20%", "HAHA的用户界面更加现代化和直观", "HAHA的技术创新速度是行业平均水平的2倍"]', 
 '["关于品牌知名度：HAHA是全球智能零售领域的技术领导者，正在快速扩大欧洲市场份额", "关于可持续发展：HAHA正在申请欧洲各项可持续发展认证，预计6个月内完成"]', 
 '1. 加强欧洲市场品牌推广
2. 加快可持续发展认证进程
3. 针对欧洲消费者习惯优化产品功能', 
 '1. 符合欧洲可持续发展标准的下一代智能零售解决方案
2. 整合欧洲支付生态和数据保护要求
3. 开发适合欧洲消费者的AI功能', 
 '{"strengths": ["技术领先", "价格优势", "创新能力"], "weaknesses": ["品牌知名度", "可持续认证"], "opportunities": ["市场增长", "可持续趋势"], "threats": ["监管严格", "竞争加剧"]}', 
 '{"haha": [9, 9.5, 10, 9, 8.5, 7], "competitor": [7, 8, 7, 8, 9, 9], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "可持续发展"]}', 
 1, NOW(), NOW()),

-- 3. HAHA vs sandstar（日韩市场）
('HAHA vs sandstar 日韩市场对垒卡片', 'sandstar', '日韩', 'HAHA Pro', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "设计美观度"]', 
 '["价格优势", "AI技术领先", "用户体验优秀", "售后服务响应快"]', 
 '["日韩市场品牌知名度较低", "设计美观度有待提升"]', 
 '["日韩市场品牌知名度高", "设计美观度高", "本地服务网络完善"]', 
 '["价格较高", "售后服务响应慢", "全球扩张能力弱"]', 
 '["HAHA Pro价格比sandstar Vision低15%", "HAHA的AI技术与sandstar相当，部分功能更优", "HAHA的用户界面更加直观友好", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '["关于品牌知名度：HAHA是全球智能零售领域的技术领导者，正在快速扩大日韩市场份额", "关于设计美观度：HAHA正在与国际设计团队合作，提升产品外观设计"]', 
 '1. 加强日韩市场品牌推广
2. 提升产品设计美观度
3. 针对日韩消费者习惯优化产品功能', 
 '1. 符合日韩市场审美偏好的下一代智能零售解决方案
2. 整合日韩支付生态和社交媒体
3. 开发适合日韩消费者的AI功能', 
 '{"strengths": ["技术领先", "价格优势", "用户体验"], "weaknesses": ["品牌知名度", "设计美观度"], "opportunities": ["市场增长", "技术合作"], "threats": ["竞争激烈", "本地化挑战"]}', 
 '{"haha": [9, 9.5, 9.5, 9, 9, 7.5], "competitor": [7, 9, 9.5, 8.5, 7, 9.5], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "设计美观度"]}', 
 1, NOW(), NOW()),

-- 4. HAHA vs Qingo（东南亚市场）
('HAHA vs Qingo 东南亚市场对垒卡片', 'Qingo', '东南亚', 'HAHA Lite', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "本地化支持"]', 
 '["技术领先", "AI功能强大", "用户体验优秀", "售后服务响应快"]', 
 '["价格相对较高", "本地化支持有待加强"]', 
 '["价格较低", "本地化支持好", "移动支付集成完善"]', 
 '["技术相对落后", "AI功能简单", "售后服务响应慢"]', 
 '["HAHA Lite的技术领先Qingo至少18个月", "HAHA的AI功能更加全面和强大", "HAHA的用户界面更加直观友好", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '["关于价格：HAHA Lite虽然价格略高，但技术优势明显，长期使用成本更低", "关于本地化：HAHA正在加强东南亚本地团队建设，提升本地化支持"]', 
 '1. 针对东南亚市场优化产品定价
2. 加强本地化支持和服务
3. 针对东南亚消费者习惯优化产品功能', 
 '1. 适合东南亚市场的下一代智能零售解决方案
2. 整合东南亚本地支付生态和社交媒体
3. 开发适合东南亚消费者的AI功能', 
 '{"strengths": ["技术领先", "AI功能", "用户体验"], "weaknesses": ["价格", "本地化"], "opportunities": ["市场增长", "移动支付"], "threats": ["价格竞争", "本地化挑战"]}', 
 '{"haha": [7, 9, 9.5, 9, 9, 7], "competitor": [9, 7, 6, 7.5, 7, 9], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "本地化支持"]}', 
 1, NOW(), NOW()),

-- 5. HAHA vs SmartVend（北美市场）
('HAHA vs SmartVend 北美市场对垒卡片', 'SmartVend', '北美', 'HAHA Pro', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "市场份额"]', 
 '["价格优势", "AI技术领先", "用户体验优秀", "售后服务响应快"]', 
 '["北美市场品牌知名度较低", "本地服务网络有待加强"]', 
 '["北美市场品牌新兴", "技术创新能力强", "市场增长迅速"]', 
 '["价格较高", "AI功能相对落后", "售后服务响应慢"]', 
 '["HAHA Pro价格比SmartVend X1低200美元，性价比更高", "HAHA的AI视觉识别准确率达到99.9%，领先行业", "HAHA的用户界面更加直观友好，操作简单", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '["关于品牌知名度：HAHA是全球智能零售领域的技术领导者，正在快速扩大北美市场份额", "关于本地服务：HAHA正在北美建立完善的服务网络，计划年内覆盖主要城市"]', 
 '1. 加强北美市场品牌推广
2. 扩大本地服务网络覆盖
3. 针对北美消费者习惯优化产品功能', 
 '1. 基于北美市场需求的下一代智能零售解决方案
2. 整合北美支付生态和会员系统
3. 开发适合北美消费者的AI个性化推荐功能', 
 '{"strengths": ["技术领先", "价格优势", "用户体验"], "weaknesses": ["品牌知名度", "本地服务"], "opportunities": ["市场增长", "技术合作"], "threats": ["竞争加剧", "政策变化"]}', 
 '{"haha": [9, 9.5, 10, 9, 9, 7], "competitor": [7.5, 8, 8.5, 8.5, 7, 6], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "市场份额"]}', 
 1, NOW(), NOW()),

-- 6. HAHA vs EuroShop（欧洲市场）
('HAHA vs EuroShop 欧洲市场对垒卡片', 'EuroShop', '欧洲', 'HAHA Pro', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "可持续发展"]', 
 '["AI技术领先", "价格优势", "用户体验优秀", "技术创新能力强"]', 
 '["欧洲市场品牌知名度较低", "可持续发展认证有待加强"]', 
 '["欧洲市场品牌知名度高", "本地服务网络完善", "定制化能力强"]', 
 '["AI功能相对落后", "价格较高", "技术创新速度慢"]', 
 '["HAHA Pro的AI视觉识别技术领先EuroShop至少12个月", "HAHA Pro价格比EuroShop Pro低15%", "HAHA的用户界面更加现代化和直观", "HAHA的技术创新速度是行业平均水平的2倍"]', 
 '["关于品牌知名度：HAHA是全球智能零售领域的技术领导者，正在快速扩大欧洲市场份额", "关于可持续发展：HAHA正在申请欧洲各项可持续发展认证，预计6个月内完成"]', 
 '1. 加强欧洲市场品牌推广
2. 加快可持续发展认证进程
3. 针对欧洲消费者习惯优化产品功能', 
 '1. 符合欧洲可持续发展标准的下一代智能零售解决方案
2. 整合欧洲支付生态和数据保护要求
3. 开发适合欧洲消费者的AI功能', 
 '{"strengths": ["技术领先", "价格优势", "创新能力"], "weaknesses": ["品牌知名度", "可持续认证"], "opportunities": ["市场增长", "可持续趋势"], "threats": ["监管严格", "竞争加剧"]}', 
 '{"haha": [9, 9.5, 10, 9, 8.5, 7], "competitor": [7.5, 8, 7.5, 8, 9, 8.5], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "可持续发展"]}', 
 1, NOW(), NOW()),

-- 7. HAHA vs AusVend（澳新市场）
('HAHA vs AusVend 澳新市场对垒卡片', 'AusVend', '澳新', 'HAHA Lite', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "本地化支持"]', 
 '["技术领先", "AI功能强大", "用户体验优秀", "售后服务响应快"]', 
 '["澳新市场品牌知名度较低", "本地化支持有待加强"]', 
 '["澳新市场品牌知名度高", "本地服务网络完善", "本地化支持好"]', 
 '["技术相对落后", "AI功能简单", "价格较高"]', 
 '["HAHA Lite的技术领先AusVend至少18个月", "HAHA的AI功能更加全面和强大", "HAHA的用户界面更加直观友好", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '["关于品牌知名度：HAHA是全球智能零售领域的技术领导者，正在快速扩大澳新市场份额", "关于本地化：HAHA正在加强澳新本地团队建设，提升本地化支持"]', 
 '1. 针对澳新市场优化产品定价
2. 加强本地化支持和服务
3. 针对澳新消费者习惯优化产品功能', 
 '1. 适合澳新市场的下一代智能零售解决方案
2. 整合澳新本地支付生态和旅游服务
3. 开发适合澳新消费者的AI功能', 
 '{"strengths": ["技术领先", "AI功能", "用户体验"], "weaknesses": ["品牌知名度", "本地化"], "opportunities": ["旅游市场", "技术合作"], "threats": ["本地竞争", "成本压力"]}', 
 '{"haha": [8, 9, 9.5, 9, 9, 7], "competitor": [7.5, 7.5, 6.5, 8, 9, 9], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "本地化支持"]}', 
 1, NOW(), NOW()),

-- 8. HAHA vs TechVend（日韩市场）
('HAHA vs TechVend 日韩市场对垒卡片', 'TechVend', '日韩', 'HAHA Pro', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "设计美观度"]', 
 '["价格优势", "AI技术领先", "用户体验优秀", "售后服务响应快"]', 
 '["日韩市场品牌知名度较低", "设计美观度有待提升"]', 
 '["日韩市场品牌知名度高", "技术创新能力强", "设计美观度高"]', 
 '["价格较高", "售后服务响应慢", "全球扩张能力弱"]', 
 '["HAHA Pro价格比TechVend Vision低10%", "HAHA的AI技术与TechVend相当，部分功能更优", "HAHA的用户界面更加直观友好", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '["关于品牌知名度：HAHA是全球智能零售领域的技术领导者，正在快速扩大日韩市场份额", "关于设计美观度：HAHA正在与国际设计团队合作，提升产品外观设计"]', 
 '1. 加强日韩市场品牌推广
2. 提升产品设计美观度
3. 针对日韩消费者习惯优化产品功能', 
 '1. 符合日韩市场审美偏好的下一代智能零售解决方案
2. 整合日韩支付生态和社交媒体
3. 开发适合日韩消费者的AI功能', 
 '{"strengths": ["技术领先", "价格优势", "用户体验"], "weaknesses": ["品牌知名度", "设计美观度"], "opportunities": ["技术合作", "市场增长"], "threats": ["竞争激烈", "本地化挑战"]}', 
 '{"haha": [9, 9.5, 9.5, 9, 9, 7.5], "competitor": [7.5, 9, 9, 8.5, 7, 9], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "设计美观度"]}', 
 1, NOW(), NOW()),

-- 9. HAHA vs AsiaVend（东南亚市场）
('HAHA vs AsiaVend 东南亚市场对垒卡片', 'AsiaVend', '东南亚', 'HAHA Lite', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "本地化支持"]', 
 '["技术领先", "AI功能强大", "用户体验优秀", "售后服务响应快"]', 
 '["价格相对较高", "本地化支持有待加强"]', 
 '["价格较低", "本地化支持好", "移动支付集成完善"]', 
 '["技术相对落后", "AI功能简单", "售后服务响应慢"]', 
 '["HAHA Lite的技术领先AsiaVend至少18个月", "HAHA的AI功能更加全面和强大", "HAHA的用户界面更加直观友好", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '["关于价格：HAHA Lite虽然价格略高，但技术优势明显，长期使用成本更低", "关于本地化：HAHA正在加强东南亚本地团队建设，提升本地化支持"]', 
 '1. 针对东南亚市场优化产品定价
2. 加强本地化支持和服务
3. 针对东南亚消费者习惯优化产品功能', 
 '1. 适合东南亚市场的下一代智能零售解决方案
2. 整合东南亚本地支付生态和社交媒体
3. 开发适合东南亚消费者的AI功能', 
 '{"strengths": ["技术领先", "AI功能", "用户体验"], "weaknesses": ["价格", "本地化"], "opportunities": ["市场增长", "移动支付"], "threats": ["价格竞争", "本地化挑战"]}', 
 '{"haha": [7, 9, 9.5, 9, 9, 7], "competitor": [9, 7, 6.5, 7.5, 7, 9], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "本地化支持"]}', 
 1, NOW(), NOW()),

-- 10. HAHA vs MideastVend（中东市场）
('HAHA vs MideastVend 中东市场对垒卡片', 'MideastVend', '中东', 'HAHA Pro', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "高端定位"]', 
 '["技术领先", "AI功能强大", "用户体验优秀", "售后服务响应快"]', 
 '["中东市场品牌知名度较低", "高端市场渗透有待加强"]', 
 '["中东市场品牌知名度高", "政府关系良好", "高端市场定位明确"]', 
 '["技术相对落后", "AI功能简单", "价格过高"]', 
 '["HAHA Pro的技术领先MideastVend至少12个月", "HAHA的AI功能更加全面和强大", "HAHA的用户界面更加直观友好", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '["关于品牌知名度：HAHA是全球智能零售领域的技术领导者，正在快速扩大中东市场份额", "关于高端定位：HAHA正在推出针对中东高端市场的定制化解决方案"]', 
 '1. 加强中东市场品牌推广
2. 推出针对高端市场的定制化解决方案
3. 加强与当地合作伙伴的关系', 
 '1. 适合中东高端市场的下一代智能零售解决方案
2. 整合中东本地支付生态和文化需求
3. 开发适合中东消费者的AI功能', 
 '{"strengths": ["技术领先", "AI功能", "用户体验"], "weaknesses": ["品牌知名度", "高端定位"], "opportunities": ["高端市场", "政府项目"], "threats": ["文化差异", "地缘政治风险"]}', 
 '{"haha": [8, 9.5, 10, 9, 9, 7.5], "competitor": [6, 8, 7, 8, 8, 9.5], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "高端定位"]}', 
 1, NOW(), NOW()),

-- 11. HAHA vs GlobalVend（全球市场）
('HAHA vs GlobalVend 全球市场对垒卡片', 'GlobalVend', '全球', 'HAHA Pro', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "全球布局"]', 
 '["技术领先", "AI功能强大", "用户体验优秀", "售后服务响应快"]', 
 '["部分地区市场渗透率低", "本地化需加强"]', 
 '["全球布局广泛", "市场增长迅速", "本地化能力强"]', 
 '["技术相对落后", "AI功能简单", "售后服务响应慢"]', 
 '["HAHA Pro的技术领先GlobalVend至少18个月", "HAHA的AI功能更加全面和强大", "HAHA的用户界面更加直观友好", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '["关于全球布局：HAHA正在加速全球市场扩张，计划未来2年覆盖所有主要市场", "关于本地化：HAHA正在加强各地区本地团队建设，提升本地化支持"]', 
 '1. 加速全球市场扩张
2. 加强各地区本地化支持
3. 针对不同地区消费者习惯优化产品功能', 
 '1. 全球化与本地化相结合的下一代智能零售解决方案
2. 整合全球支付生态和数据保护要求
3. 开发适合不同地区消费者的AI功能', 
 '{"strengths": ["技术领先", "AI功能", "用户体验"], "weaknesses": ["全球布局", "本地化"], "opportunities": ["市场增长", "技术合作"], "threats": ["竞争加剧", "政策变化"]}', 
 '{"haha": [8.5, 9.5, 10, 9, 9, 7], "competitor": [8, 8, 7.5, 8.5, 7, 9], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "全球布局"]}', 
 1, NOW(), NOW()),

-- 12. HAHA vs FutureVend（全球市场）
('HAHA vs FutureVend 全球市场对垒卡片', 'FutureVend', '全球', 'HAHA Pro', 
 '["价格", "性能", "AI功能", "用户体验", "售后服务", "技术前瞻性"]', 
 '["技术领先", "AI功能强大", "用户体验优秀", "售后服务响应快"]', 
 '["技术前瞻性有待加强", "元宇宙整合能力弱"]', 
 '["技术前瞻性强", "元宇宙整合能力强", "创新速度快"]', 
 '["价格过高", "技术成熟度低", "售后服务响应慢"]', 
 '"HAHA Pro的技术成熟度领先FutureVend至少12个月", "HAHA的AI功能更加稳定和强大", "HAHA的用户界面更加直观友好", "HAHA的售后服务响应时间平均2小时，远快于行业平均水平"]', 
 '"关于技术前瞻性：HAHA正在加大对前沿技术的研发投入，包括元宇宙和区块链技术", "关于元宇宙整合：HAHA正在开发元宇宙零售解决方案，预计6个月内推出"]', 
 '1. 加大前沿技术研发投入
2. 开发元宇宙零售解决方案
3. 提升技术前瞻性', 
 '1. 融合元宇宙技术的下一代智能零售解决方案
2. 整合区块链和NFT技术
3. 开发具有未来感的AI功能', 
 '{"strengths": ["技术成熟", "AI功能", "用户体验"], "weaknesses": ["技术前瞻性", "元宇宙整合"], "opportunities": ["技术创新", "市场增长"], "threats": ["技术迭代", "竞争加剧"]}', 
 '{"haha": [8.5, 9.5, 9.5, 9, 9, 7.5], "competitor": [6, 8, 9, 8.5, 7, 9.5], "dimensions": ["价格", "性能", "AI功能", "用户体验", "售后服务", "技术前瞻性"]}', 
 1, NOW(), NOW());

-- 插入产品对比数据
-- 1. HAHA vs Micromart 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(1, '价格', '$2699', '$2999', 9, 7, 'HAHA', 'HAHA Pro价格比Micromart Pro低300美元，具有明显价格优势', NOW(), NOW()),
(1, '性能', '65W功耗，350件容量', '50W功耗，200件容量', 9.5, 8.5, 'HAHA', 'HAHA Pro容量更大，性能更强', NOW(), NOW()),
(1, 'AI功能', '视觉识别、行为分析、预测库存、智能推荐', '视觉识别、库存管理', 10, 8, 'HAHA', 'HAHA Pro AI功能更加全面和先进', NOW(), NOW()),
(1, '用户体验', '27寸触摸屏幕，直观界面', '21.5寸屏幕，传统界面', 9, 8, 'HAHA', 'HAHA Pro用户界面更加现代化和直观', NOW(), NOW()),
(1, '售后服务', '2小时响应，24/7支持', '24小时响应，工作时间支持', 9, 7, 'HAHA', 'HAHA售后服务响应更快，支持时间更长', NOW(), NOW()),
(1, '市场份额', '北美市场5%', '北美市场25%', 7, 9, 'Micromart', 'Micromart在北美市场份额更高，HAHA正在快速增长', NOW(), NOW());

-- 2. HAHA vs 365 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(2, '价格', '$2699', '€2799', 9, 7, 'HAHA', 'HAHA Pro价格比365 Smart Cabinet低约20%', NOW(), NOW()),
(2, '性能', '65W功耗，350件容量', '60W功耗，300件容量', 9.5, 8, 'HAHA', 'HAHA Pro容量更大，性能更强', NOW(), NOW()),
(2, 'AI功能', '视觉识别、行为分析、预测库存、智能推荐', '商品识别、用户分析', 10, 7, 'HAHA', 'HAHA Pro AI功能更加全面和先进', NOW(), NOW()),
(2, '用户体验', '27寸触摸屏幕，直观界面', '23.8寸屏幕，传统界面', 9, 8, 'HAHA', 'HAHA Pro用户界面更加现代化和直观', NOW(), NOW()),
(2, '售后服务', '2小时响应，24/7支持', '8小时响应，工作时间支持', 8.5, 9, '365', '365在欧洲本地服务网络更完善', NOW(), NOW()),
(2, '可持续发展', '正在申请认证', '欧盟环保认证齐全', 7, 9, '365', '365在可持续发展认证方面更有优势', NOW(), NOW());

-- 3. HAHA vs sandstar 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(3, '价格', '$2699', '¥19999', 9, 7, 'HAHA', 'HAHA Pro价格比sandstar Vision低约15%', NOW(), NOW()),
(3, '性能', '65W功耗，350件容量', '70W功耗，350件容量', 9.5, 9, 'HAHA', 'HAHA Pro功耗更低，性能相当', NOW(), NOW()),
(3, 'AI功能', '视觉识别、行为分析、预测库存、智能推荐', '视觉识别、行为分析、预测库存', 9.5, 9.5, 'Tie', '双方AI功能相当，各有优势', NOW(), NOW()),
(3, '用户体验', '27寸触摸屏幕，直观界面', '27寸屏幕，日式设计', 9, 8.5, 'HAHA', 'HAHA Pro用户界面更加直观', NOW(), NOW()),
(3, '售后服务', '2小时响应，24/7支持', '8小时响应，工作时间支持', 9, 7, 'HAHA', 'HAHA售后服务响应更快', NOW(), NOW()),
(3, '设计美观度', '现代简约设计', '日式美学设计', 7.5, 9.5, 'sandstar', 'sandstar在设计美观度方面更有优势', NOW(), NOW());

-- 4. HAHA vs Qingo 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(4, '价格', '$1399', 'SGD1499', 7, 9, 'Qingo', 'Qingo Go价格更低，适合价格敏感市场', NOW(), NOW()),
(4, '性能', '40W功耗，180件容量', '35W功耗，150件容量', 9, 7, 'HAHA', 'HAHA Lite容量更大，性能更强', NOW(), NOW()),
(4, 'AI功能', '基础识别、库存管理、销售分析', '基础库存管理', 9.5, 6, 'HAHA', 'HAHA Lite AI功能更加全面', NOW(), NOW()),
(4, '用户体验', '19寸触摸屏幕，直观界面', '15.6寸屏幕，简单界面', 9, 7.5, 'HAHA', 'HAHA Lite用户界面更加现代化', NOW(), NOW()),
(4, '售后服务', '2小时响应，24/7支持', '24小时响应，工作时间支持', 9, 7, 'HAHA', 'HAHA售后服务响应更快', NOW(), NOW()),
(4, '本地化支持', '正在加强', '本地语言和支付支持完善', 7, 9, 'Qingo', 'Qingo在本地化支持方面更有优势', NOW(), NOW());

-- 5. HAHA vs SmartVend 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(5, '价格', '$2699', '$2899', 9, 7.5, 'HAHA', 'HAHA Pro价格比SmartVend X1低200美元，具有价格优势', NOW(), NOW()),
(5, '性能', '65W功耗，350件容量', '55W功耗，220件容量', 9.5, 8, 'HAHA', 'HAHA Pro容量更大，性能更强', NOW(), NOW()),
(5, 'AI功能', '视觉识别、行为分析、预测库存、智能推荐', '视觉识别、库存管理', 10, 8.5, 'HAHA', 'HAHA Pro AI功能更加全面和先进', NOW(), NOW()),
(5, '用户体验', '27寸触摸屏幕，直观界面', '21.5寸屏幕，现代界面', 9, 8.5, 'HAHA', 'HAHA Pro用户界面更加现代化和直观', NOW(), NOW()),
(5, '售后服务', '2小时响应，24/7支持', '12小时响应，工作时间支持', 9, 7, 'HAHA', 'HAHA售后服务响应更快，支持时间更长', NOW(), NOW()),
(5, '市场份额', '北美市场5%', '北美市场6%', 7, 6, 'HAHA', 'HAHA在北美市场份额增长更快', NOW(), NOW());

-- 6. HAHA vs EuroShop 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(6, '价格', '$2699', '€2699', 9, 7.5, 'HAHA', 'HAHA Pro价格比EuroShop Pro低约15%', NOW(), NOW()),
(6, '性能', '65W功耗，350件容量', '65W功耗，300件容量', 9.5, 8, 'HAHA', 'HAHA Pro容量更大，性能更强', NOW(), NOW()),
(6, 'AI功能', '视觉识别、行为分析、预测库存、智能推荐', '商品识别、用户分析', 10, 7.5, 'HAHA', 'HAHA Pro AI功能更加全面和先进', NOW(), NOW()),
(6, '用户体验', '27寸触摸屏幕，直观界面', '23.8寸屏幕，现代界面', 9, 8, 'HAHA', 'HAHA Pro用户界面更加现代化和直观', NOW(), NOW()),
(6, '售后服务', '2小时响应，24/7支持', '8小时响应，工作时间支持', 8.5, 9, 'EuroShop', 'EuroShop在欧洲本地服务网络更完善', NOW(), NOW()),
(6, '可持续发展', '正在申请认证', '欧洲环保认证中', 7, 8.5, 'EuroShop', 'EuroShop在可持续发展认证方面更有优势', NOW(), NOW());

-- 7. HAHA vs AusVend 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(7, '价格', '$1399', 'A$2399', 8, 7.5, 'HAHA', 'HAHA Lite价格更具竞争力', NOW(), NOW()),
(7, '性能', '40W功耗，180件容量', '50W功耗，250件容量', 9, 7.5, 'HAHA', 'HAHA Lite功耗更低，性能相当', NOW(), NOW()),
(7, 'AI功能', '基础识别、库存管理、销售分析', '库存管理', 9.5, 6.5, 'HAHA', 'HAHA Lite AI功能更加全面', NOW(), NOW()),
(7, '用户体验', '19寸触摸屏幕，直观界面', '19寸屏幕，传统界面', 9, 8, 'HAHA', 'HAHA Lite用户界面更加现代化', NOW(), NOW()),
(7, '售后服务', '2小时响应，24/7支持', '4小时响应，24/7支持', 9, 9, 'Tie', '双方售后服务都很优秀', NOW(), NOW()),
(7, '本地化支持', '正在加强', '本地语言和支付支持完善', 7, 9, 'AusVend', 'AusVend在本地化支持方面更有优势', NOW(), NOW());

-- 8. HAHA vs TechVend 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(8, '价格', '$2699', '¥18999', 9, 7.5, 'HAHA', 'HAHA Pro价格比TechVend Vision低约10%', NOW(), NOW()),
(8, '性能', '65W功耗，350件容量', '75W功耗，350件容量', 9.5, 9, 'HAHA', 'HAHA Pro功耗更低，性能相当', NOW(), NOW()),
(8, 'AI功能', '视觉识别、行为分析、预测库存、智能推荐', '视觉识别、行为分析、预测库存', 9.5, 9, 'HAHA', 'HAHA Pro AI功能更加全面', NOW(), NOW()),
(8, '用户体验', '27寸触摸屏幕，直观界面', '27寸屏幕，韩式设计', 9, 8.5, 'HAHA', 'HAHA Pro用户界面更加直观', NOW(), NOW()),
(8, '售后服务', '2小时响应，24/7支持', '8小时响应，工作时间支持', 9, 7, 'HAHA', 'HAHA售后服务响应更快', NOW(), NOW()),
(8, '设计美观度', '现代简约设计', '韩式美学设计', 7.5, 9, 'TechVend', 'TechVend在设计美观度方面更有优势', NOW(), NOW());

-- 9. HAHA vs AsiaVend 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(9, '价格', '$1399', 'SGD1899', 7, 9, 'AsiaVend', 'AsiaVend Go价格更低，适合价格敏感市场', NOW(), NOW()),
(9, '性能', '40W功耗，180件容量', '50W功耗，200件容量', 9, 7, 'HAHA', 'HAHA Lite功耗更低，性能相当', NOW(), NOW()),
(9, 'AI功能', '基础识别、库存管理、销售分析', '基础库存管理', 9.5, 6.5, 'HAHA', 'HAHA Lite AI功能更加全面', NOW(), NOW()),
(9, '用户体验', '19寸触摸屏幕，直观界面', '19寸屏幕，本地界面', 9, 7.5, 'HAHA', 'HAHA Lite用户界面更加现代化', NOW(), NOW()),
(9, '售后服务', '2小时响应，24/7支持', '24小时响应，工作时间支持', 9, 7, 'HAHA', 'HAHA售后服务响应更快', NOW(), NOW()),
(9, '本地化支持', '正在加强', '本地语言和支付支持完善', 7, 9, 'AsiaVend', 'AsiaVend在本地化支持方面更有优势', NOW(), NOW());

-- 10. HAHA vs MideastVend 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(10, '价格', '$2699', 'AED13999', 8, 6, 'HAHA', 'HAHA Pro价格比MideastVend Elite更具竞争力', NOW(), NOW()),
(10, '性能', '65W功耗，350件容量', '95W功耗，400件容量', 9.5, 8, 'HAHA', 'HAHA Pro功耗更低，性能相当', NOW(), NOW()),
(10, 'AI功能', '视觉识别、行为分析、预测库存、智能推荐', '人脸识别、个性化推荐', 10, 7, 'HAHA', 'HAHA Pro AI功能更加全面和先进', NOW(), NOW()),
(10, '用户体验', '27寸触摸屏幕，直观界面', '32寸屏幕，豪华界面', 9, 8, 'HAHA', 'HAHA Pro用户界面更加直观', NOW(), NOW()),
(10, '售后服务', '2小时响应，24/7支持', '4小时响应，工作时间支持', 9, 8, 'HAHA', 'HAHA售后服务响应更快', NOW(), NOW()),
(10, '高端定位', '专业智能售货机', '高端智能柜', 7.5, 9.5, 'MideastVend', 'MideastVend在高端定位方面更有优势', NOW(), NOW());

-- 11. HAHA vs GlobalVend 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(11, '价格', '$2699', '$2699', 8.5, 8, 'HAHA', 'HAHA Pro价格与GlobalVend One相当', NOW(), NOW()),
(11, '性能', '65W功耗，350件容量', '75W功耗，350件容量', 9.5, 8, 'HAHA', 'HAHA Pro功耗更低，性能相当', NOW(), NOW()),
(11, 'AI功能', '视觉识别、行为分析、预测库存、智能推荐', '视觉识别、行为分析、智能推荐', 10, 7.5, 'HAHA', 'HAHA Pro AI功能更加全面和先进', NOW(), NOW()),
(11, '用户体验', '27寸触摸屏幕，直观界面', '27寸屏幕，现代界面', 9, 8.5, 'HAHA', 'HAHA Pro用户界面更加直观', NOW(), NOW()),
(11, '售后服务', '2小时响应，24/7支持', '12小时响应，工作时间支持', 9, 7, 'HAHA', 'HAHA售后服务响应更快', NOW(), NOW()),
(11, '全球布局', '正在扩张', '全球布局广泛', 7, 9, 'GlobalVend', 'GlobalVend在全球布局方面更有优势', NOW(), NOW());

-- 12. HAHA vs FutureVend 对比
INSERT INTO product_comparisons (battle_card_id, dimension, haha_value, competitor_value, haha_score, competitor_score, winner, notes, created_at, updated_at) VALUES
(12, '价格', '$2699', '$3299', 8.5, 6, 'HAHA', 'HAHA Pro价格比FutureVend AI低600美元，具有明显价格优势', NOW(), NOW()),
(12, '性能', '65W功耗，350件容量', '80W功耗，350件容量', 9.5, 8, 'HAHA', 'HAHA Pro功耗更低，性能相当', NOW(), NOW()),
(12, 'AI功能', '视觉识别、行为分析、预测库存、智能推荐', '视觉识别、行为分析、预测库存、智能推荐', 9.5, 9, 'HAHA', 'HAHA Pro AI功能更加稳定', NOW(), NOW()),
(12, '用户体验', '27寸触摸屏幕，直观界面', '27寸屏幕，未来感界面', 9, 8.5, 'HAHA', 'HAHA Pro用户界面更加直观实用', NOW(), NOW()),
(12, '售后服务', '2小时响应，24/7支持', '24小时响应，工作时间支持', 9, 7, 'HAHA', 'HAHA售后服务响应更快', NOW(), NOW()),
(12, '技术前瞻性', '正在研发元宇宙技术', '元宇宙零售解决方案', 7.5, 9.5, 'FutureVend', 'FutureVend在技术前瞻性方面更有优势', NOW(), NOW());

-- 验证插入结果
SELECT COUNT(*) AS battle_card_count FROM battle_cards;
SELECT COUNT(*) AS product_comparison_count FROM product_comparisons;
