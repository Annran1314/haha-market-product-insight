-- 竞品和产品初始化数据

-- 清空现有竞品相关数据
DELETE FROM competitor_changes;
DELETE FROM competitor_products;
DELETE FROM competitors;

-- 插入竞品数据
INSERT INTO competitors (name, region, website, description, logo_url, is_active, strengths, weaknesses, opportunities, threats, created_at, updated_at) VALUES
-- 1. Micromart (北美)
('Micromart', '北美', 'https://micromart.com', '北美市场智能售货机领导者，专注于AI驱动的零售解决方案', 'https://example.com/micromart-logo.png', true, 
 ' ["技术领先", "市场份额高", "产品创新能力强"]', 
 ' ["价格较高", "客户支持响应慢", "全球扩张速度慢"]', 
 ' ["AI集成", "市场扩张", "与大型零售商合作"]', 
 ' ["新竞争者进入", "价格战", "供应链挑战"]', 
 NOW(), NOW()),

-- 2. 365 (欧洲)
('365', '欧洲', 'https://365retail.com', '欧洲无人零售解决方案提供商，拥有丰富的行业经验', 'https://example.com/365-logo.png', true, 
 ' ["产品丰富", "欧洲市场领先", "客户服务优质"]', 
 ' ["创新能力不足", "传统渠道依赖", "数字化转型慢"]', 
 ' ["可持续发展趋势", "数字化转型", "东欧市场扩张"]', 
 ' ["监管变化", "经济不确定性", "新兴技术挑战"]', 
 NOW(), NOW()),

-- 3. vendera (澳新)
('vendera', '澳新', 'https://vendera.com.au', '澳大利亚售货机公司，专注于本地市场服务', 'https://example.com/vendera-logo.png', true, 
 ' ["本地服务优质", "性价比高", "客户关系良好"]', 
 ' ["规模较小", "技术水平一般", "全球影响力有限"]', 
 ' ["区域增长", "旅游业恢复", "本地合作伙伴"]', 
 ' ["供应链问题", "竞争加剧", "成本上升"]', 
 NOW(), NOW()),

-- 4. sandstar (日韩)
('sandstar', '日韩', 'https://sandstar.jp', 'AI驱动的零售技术公司，专注于计算机视觉和机器学习', 'https://example.com/sandstar-logo.png', true, 
 ' ["AI技术强大", "用户体验优秀", "产品设计精美"]', 
 ' ["市场有限", "扩张速度慢", "价格较高"]', 
 ' ["全球AI趋势", "智慧城市项目", "与科技巨头合作"]', 
 ' ["人才短缺", "知识产权风险", "市场竞争激烈"]', 
 NOW(), NOW()),

-- 5. Qingo (东南亚)
('Qingo', '东南亚', 'https://qingo.sg', '新加坡智能零售初创公司，专注于移动支付和本地化解决方案', 'https://example.com/qingo-logo.png', true, 
 ' ["本地化程度高", "价格实惠", "移动支付集成"]', 
 ' ["品牌知名度低", "功能简单", "技术积累不足"]', 
 ' ["东南亚增长", "移动支付普及", "本地投资者支持"]', 
 ' ["监管障碍", "资金挑战", "区域竞争"]', 
 NOW(), NOW()),

-- 6. TCN (日韩)
('TCN', '日韩', 'https://tcn.co.kr', '传统零售技术提供商，在日韩市场拥有稳固地位', 'https://example.com/tcn-logo.png', true, 
 ' ["市场经验丰富", "客户基础稳固", "售后服务完善"]', 
 ' ["创新能力不足", "数字化转型慢", "产品迭代周期长"]', 
 ' ["与电商平台合作", "数字化转型", "智能技术集成"]', 
 ' ["新兴竞争者", "技术迭代压力", "市场饱和"]', 
 NOW(), NOW()),

-- 7. Grabotech (中东)
('Grabotech', '中东', 'https://grabotech.ae', '中东地区智能零售提供商，专注于高端市场', 'https://example.com/grabotech-logo.png', true, 
 ' ["高端定位", "本地化服务", "政府关系良好"]', 
 ' ["价格昂贵", "技术依赖进口", "区域扩张有限"]', 
 ' ["中东经济多元化", "智能城市项目", "高端消费需求"]', 
 ' ["地缘政治风险", "油价波动", "区域竞争"]', 
 NOW(), NOW()),

-- 8. Hiron (全球)
('Hiron', '全球', 'https://hiron.global', '新兴智能零售技术公司，快速扩张的全球玩家', 'https://example.com/hiron-logo.png', true, 
 ' ["增长迅速", "技术创新", "全球布局"]', 
 ' ["经验不足", "服务网络不完善", "品牌知名度低"]', 
 ' ["新兴市场机会", "技术整合", "战略投资"]', 
 ' ["资金压力", "市场竞争", "运营挑战"]', 
 NOW(), NOW()),

-- 9. HAHA (全球)
('HAHA', '全球', 'https://haha.com', '全球领先的智能零售解决方案提供商', 'https://example.com/haha-logo.png', true, 
 ' ["技术创新", "全球布局", "产品多样性"]', 
 ' ["部分市场渗透率低", "本地化需加强", "成本控制"]', 
 ' ["新兴市场增长", "AI技术应用", "生态系统构建"]', 
 ' ["全球竞争", "监管变化", "技术迭代"]', 
 NOW(), NOW()),

-- 10. SmartVend (北美)
('SmartVend', '北美', 'https://smartvend.com', '北美智能零售技术创新者，专注于无人零售解决方案', 'https://example.com/smartvend-logo.png', true, 
 ' ["技术创新", "用户体验优秀", "市场反应迅速"]', 
 ' ["价格较高", "服务网络有限", "品牌知名度待提升"]', 
 ' ["AI技术应用", "无人零售趋势", "与电商平台合作"]', 
 ' ["竞争加剧", "监管严格", "技术更新快"]', 
 NOW(), NOW()),

-- 11. EuroShop (欧洲)
('EuroShop', '欧洲', 'https://euroshop.eu', '欧洲传统零售转型专家，提供全方位零售技术解决方案', 'https://example.com/euroshop-logo.png', true, 
 ' ["行业经验丰富", "本地化服务", "客户基础稳固"]', 
 ' ["创新能力不足", "数字化转型慢", "产品迭代周期长"]', 
 ' ["数字化转型需求", "可持续发展", "全渠道融合"]', 
 ' ["新兴技术挑战", "经济不确定性", "市场饱和"]', 
 NOW(), NOW()),

-- 12. AusVend (澳新)
('AusVend', '澳新', 'https://ausvend.com.au', '澳大利亚智能售货机市场领导者，专注于本地服务', 'https://example.com/ausvend-logo.png', true, 
 ' ["本地市场领先", "服务质量高", "性价比优"]', 
 ' ["规模有限", "技术依赖进口", "全球扩张慢"]', 
 ' ["区域经济增长", "旅游业恢复", "技术升级需求"]', 
 ' ["成本上升", "竞争加剧", "供应链挑战"]', 
 NOW(), NOW()),

-- 13. TechVend (日韩)
('TechVend', '日韩', 'https://techvend.jp', '日韩高科技零售解决方案提供商，专注于AI和物联网技术', 'https://example.com/techvend-logo.png', true, 
 ' ["技术实力强", "产品设计精美", "用户体验优秀"]', 
 ' ["价格昂贵", "市场范围小", "服务响应慢"]', 
 ' ["AI技术发展", "物联网应用", "智慧城市项目"]', 
 ' ["人才竞争", "技术更新快", "市场饱和"]', 
 NOW(), NOW()),

-- 14. AsiaVend (东南亚)
('AsiaVend', '东南亚', 'https://asiavend.sg', '东南亚智能零售新锐，专注于移动支付和本地化服务', 'https://example.com/asiavend-logo.png', true, 
 ' ["本地化程度高", "价格实惠", "移动支付集成"]', 
 ' ["技术积累不足", "品牌知名度低", "服务网络有限"]', 
 ' ["东南亚经济增长", "移动支付普及", "数字化转型"]', 
 ' ["监管复杂", "区域竞争", "基础设施挑战"]', 
 NOW(), NOW()),

-- 15. KORetail (日韩)
('KORetail', '日韩', 'https://koretail.kr', '韩国零售技术创新公司，专注于智能柜和自助服务解决方案', 'https://example.com/koretail-logo.png', true, 
 ' ["技术创新", "产品质量高", "市场反应迅速"]', 
 ' ["价格较高", "全球扩张慢", "服务支持不足"]', 
 ' ["智能零售趋势", "全渠道融合", "技术出口"]', 
 ' ["竞争激烈", "技术更新快", "市场饱和"]', 
 NOW(), NOW()),

-- 16. MideastVend (中东)
('MideastVend', '中东', 'https://mideastvend.ae', '中东智能零售解决方案提供商，专注于高端市场和政府项目', 'https://example.com/mideastvend-logo.png', true, 
 ' ["高端定位", "政府关系良好", "本地化服务"]', 
 ' ["价格昂贵", "技术依赖进口", "区域限制"]', 
 ' ["智能城市项目", "高端消费需求", "经济多元化"]', 
 ' ["地缘政治风险", "油价波动", "区域竞争"]', 
 NOW(), NOW()),

-- 17. GlobalVend (全球)
('GlobalVend', '全球', 'https://globalvend.com', '快速增长的全球智能零售技术公司，业务遍布五大洲', 'https://example.com/globalvend-logo.png', true, 
 ' ["全球布局", "增长迅速", "技术整合能力强"]', 
 ' ["经验不足", "服务网络不完善", "品牌知名度待提升"]', 
 ' ["新兴市场机会", "技术合作", "战略投资"]', 
 ' ["资金压力", "全球竞争", "运营挑战"]', 
 NOW(), NOW()),

-- 18. FutureVend (全球)
('FutureVend', '全球', 'https://futurevend.com', '专注于未来零售技术的创新公司，引领AI和自动化趋势', 'https://example.com/futurevend-logo.png', true, 
 ' ["技术领先", "创新能力强", "前瞻性战略"]', 
 ' ["价格高", "市场接受度待验证", "服务支持有限"]', 
 ' ["AI技术应用", "自动化趋势", "可持续发展"]', 
 ' ["技术风险", "市场竞争", "监管挑战"]', 
 NOW(), NOW()),

-- 19. QuickVend (北美)
('QuickVend', '北美', 'https://quickvend.com', '北美快速售货机服务提供商，专注于便捷和高效', 'https://example.com/quickvend-logo.png', true, 
 ' ["响应速度快", "服务网络完善", "价格实惠"]', 
 ' ["技术创新不足", "产品种类有限", "品牌影响力小"]', 
 ' ["便捷零售需求", "移动支付普及", "市场下沉"]', 
 ' ["竞争加剧", "成本上升", "技术迭代压力"]', 
 NOW(), NOW()),

-- 20. NordicRetail (欧洲)
('NordicRetail', '欧洲', 'https://nordicretail.no', '北欧可持续零售技术提供商，专注于环保和智能解决方案', 'https://example.com/nordicretail-logo.png', true, 
 ' ["可持续发展", "技术先进", "用户体验优秀"]', 
 ' ["价格较高", "市场范围小", "服务响应慢"]', 
 ' ["环保趋势", "智能城市项目", "区域合作"]', 
 ' ["气候挑战", "市场饱和", "成本上升"]', 
 NOW(), NOW()),

-- 21. PacificVend (澳新)
('PacificVend', '澳新', 'https://pacificvend.nz', '新西兰智能零售技术公司，专注于区域市场服务', 'https://example.com/pacificvend-logo.png', true, 
 ' ["本地服务优质", "产品适应本地需求", "客户关系良好"]', 
 ' ["规模较小", "技术水平一般", "全球影响力有限"]', 
 ' ["区域经济增长", "旅游业恢复", "技术升级"]', 
 ' ["供应链挑战", "成本上升", "竞争加剧"]', 
 NOW(), NOW()),

-- 22. NipponTech (日韩)
('NipponTech', '日韩', 'https://nippontech.jp', '日本传统零售技术公司，正在数字化转型', 'https://example.com/nippontech-logo.png', true, 
 ' ["技术积累深厚", "产品质量高", "客户基础稳固"]', 
 ' ["创新能力不足", "数字化转型慢", "价格较高"]', 
 ' ["数字化转型需求", "AI技术应用", "智能城市项目"]', 
 ' ["新兴竞争者", "技术迭代压力", "市场饱和"]', 
 NOW(), NOW()),

-- 23. SEAVend (东南亚)
('SEAVend', '东南亚', 'https://seavend.my', '马来西亚智能零售解决方案提供商，专注于区域市场', 'https://example.com/seavend-logo.png', true, 
 ' ["本地化服务", "价格实惠", "适应本地需求"]', 
 ' ["技术水平一般", "品牌知名度低", "服务网络有限"]', 
 ' ["东南亚经济增长", "移动支付普及", "基础设施改善"]', 
 ' ["监管复杂", "区域竞争", "经济不确定性"]', 
 NOW(), NOW()),

-- 24. HiTechVend (全球)
('HiTechVend', '全球', 'https://hitechvend.com', '高科技智能零售技术公司，专注于前沿技术应用', 'https://example.com/hitechvend-logo.png', true, 
 ' ["技术领先", "创新能力强", "产品性能优异"]', 
 ' ["价格昂贵", "市场接受度待验证", "服务支持不足"]', 
 ' ["AI技术发展", "自动化趋势", "技术合作"]', 
 ' ["技术风险", "市场竞争", "监管挑战"]', 
 NOW(), NOW()),

-- 25. EcoVend (全球)
('EcoVend', '全球', 'https://ecovend.com', '专注于环保智能零售解决方案的公司，引领可持续发展', 'https://example.com/ecovend-logo.png', true, 
 ' ["环保理念", "技术创新", "社会责任"]', 
 ' ["价格较高", "市场接受度待提升", "服务网络有限"]', 
 ' ["可持续发展趋势", "绿色消费需求", "政策支持"]', 
 ' ["成本压力", "技术挑战", "市场竞争"]', 
 NOW(), NOW()),

-- 26. RapidVend (全球)
('RapidVend', '全球', 'https://rapidvend.com', '快速部署智能零售解决方案的公司，专注于效率和便捷', 'https://example.com/rapidvend-logo.png', true, 
 ' ["部署速度快", "价格实惠", "服务响应迅速"]', 
 ' ["技术深度不足", "产品种类有限", "品牌影响力小"]', 
 ' ["快速零售需求", "市场下沉", "技术普及"]', 
 ' ["竞争加剧", "成本上升", "技术迭代压力"]', 
 NOW(), NOW()),

-- 27. NextVend (全球)
('NextVend', '全球', 'https://nextvend.com', '专注于下一代智能零售技术的创新公司，引领行业趋势', 'https://example.com/nextvend-logo.png', true, 
 ' ["技术前瞻", "创新能力强", "产品设计优秀"]', 
 ' ["价格高", "市场验证不足", "服务支持有限"]', 
 ' ["AI技术应用", "元宇宙整合", "未来零售趋势"]', 
 ' ["技术风险", "市场竞争", "监管挑战"]', 
 NOW(), NOW());

-- 插入竞品产品数据
INSERT INTO competitor_products (competitor_id, name, model_number, category, specifications, pricing, product_url, image_urls, created_at, updated_at) VALUES
-- Micromart 产品
(1, 'Micromart Pro', 'MM-PRO-2026', '智能售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "50W", "容量": "200件", "支付系统": "信用卡、移动支付", "AI功能": "视觉识别、库存管理"}', 
 '{"零售价": "$2999", "批发价": "$2499", "租赁价": "$199/月"}', 
 'https://micromart.com/products/pro', 
 '["https://example.com/mm-pro1.jpg", "https://example.com/mm-pro2.jpg"]', 
 NOW(), NOW()),
(1, 'Micromart Lite', 'MM-LITE-2026', '小型售货机', 
 '{"屏幕尺寸": "15.6寸", "功耗": "30W", "容量": "100件", "支付系统": "移动支付", "AI功能": "基础库存管理"}', 
 '{"零售价": "$1499", "批发价": "$1199", "租赁价": "$99/月"}', 
 'https://micromart.com/products/lite', 
 '["https://example.com/mm-lite1.jpg", "https://example.com/mm-lite2.jpg"]', 
 NOW(), NOW()),

-- 365 产品
(2, '365 Smart Cabinet', '365-SC-01', '智能柜', 
 '{"屏幕尺寸": "23.8寸", "功耗": "60W", "容量": "300件", "支付系统": "信用卡、NFC、移动支付", "AI功能": "商品识别、用户分析"}', 
 '{"零售价": "€2799", "批发价": "€2299", "租赁价": "€189/月"}', 
 'https://365retail.com/products/smart-cabinet', 
 '["https://example.com/365-sc1.jpg", "https://example.com/365-sc2.jpg"]', 
 NOW(), NOW()),
(2, '365 Kiosk', '365-K-01', '自助服务亭', 
 '{"屏幕尺寸": "32寸", "功耗": "80W", "容量": "400件", "支付系统": "全渠道支付", "AI功能": "人脸识别、个性化推荐"}', 
 '{"零售价": "€3999", "批发价": "€3299", "租赁价": "€249/月"}', 
 'https://365retail.com/products/kiosk', 
 '["https://example.com/365-k1.jpg", "https://example.com/365-k2.jpg"]', 
 NOW(), NOW()),

-- vendera 产品
(3, 'Vendera Max', 'VD-MAX-2026', '标准售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "45W", "容量": "250件", "支付系统": "信用卡、移动支付", "AI功能": "库存管理"}', 
 '{"零售价": "A$2499", "批发价": "A$1999", "租赁价": "A$149/月"}', 
 'https://vendera.com.au/products/max', 
 '["https://example.com/vd-max1.jpg", "https://example.com/vd-max2.jpg"]', 
 NOW(), NOW()),
(3, 'Vendera Mini', 'VD-MINI-2026', '小型售货机', 
 '{"屏幕尺寸": "12寸", "功耗": "25W", "容量": "80件", "支付系统": "移动支付", "AI功能": "基础功能"}', 
 '{"零售价": "A$1299", "批发价": "A$999", "租赁价": "A$79/月"}', 
 'https://vendera.com.au/products/mini', 
 '["https://example.com/vd-mini1.jpg", "https://example.com/vd-mini2.jpg"]', 
 NOW(), NOW()),

-- sandstar 产品
(4, 'Sandstar Vision', 'SS-V-2026', '视觉识别售货机', 
 '{"屏幕尺寸": "27寸", "功耗": "70W", "容量": "350件", "支付系统": "全渠道支付", "AI功能": "视觉识别、行为分析、预测库存"}', 
 '{"零售价": "¥19999", "批发价": "¥15999", "租赁价": "¥999/月"}', 
 'https://sandstar.jp/products/vision', 
 '["https://example.com/ss-vision1.jpg", "https://example.com/ss-vision2.jpg"]', 
 NOW(), NOW()),
(4, 'Sandstar Express', 'SS-E-2026', '快速售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "50W", "容量": "200件", "支付系统": "移动支付", "AI功能": "快速识别、用户分析"}', 
 '{"零售价": "¥14999", "批发价": "¥11999", "租赁价": "¥799/月"}', 
 'https://sandstar.jp/products/express', 
 '["https://example.com/ss-express1.jpg", "https://example.com/ss-express2.jpg"]', 
 NOW(), NOW()),

-- Qingo 产品
(5, 'Qingo Go', 'QG-GO-2026', '移动支付售货机', 
 '{"屏幕尺寸": "15.6寸", "功耗": "35W", "容量": "150件", "支付系统": "移动支付、二维码", "AI功能": "基础库存管理"}', 
 '{"零售价": "SGD1499", "批发价": "SGD1199", "租赁价": "SGD89/月"}', 
 'https://qingo.sg/products/go', 
 '["https://example.com/qg-go1.jpg", "https://example.com/qg-go2.jpg"]', 
 NOW(), NOW()),
(5, 'Qingo Plus', 'QG-PLUS-2026', '智能售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "45W", "容量": "200件", "支付系统": "移动支付、信用卡", "AI功能": "库存管理、销售分析"}', 
 '{"零售价": "SGD1999", "批发价": "SGD1599", "租赁价": "SGD119/月"}', 
 'https://qingo.sg/products/plus', 
 '["https://example.com/qg-plus1.jpg", "https://example.com/qg-plus2.jpg"]', 
 NOW(), NOW()),

-- TCN 产品
(6, 'TCN Smart', 'TCN-S-2026', '智能售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "55W", "容量": "220件", "支付系统": "信用卡、移动支付", "AI功能": "库存管理"}', 
 '{"零售价": "₩2,990,000", "批发价": "₩2,490,000", "租赁价": "₩199,000/月"}', 
 'https://tcn.co.kr/products/smart', 
 '["https://example.com/tcn-smart1.jpg", "https://example.com/tcn-smart2.jpg"]', 
 NOW(), NOW()),
(6, 'TCN Premium', 'TCN-P-2026', '高端售货机', 
 '{"屏幕尺寸": "27寸", "功耗": "75W", "容量": "300件", "支付系统": "全渠道支付", "AI功能": "商品识别、用户分析"}', 
 '{"零售价": "₩3,990,000", "批发价": "₩3,290,000", "租赁价": "₩299,000/月"}', 
 'https://tcn.co.kr/products/premium', 
 '["https://example.com/tcn-premium1.jpg", "https://example.com/tcn-premium2.jpg"]', 
 NOW(), NOW()),

-- Grabotech 产品
(7, 'Grabotech Elite', 'GT-E-2026', '高端智能柜', 
 '{"屏幕尺寸": "32寸", "功耗": "90W", "容量": "400件", "支付系统": "全渠道支付、生物识别", "AI功能": "人脸识别、个性化推荐、预测分析"}', 
 '{"零售价": "AED14999", "批发价": "AED11999", "租赁价": "AED799/月"}', 
 'https://grabotech.ae/products/elite', 
 '["https://example.com/gt-elite1.jpg", "https://example.com/gt-elite2.jpg"]', 
 NOW(), NOW()),
(7, 'Grabotech Standard', 'GT-S-2026', '标准智能柜', 
 '{"屏幕尺寸": "23.8寸", "功耗": "65W", "容量": "280件", "支付系统": "信用卡、移动支付", "AI功能": "库存管理、销售分析"}', 
 '{"零售价": "AED9999", "批发价": "AED7999", "租赁价": "AED599/月"}', 
 'https://grabotech.ae/products/standard', 
 '["https://example.com/gt-standard1.jpg", "https://example.com/gt-standard2.jpg"]', 
 NOW(), NOW()),

-- Hiron 产品
(8, 'Hiron One', 'HR-ONE-2026', '一体化智能零售终端', 
 '{"屏幕尺寸": "27寸", "功耗": "70W", "容量": "350件", "支付系统": "全渠道支付", "AI功能": "视觉识别、行为分析、智能推荐"}', 
 '{"零售价": "$2799", "批发价": "$2299", "租赁价": "$179/月"}', 
 'https://hiron.global/products/one', 
 '["https://example.com/hr-one1.jpg", "https://example.com/hr-one2.jpg"]', 
 NOW(), NOW()),
(8, 'Hiron Mini', 'HR-MINI-2026', '小型智能终端', 
 '{"屏幕尺寸": "15.6寸", "功耗": "35W", "容量": "120件", "支付系统": "移动支付", "AI功能": "基础识别、库存管理"}', 
 '{"零售价": "$1299", "批发价": "$999", "租赁价": "$79/月"}', 
 'https://hiron.global/products/mini', 
 '["https://example.com/hr-mini1.jpg", "https://example.com/hr-mini2.jpg"]', 
 NOW(), NOW()),

-- HAHA 产品
(9, 'HAHA Pro', 'HAHA-PRO-2026', '专业智能售货机', 
 '{"屏幕尺寸": "27寸", "功耗": "65W", "容量": "350件", "支付系统": "全渠道支付、生物识别", "AI功能": "视觉识别、行为分析、预测库存、智能推荐"}', 
 '{"零售价": "$2699", "批发价": "$2199", "租赁价": "$169/月"}', 
 'https://haha.com/products/pro', 
 '["https://example.com/haha-pro1.jpg", "https://example.com/haha-pro2.jpg"]', 
 NOW(), NOW()),
(9, 'HAHA Lite', 'HAHA-LITE-2026', '轻量智能售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "40W", "容量": "180件", "支付系统": "移动支付、信用卡", "AI功能": "基础识别、库存管理、销售分析"}', 
 '{"零售价": "$1399", "批发价": "$1099", "租赁价": "$89/月"}', 
 'https://haha.com/products/lite', 
 '["https://example.com/haha-lite1.jpg", "https://example.com/haha-lite2.jpg"]', 
 NOW(), NOW()),

-- SmartVend 产品
(10, 'SmartVend X1', 'SV-X1-2026', '智能售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "55W", "容量": "220件", "支付系统": "信用卡、移动支付", "AI功能": "视觉识别、库存管理"}', 
 '{"零售价": "$2899", "批发价": "$2399", "租赁价": "$189/月"}', 
 'https://smartvend.com/products/x1', 
 '["https://example.com/sv-x1-1.jpg", "https://example.com/sv-x1-2.jpg"]', 
 NOW(), NOW()),
(10, 'SmartVend Mini', 'SV-MINI-2026', '小型售货机', 
 '{"屏幕尺寸": "15.6寸", "功耗": "35W", "容量": "120件", "支付系统": "移动支付", "AI功能": "基础库存管理"}', 
 '{"零售价": "$1399", "批发价": "$1099", "租赁价": "$89/月"}', 
 'https://smartvend.com/products/mini', 
 '["https://example.com/sv-mini-1.jpg", "https://example.com/sv-mini-2.jpg"]', 
 NOW(), NOW()),

-- EuroShop 产品
(11, 'EuroShop Pro', 'ES-PRO-2026', '智能柜', 
 '{"屏幕尺寸": "23.8寸", "功耗": "65W", "容量": "300件", "支付系统": "信用卡、NFC、移动支付", "AI功能": "商品识别、用户分析"}', 
 '{"零售价": "€2699", "批发价": "€2199", "租赁价": "€179/月"}', 
 'https://euroshop.eu/products/pro', 
 '["https://example.com/es-pro-1.jpg", "https://example.com/es-pro-2.jpg"]', 
 NOW(), NOW()),
(11, 'EuroShop Express', 'ES-EXPRESS-2026', '快速售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "45W", "容量": "200件", "支付系统": "移动支付、信用卡", "AI功能": "库存管理"}', 
 '{"零售价": "€1999", "批发价": "€1599", "租赁价": "€129/月"}', 
 'https://euroshop.eu/products/express', 
 '["https://example.com/es-express-1.jpg", "https://example.com/es-express-2.jpg"]', 
 NOW(), NOW()),

-- AusVend 产品
(12, 'AusVend Prime', 'AV-PRIME-2026', '标准售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "50W", "容量": "250件", "支付系统": "信用卡、移动支付", "AI功能": "库存管理"}', 
 '{"零售价": "A$2399", "批发价": "A$1899", "租赁价": "A$139/月"}', 
 'https://ausvend.com.au/products/prime', 
 '["https://example.com/av-prime-1.jpg", "https://example.com/av-prime-2.jpg"]', 
 NOW(), NOW()),
(12, 'AusVend Compact', 'AV-COMPACT-2026', '小型售货机', 
 '{"屏幕尺寸": "12寸", "功耗": "30W", "容量": "100件", "支付系统": "移动支付", "AI功能": "基础功能"}', 
 '{"零售价": "A$1199", "批发价": "A$899", "租赁价": "A$69/月"}', 
 'https://ausvend.com.au/products/compact', 
 '["https://example.com/av-compact-1.jpg", "https://example.com/av-compact-2.jpg"]', 
 NOW(), NOW()),

-- TechVend 产品
(13, 'TechVend Vision', 'TV-VISION-2026', '视觉识别售货机', 
 '{"屏幕尺寸": "27寸", "功耗": "75W", "容量": "350件", "支付系统": "全渠道支付", "AI功能": "视觉识别、行为分析、预测库存"}', 
 '{"零售价": "¥18999", "批发价": "¥14999", "租赁价": "¥899/月"}', 
 'https://techvend.jp/products/vision', 
 '["https://example.com/tv-vision-1.jpg", "https://example.com/tv-vision-2.jpg"]', 
 NOW(), NOW()),
(13, 'TechVend Smart', 'TV-SMART-2026', '智能售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "55W", "容量": "220件", "支付系统": "移动支付、信用卡", "AI功能": "库存管理、销售分析"}', 
 '{"零售价": "¥13999", "批发价": "¥10999", "租赁价": "¥699/月"}', 
 'https://techvend.jp/products/smart', 
 '["https://example.com/tv-smart-1.jpg", "https://example.com/tv-smart-2.jpg"]', 
 NOW(), NOW()),

-- AsiaVend 产品
(14, 'AsiaVend Go', 'AV-GO-2026', '移动支付售货机', 
 '{"屏幕尺寸": "15.6寸", "功耗": "40W", "容量": "150件", "支付系统": "移动支付、二维码", "AI功能": "基础库存管理"}', 
 '{"零售价": "SGD1399", "批发价": "SGD1099", "租赁价": "SGD79/月"}', 
 'https://asiavend.sg/products/go', 
 '["https://example.com/av-go-1.jpg", "https://example.com/av-go-2.jpg"]', 
 NOW(), NOW()),
(14, 'AsiaVend Pro', 'AV-PRO-2026', '智能售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "50W", "容量": "200件", "支付系统": "移动支付、信用卡", "AI功能": "库存管理、销售分析"}', 
 '{"零售价": "SGD1899", "批发价": "SGD1499", "租赁价": "SGD109/月"}', 
 'https://asiavend.sg/products/pro', 
 '["https://example.com/av-pro-1.jpg", "https://example.com/av-pro-2.jpg"]', 
 NOW(), NOW()),

-- KORetail 产品
(15, 'KORetail Smart', 'KR-SMART-2026', '智能售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "60W", "容量": "220件", "支付系统": "信用卡、移动支付", "AI功能": "库存管理"}', 
 '{"零售价": "₩2,890,000", "批发价": "₩2,390,000", "租赁价": "₩189,000/月"}', 
 'https://koretail.kr/products/smart', 
 '["https://example.com/kr-smart-1.jpg", "https://example.com/kr-smart-2.jpg"]', 
 NOW(), NOW()),
(15, 'KORetail Premium', 'KR-PREMIUM-2026', '高端售货机', 
 '{"屏幕尺寸": "27寸", "功耗": "80W", "容量": "300件", "支付系统": "全渠道支付", "AI功能": "商品识别、用户分析"}', 
 '{"零售价": "₩3,890,000", "批发价": "₩3,190,000", "租赁价": "₩289,000/月"}', 
 'https://koretail.kr/products/premium', 
 '["https://example.com/kr-premium-1.jpg", "https://example.com/kr-premium-2.jpg"]', 
 NOW(), NOW()),

-- MideastVend 产品
(16, 'MideastVend Elite', 'MV-ELITE-2026', '高端智能柜', 
 '{"屏幕尺寸": "32寸", "功耗": "95W", "容量": "400件", "支付系统": "全渠道支付、生物识别", "AI功能": "人脸识别、个性化推荐、预测分析"}', 
 '{"零售价": "AED13999", "批发价": "AED10999", "租赁价": "AED699/月"}', 
 'https://mideastvend.ae/products/elite', 
 '["https://example.com/mv-elite-1.jpg", "https://example.com/mv-elite-2.jpg"]', 
 NOW(), NOW()),
(16, 'MideastVend Standard', 'MV-STANDARD-2026', '标准智能柜', 
 '{"屏幕尺寸": "23.8寸", "功耗": "70W", "容量": "280件", "支付系统": "信用卡、移动支付", "AI功能": "库存管理、销售分析"}', 
 '{"零售价": "AED8999", "批发价": "AED6999", "租赁价": "AED499/月"}', 
 'https://mideastvend.ae/products/standard', 
 '["https://example.com/mv-standard-1.jpg", "https://example.com/mv-standard-2.jpg"]', 
 NOW(), NOW()),

-- GlobalVend 产品
(17, 'GlobalVend One', 'GV-ONE-2026', '一体化智能零售终端', 
 '{"屏幕尺寸": "27寸", "功耗": "75W", "容量": "350件", "支付系统": "全渠道支付", "AI功能": "视觉识别、行为分析、智能推荐"}', 
 '{"零售价": "$2699", "批发价": "$2199", "租赁价": "$169/月"}', 
 'https://globalvend.com/products/one', 
 '["https://example.com/gv-one-1.jpg", "https://example.com/gv-one-2.jpg"]', 
 NOW(), NOW()),
(17, 'GlobalVend Mini', 'GV-MINI-2026', '小型智能终端', 
 '{"屏幕尺寸": "15.6寸", "功耗": "40W", "容量": "120件", "支付系统": "移动支付", "AI功能": "基础识别、库存管理"}', 
 '{"零售价": "$1199", "批发价": "$899", "租赁价": "$69/月"}', 
 'https://globalvend.com/products/mini', 
 '["https://example.com/gv-mini-1.jpg", "https://example.com/gv-mini-2.jpg"]', 
 NOW(), NOW()),

-- FutureVend 产品
(18, 'FutureVend AI', 'FV-AI-2026', 'AI智能售货机', 
 '{"屏幕尺寸": "27寸", "功耗": "80W", "容量": "350件", "支付系统": "全渠道支付、生物识别", "AI功能": "视觉识别、行为分析、预测库存、智能推荐"}', 
 '{"零售价": "$3299", "批发价": "$2799", "租赁价": "$219/月"}', 
 'https://futurevend.com/products/ai', 
 '["https://example.com/fv-ai-1.jpg", "https://example.com/fv-ai-2.jpg"]', 
 NOW(), NOW()),
(18, 'FutureVend Auto', 'FV-AUTO-2026', '自动化售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "60W", "容量": "220件", "支付系统": "移动支付、信用卡", "AI功能": "自动补货、库存管理"}', 
 '{"零售价": "$1999", "批发价": "$1599", "租赁价": "$129/月"}', 
 'https://futurevend.com/products/auto', 
 '["https://example.com/fv-auto-1.jpg", "https://example.com/fv-auto-2.jpg"]', 
 NOW(), NOW()),

-- QuickVend 产品
(19, 'QuickVend Fast', 'QV-FAST-2026', '快速售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "45W", "容量": "200件", "支付系统": "移动支付、信用卡", "AI功能": "快速识别、库存管理"}', 
 '{"零售价": "$1799", "批发价": "$1399", "租赁价": "$109/月"}', 
 'https://quickvend.com/products/fast', 
 '["https://example.com/qv-fast-1.jpg", "https://example.com/qv-fast-2.jpg"]', 
 NOW(), NOW()),
(19, 'QuickVend Compact', 'QV-COMPACT-2026', '紧凑型售货机', 
 '{"屏幕尺寸": "15.6寸", "功耗": "35W", "容量": "120件", "支付系统": "移动支付", "AI功能": "基础库存管理"}', 
 '{"零售价": "$1099", "批发价": "$799", "租赁价": "$59/月"}', 
 'https://quickvend.com/products/compact', 
 '["https://example.com/qv-compact-1.jpg", "https://example.com/qv-compact-2.jpg"]', 
 NOW(), NOW()),

-- NordicRetail 产品
(20, 'NordicRetail Eco', 'NR-ECO-2026', '环保智能柜', 
 '{"屏幕尺寸": "23.8寸", "功耗": "45W", "容量": "280件", "支付系统": "信用卡、NFC、移动支付", "AI功能": "商品识别、用户分析、能源管理"}', 
 '{"零售价": "€2599", "批发价": "€2099", "租赁价": "€169/月"}', 
 'https://nordicretail.no/products/eco', 
 '["https://example.com/nr-eco-1.jpg", "https://example.com/nr-eco-2.jpg"]', 
 NOW(), NOW()),
(20, 'NordicRetail Smart', 'NR-SMART-2026', '智能售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "35W", "容量": "200件", "支付系统": "移动支付、信用卡", "AI功能": "库存管理、能源优化"}', 
 '{"零售价": "€1899", "批发价": "€1499", "租赁价": "€119/月"}', 
 'https://nordicretail.no/products/smart', 
 '["https://example.com/nr-smart-1.jpg", "https://example.com/nr-smart-2.jpg"]', 
 NOW(), NOW()),

-- PacificVend 产品
(21, 'PacificVend Max', 'PV-MAX-2026', '标准售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "45W", "容量": "250件", "支付系统": "信用卡、移动支付", "AI功能": "库存管理"}', 
 '{"零售价": "NZ$2499", "批发价": "NZ$1999", "租赁价": "NZ$149/月"}', 
 'https://pacificvend.nz/products/max', 
 '["https://example.com/pv-max-1.jpg", "https://example.com/pv-max-2.jpg"]', 
 NOW(), NOW()),
(21, 'PacificVend Mini', 'PV-MINI-2026', '小型售货机', 
 '{"屏幕尺寸": "12寸", "功耗": "25W", "容量": "80件", "支付系统": "移动支付", "AI功能": "基础功能"}', 
 '{"零售价": "NZ$1299", "批发价": "NZ$999", "租赁价": "NZ$79/月"}', 
 'https://pacificvend.nz/products/mini', 
 '["https://example.com/pv-mini-1.jpg", "https://example.com/pv-mini-2.jpg"]', 
 NOW(), NOW()),

-- NipponTech 产品
(22, 'NipponTech Smart', 'NT-SMART-2026', '智能售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "55W", "容量": "220件", "支付系统": "信用卡、移动支付", "AI功能": "库存管理"}', 
 '{"零售价": "¥17999", "批发价": "¥13999", "租赁价": "¥799/月"}', 
 'https://nippontech.jp/products/smart', 
 '["https://example.com/nt-smart-1.jpg", "https://example.com/nt-smart-2.jpg"]', 
 NOW(), NOW()),
(22, 'NipponTech Premium', 'NT-PREMIUM-2026', '高端售货机', 
 '{"屏幕尺寸": "27寸", "功耗": "75W", "容量": "300件", "支付系统": "全渠道支付", "AI功能": "商品识别、用户分析"}', 
 '{"零售价": "¥24999", "批发价": "¥19999", "租赁价": "¥1199/月"}', 
 'https://nippontech.jp/products/premium', 
 '["https://example.com/nt-premium-1.jpg", "https://example.com/nt-premium-2.jpg"]', 
 NOW(), NOW()),

-- SEAVend 产品
(23, 'SEAVend Go', 'SV-GO-2026', '移动支付售货机', 
 '{"屏幕尺寸": "15.6寸", "功耗": "35W", "容量": "150件", "支付系统": "移动支付、二维码", "AI功能": "基础库存管理"}', 
 '{"零售价": "MYR5499", "批发价": "MYR4399", "租赁价": "MYR349/月"}', 
 'https://seavend.my/products/go', 
 '["https://example.com/sv-go-1.jpg", "https://example.com/sv-go-2.jpg"]', 
 NOW(), NOW()),
(23, 'SEAVend Pro', 'SV-PRO-2026', '智能售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "45W", "容量": "200件", "支付系统": "移动支付、信用卡", "AI功能": "库存管理、销售分析"}', 
 '{"零售价": "MYR7499", "批发价": "MYR5999", "租赁价": "MYR449/月"}', 
 'https://seavend.my/products/pro', 
 '["https://example.com/sv-pro-1.jpg", "https://example.com/sv-pro-2.jpg"]', 
 NOW(), NOW()),

-- HiTechVend 产品
(24, 'HiTechVend Pro', 'HT-PRO-2026', '专业智能售货机', 
 '{"屏幕尺寸": "27寸", "功耗": "85W", "容量": "350件", "支付系统": "全渠道支付、生物识别", "AI功能": "视觉识别、行为分析、预测库存、智能推荐"}', 
 '{"零售价": "$3499", "批发价": "$2999", "租赁价": "$239/月"}', 
 'https://hitechvend.com/products/pro', 
 '["https://example.com/ht-pro-1.jpg", "https://example.com/ht-pro-2.jpg"]', 
 NOW(), NOW()),
(24, 'HiTechVend Lite', 'HT-LITE-2026', '轻量智能售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "60W", "容量": "220件", "支付系统": "移动支付、信用卡", "AI功能": "基础识别、库存管理、销售分析"}', 
 '{"零售价": "$1999", "批发价": "$1599", "租赁价": "$129/月"}', 
 'https://hitechvend.com/products/lite', 
 '["https://example.com/ht-lite-1.jpg", "https://example.com/ht-lite-2.jpg"]', 
 NOW(), NOW()),

-- EcoVend 产品
(25, 'EcoVend Green', 'EV-GREEN-2026', '环保智能柜', 
 '{"屏幕尺寸": "23.8寸", "功耗": "40W", "容量": "280件", "支付系统": "信用卡、NFC、移动支付", "AI功能": "商品识别、用户分析、能源管理"}', 
 '{"零售价": "$2799", "批发价": "$2299", "租赁价": "$179/月"}', 
 'https://ecovend.com/products/green', 
 '["https://example.com/ev-green-1.jpg", "https://example.com/ev-green-2.jpg"]', 
 NOW(), NOW()),
(25, 'EcoVend Mini', 'EV-MINI-2026', '环保小型售货机', 
 '{"屏幕尺寸": "15.6寸", "功耗": "25W", "容量": "120件", "支付系统": "移动支付", "AI功能": "基础识别、能源优化"}', 
 '{"零售价": "$1499", "批发价": "$1099", "租赁价": "$89/月"}', 
 'https://ecovend.com/products/mini', 
 '["https://example.com/ev-mini-1.jpg", "https://example.com/ev-mini-2.jpg"]', 
 NOW(), NOW()),

-- RapidVend 产品
(26, 'RapidVend Quick', 'RV-QUICK-2026', '快速部署售货机', 
 '{"屏幕尺寸": "19寸", "功耗": "45W", "容量": "200件", "支付系统": "移动支付、信用卡", "AI功能": "快速识别、库存管理"}', 
 '{"零售价": "$1699", "批发价": "$1299", "租赁价": "$99/月"}', 
 'https://rapidvend.com/products/quick', 
 '["https://example.com/rv-quick-1.jpg", "https://example.com/rv-quick-2.jpg"]', 
 NOW(), NOW()),
(26, 'RapidVend Express', 'RV-EXPRESS-2026', '快递售货机', 
 '{"屏幕尺寸": "15.6寸", "功耗": "35W", "容量": "120件", "支付系统": "移动支付", "AI功能": "基础库存管理"}', 
 '{"零售价": "$999", "批发价": "$699", "租赁价": "$49/月"}', 
 'https://rapidvend.com/products/express', 
 '["https://example.com/rv-express-1.jpg", "https://example.com/rv-express-2.jpg"]', 
 NOW(), NOW()),

-- NextVend 产品
(27, 'NextVend Neo', 'NV-NEO-2026', '下一代智能售货机', 
 '{"屏幕尺寸": "27寸", "功耗": "80W", "容量": "350件", "支付系统": "全渠道支付、生物识别、加密货币", "AI功能": "视觉识别、行为分析、预测库存、智能推荐、元宇宙整合"}', 
 '{"零售价": "$3799", "批发价": "$3199", "租赁价": "$259/月"}', 
 'https://nextvend.com/products/neo', 
 '["https://example.com/nv-neo-1.jpg", "https://example.com/nv-neo-2.jpg"]', 
 NOW(), NOW()),
(27, 'NextVend Edge', 'NV-EDGE-2026', '边缘计算售货机', 
 '{"屏幕尺寸": "21.5寸", "功耗": "65W", "容量": "220件", "支付系统": "移动支付、信用卡", "AI功能": "边缘计算、本地识别、库存管理"}', 
 '{"零售价": "$2199", "批发价": "$1799", "租赁价": "$149/月"}', 
 'https://nextvend.com/products/edge', 
 '["https://example.com/nv-edge-1.jpg", "https://example.com/nv-edge-2.jpg"]', 
 NOW(), NOW());

-- 插入竞品变更数据
INSERT INTO competitor_changes (competitor_id, change_type, field_name, old_value, new_value, source_url, detected_at, is_read, created_at, updated_at) VALUES
-- Micromart 变更
(1, 'price', 'Micromart Pro 零售价', '$3299', '$2999', 'https://micromart.com/news/price-update', NOW() - INTERVAL '7 days', false, NOW(), NOW()),
(1, 'spec', 'Micromart Pro AI功能', '视觉识别', '视觉识别、库存管理', 'https://micromart.com/products/pro', NOW() - INTERVAL '14 days', true, NOW(), NOW()),
(1, 'product', '新产品发布', '无', 'Micromart Lite', 'https://micromart.com/news/new-product', NOW() - INTERVAL '30 days', true, NOW(), NOW()),

-- 365 变更
(2, 'price', '365 Smart Cabinet 批发价', '€2499', '€2299', 'https://365retail.com/news/pricing', NOW() - INTERVAL '5 days', false, NOW(), NOW()),
(2, 'spec', '365 Kiosk 屏幕尺寸', '27寸', '32寸', 'https://365retail.com/products/kiosk', NOW() - INTERVAL '12 days', true, NOW(), NOW()),
(2, 'news', '公司新闻', '无', '365获得1000万欧元融资', 'https://365retail.com/news/funding', NOW() - INTERVAL '20 days', true, NOW(), NOW()),

-- vendera 变更
(3, 'price', 'Vendera Max 租赁价', 'A$169/月', 'A$149/月', 'https://vendera.com.au/news/pricing', NOW() - INTERVAL '3 days', false, NOW(), NOW()),
(3, 'spec', 'Vendera Mini 容量', '60件', '80件', 'https://vendera.com.au/products/mini', NOW() - INTERVAL '10 days', true, NOW(), NOW()),
(3, 'news', '市场扩张', '无', 'vendera进入新西兰市场', 'https://vendera.com.au/news/expansion', NOW() - INTERVAL '15 days', true, NOW(), NOW()),

-- sandstar 变更
(4, 'price', 'Sandstar Vision 零售价', '¥21999', '¥19999', 'https://sandstar.jp/news/price', NOW() - INTERVAL '6 days', false, NOW(), NOW()),
(4, 'spec', 'Sandstar Express AI功能', '快速识别', '快速识别、用户分析', 'https://sandstar.jp/products/express', NOW() - INTERVAL '18 days', true, NOW(), NOW()),
(4, 'news', '技术合作', '无', 'sandstar与NVIDIA达成AI技术合作', 'https://sandstar.jp/news/partnership', NOW() - INTERVAL '25 days', true, NOW(), NOW()),

-- Qingo 变更
(5, 'price', 'Qingo Go 零售价', 'SGD1599', 'SGD1499', 'https://qingo.sg/news/pricing', NOW() - INTERVAL '4 days', false, NOW(), NOW()),
(5, 'spec', 'Qingo Plus 支付系统', '移动支付', '移动支付、信用卡', 'https://qingo.sg/products/plus', NOW() - INTERVAL '16 days', true, NOW(), NOW()),
(5, 'product', '新产品发布', '无', 'Qingo Plus', 'https://qingo.sg/news/new-product', NOW() - INTERVAL '28 days', true, NOW(), NOW()),

-- TCN 变更
(6, 'price', 'TCN Smart 批发价', '₩2,690,000', '₩2,490,000', 'https://tcn.co.kr/news/price', NOW() - INTERVAL '8 days', false, NOW(), NOW()),
(6, 'spec', 'TCN Premium 功耗', '85W', '75W', 'https://tcn.co.kr/products/premium', NOW() - INTERVAL '13 days', true, NOW(), NOW()),
(6, 'news', '战略调整', '无', 'TCN专注于智能零售解决方案', 'https://tcn.co.kr/news/strategy', NOW() - INTERVAL '22 days', true, NOW(), NOW()),

-- Grabotech 变更
(7, 'price', 'Grabotech Elite 租赁价', 'AED899/月', 'AED799/月', 'https://grabotech.ae/news/pricing', NOW() - INTERVAL '2 days', false, NOW(), NOW()),
(7, 'spec', 'Grabotech Standard 容量', '250件', '280件', 'https://grabotech.ae/products/standard', NOW() - INTERVAL '9 days', true, NOW(), NOW()),
(7, 'news', '政府合作', '无', 'Grabotech获得迪拜智能城市项目', 'https://grabotech.ae/news/government', NOW() - INTERVAL '19 days', true, NOW(), NOW()),

-- Hiron 变更
(8, 'price', 'Hiron One 零售价', '$2999', '$2799', 'https://hiron.global/news/price', NOW() - INTERVAL '1 days', false, NOW(), NOW()),
(8, 'spec', 'Hiron Mini 屏幕尺寸', '12寸', '15.6寸', 'https://hiron.global/products/mini', NOW() - INTERVAL '11 days', true, NOW(), NOW()),
(8, 'news', '全球扩张', '无', 'Hiron进入欧洲市场', 'https://hiron.global/news/expansion', NOW() - INTERVAL '26 days', true, NOW(), NOW()),

-- HAHA 变更
(9, 'price', 'HAHA Pro 批发价', '$2299', '$2199', 'https://haha.com/news/price', NOW() - INTERVAL '5 days', false, NOW(), NOW()),
(9, 'spec', 'HAHA Lite AI功能', '基础识别', '基础识别、库存管理、销售分析', 'https://haha.com/products/lite', NOW() - INTERVAL '17 days', true, NOW(), NOW()),
(9, 'news', '技术突破', '无', 'HAHA发布新一代AI视觉识别技术', 'https://haha.com/news/technology', NOW() - INTERVAL '24 days', true, NOW(), NOW()),

-- SmartVend 变更
(10, 'price', 'SmartVend X1 零售价', '$3099', '$2899', 'https://smartvend.com/news/price-update', NOW() - INTERVAL '6 days', false, NOW(), NOW()),
(10, 'spec', 'SmartVend X1 AI功能', '视觉识别', '视觉识别、库存管理', 'https://smartvend.com/products/x1', NOW() - INTERVAL '15 days', true, NOW(), NOW()),
(10, 'product', '新产品发布', '无', 'SmartVend Mini', 'https://smartvend.com/news/new-product', NOW() - INTERVAL '28 days', true, NOW(), NOW()),

-- EuroShop 变更
(11, 'price', 'EuroShop Pro 批发价', '€2399', '€2199', 'https://euroshop.eu/news/pricing', NOW() - INTERVAL '4 days', false, NOW(), NOW()),
(11, 'spec', 'EuroShop Express 屏幕尺寸', '17寸', '19寸', 'https://euroshop.eu/products/express', NOW() - INTERVAL '13 days', true, NOW(), NOW()),
(11, 'news', '公司新闻', '无', 'EuroShop获得800万欧元融资', 'https://euroshop.eu/news/funding', NOW() - INTERVAL '22 days', true, NOW(), NOW()),

-- AusVend 变更
(12, 'price', 'AusVend Prime 租赁价', 'A$159/月', 'A$139/月', 'https://ausvend.com.au/news/pricing', NOW() - INTERVAL '3 days', false, NOW(), NOW()),
(12, 'spec', 'AusVend Compact 容量', '80件', '100件', 'https://ausvend.com.au/products/compact', NOW() - INTERVAL '11 days', true, NOW(), NOW()),
(12, 'news', '市场扩张', '无', 'AusVend进入澳大利亚新南威尔士州市场', 'https://ausvend.com.au/news/expansion', NOW() - INTERVAL '19 days', true, NOW(), NOW()),

-- TechVend 变更
(13, 'price', 'TechVend Vision 零售价', '¥20999', '¥18999', 'https://techvend.jp/news/price', NOW() - INTERVAL '7 days', false, NOW(), NOW()),
(13, 'spec', 'TechVend Smart AI功能', '库存管理', '库存管理、销售分析', 'https://techvend.jp/products/smart', NOW() - INTERVAL '18 days', true, NOW(), NOW()),
(13, 'news', '技术合作', '无', 'TechVend与索尼达成AI技术合作', 'https://techvend.jp/news/partnership', NOW() - INTERVAL '26 days', true, NOW(), NOW()),

-- AsiaVend 变更
(14, 'price', 'AsiaVend Go 零售价', 'SGD1499', 'SGD1399', 'https://asiavend.sg/news/pricing', NOW() - INTERVAL '5 days', false, NOW(), NOW()),
(14, 'spec', 'AsiaVend Pro 支付系统', '移动支付', '移动支付、信用卡', 'https://asiavend.sg/products/pro', NOW() - INTERVAL '16 days', true, NOW(), NOW()),
(14, 'product', '新产品发布', '无', 'AsiaVend Pro', 'https://asiavend.sg/news/new-product', NOW() - INTERVAL '27 days', true, NOW(), NOW()),

-- KORetail 变更
(15, 'price', 'KORetail Smart 批发价', '₩2,590,000', '₩2,390,000', 'https://koretail.kr/news/price', NOW() - INTERVAL '8 days', false, NOW(), NOW()),
(15, 'spec', 'KORetail Premium 功耗', '90W', '80W', 'https://koretail.kr/products/premium', NOW() - INTERVAL '14 days', true, NOW(), NOW()),
(15, 'news', '战略调整', '无', 'KORetail专注于智能柜解决方案', 'https://koretail.kr/news/strategy', NOW() - INTERVAL '23 days', true, NOW(), NOW()),

-- MideastVend 变更
(16, 'price', 'MideastVend Elite 租赁价', 'AED799/月', 'AED699/月', 'https://mideastvend.ae/news/pricing', NOW() - INTERVAL '2 days', false, NOW(), NOW()),
(16, 'spec', 'MideastVend Standard 容量', '250件', '280件', 'https://mideastvend.ae/products/standard', NOW() - INTERVAL '10 days', true, NOW(), NOW()),
(16, 'news', '政府合作', '无', 'MideastVend获得迪拜智能城市项目', 'https://mideastvend.ae/news/government', NOW() - INTERVAL '20 days', true, NOW(), NOW()),

-- GlobalVend 变更
(17, 'price', 'GlobalVend One 零售价', '$2899', '$2699', 'https://globalvend.com/news/price', NOW() - INTERVAL '1 days', false, NOW(), NOW()),
(17, 'spec', 'GlobalVend Mini 屏幕尺寸', '12寸', '15.6寸', 'https://globalvend.com/products/mini', NOW() - INTERVAL '12 days', true, NOW(), NOW()),
(17, 'news', '全球扩张', '无', 'GlobalVend进入拉丁美洲市场', 'https://globalvend.com/news/expansion', NOW() - INTERVAL '25 days', true, NOW(), NOW()),

-- FutureVend 变更
(18, 'price', 'FutureVend AI 批发价', '$2999', '$2799', 'https://futurevend.com/news/price', NOW() - INTERVAL '6 days', false, NOW(), NOW()),
(18, 'spec', 'FutureVend Auto AI功能', '自动补货', '自动补货、库存管理', 'https://futurevend.com/products/auto', NOW() - INTERVAL '17 days', true, NOW(), NOW()),
(18, 'news', '技术突破', '无', 'FutureVend发布新一代AI预测技术', 'https://futurevend.com/news/technology', NOW() - INTERVAL '24 days', true, NOW(), NOW()),

-- QuickVend 变更
(19, 'price', 'QuickVend Fast 零售价', '$1899', '$1799', 'https://quickvend.com/news/price-update', NOW() - INTERVAL '4 days', false, NOW(), NOW()),
(19, 'spec', 'QuickVend Fast AI功能', '快速识别', '快速识别、库存管理', 'https://quickvend.com/products/fast', NOW() - INTERVAL '15 days', true, NOW(), NOW()),
(19, 'product', '新产品发布', '无', 'QuickVend Compact', 'https://quickvend.com/news/new-product', NOW() - INTERVAL '28 days', true, NOW(), NOW()),

-- NordicRetail 变更
(20, 'price', 'NordicRetail Eco 批发价', '€2299', '€2099', 'https://nordicretail.no/news/pricing', NOW() - INTERVAL '3 days', false, NOW(), NOW()),
(20, 'spec', 'NordicRetail Smart 功耗', '45W', '35W', 'https://nordicretail.no/products/smart', NOW() - INTERVAL '13 days', true, NOW(), NOW()),
(20, 'news', '环保认证', '无', 'NordicRetail获得欧盟环保认证', 'https://nordicretail.no/news/certification', NOW() - INTERVAL '22 days', true, NOW(), NOW()),

-- PacificVend 变更
(21, 'price', 'PacificVend Max 租赁价', 'NZ$169/月', 'NZ$149/月', 'https://pacificvend.nz/news/pricing', NOW() - INTERVAL '5 days', false, NOW(), NOW()),
(21, 'spec', 'PacificVend Mini 容量', '60件', '80件', 'https://pacificvend.nz/products/mini', NOW() - INTERVAL '11 days', true, NOW(), NOW()),
(21, 'news', '市场扩张', '无', 'PacificVend进入斐济市场', 'https://pacificvend.nz/news/expansion', NOW() - INTERVAL '19 days', true, NOW(), NOW()),

-- NipponTech 变更
(22, 'price', 'NipponTech Smart 零售价', '¥18999', '¥17999', 'https://nippontech.jp/news/price', NOW() - INTERVAL '7 days', false, NOW(), NOW()),
(22, 'spec', 'NipponTech Premium AI功能', '商品识别', '商品识别、用户分析', 'https://nippontech.jp/products/premium', NOW() - INTERVAL '18 days', true, NOW(), NOW()),
(22, 'news', '数字化转型', '无', 'NipponTech启动数字化转型战略', 'https://nippontech.jp/news/digital-transformation', NOW() - INTERVAL '26 days', true, NOW(), NOW()),

-- SEAVend 变更
(23, 'price', 'SEAVend Go 零售价', 'MYR5999', 'MYR5499', 'https://seavend.my/news/pricing', NOW() - INTERVAL '6 days', false, NOW(), NOW()),
(23, 'spec', 'SEAVend Pro 支付系统', '移动支付', '移动支付、信用卡', 'https://seavend.my/products/pro', NOW() - INTERVAL '16 days', true, NOW(), NOW()),
(23, 'product', '新产品发布', '无', 'SEAVend Pro', 'https://seavend.my/news/new-product', NOW() - INTERVAL '27 days', true, NOW(), NOW()),

-- HiTechVend 变更
(24, 'price', 'HiTechVend Pro 批发价', '$3199', '$2999', 'https://hitechvend.com/news/price', NOW() - INTERVAL '4 days', false, NOW(), NOW()),
(24, 'spec', 'HiTechVend Lite AI功能', '基础识别', '基础识别、库存管理、销售分析', 'https://hitechvend.com/products/lite', NOW() - INTERVAL '17 days', true, NOW(), NOW()),
(24, 'news', '技术合作', '无', 'HiTechVend与英特尔达成技术合作', 'https://hitechvend.com/news/partnership', NOW() - INTERVAL '24 days', true, NOW(), NOW()),

-- EcoVend 变更
(25, 'price', 'EcoVend Green 零售价', '$2999', '$2799', 'https://ecovend.com/news/price-update', NOW() - INTERVAL '5 days', false, NOW(), NOW()),
(25, 'spec', 'EcoVend Green AI功能', '商品识别', '商品识别、用户分析、能源管理', 'https://ecovend.com/products/green', NOW() - INTERVAL '15 days', true, NOW(), NOW()),
(25, 'news', '环保倡议', '无', 'EcoVend启动全球环保零售倡议', 'https://ecovend.com/news/initiative', NOW() - INTERVAL '28 days', true, NOW(), NOW()),

-- RapidVend 变更
(26, 'price', 'RapidVend Quick 批发价', '$1399', '$1299', 'https://rapidvend.com/news/pricing', NOW() - INTERVAL '3 days', false, NOW(), NOW()),
(26, 'spec', 'RapidVend Express 屏幕尺寸', '12寸', '15.6寸', 'https://rapidvend.com/products/express', NOW() - INTERVAL '13 days', true, NOW(), NOW()),
(26, 'news', '服务升级', '无', 'RapidVend推出24小时快速部署服务', 'https://rapidvend.com/news/service-upgrade', NOW() - INTERVAL '22 days', true, NOW(), NOW()),

-- NextVend 变更
(27, 'price', 'NextVend Neo 零售价', '$3999', '$3799', 'https://nextvend.com/news/price', NOW() - INTERVAL '2 days', false, NOW(), NOW()),
(27, 'spec', 'NextVend Edge AI功能', '边缘计算', '边缘计算、本地识别、库存管理', 'https://nextvend.com/products/edge', NOW() - INTERVAL '14 days', true, NOW(), NOW()),
(27, 'news', '技术突破', '无', 'NextVend发布元宇宙零售解决方案', 'https://nextvend.com/news/metaverse', NOW() - INTERVAL '25 days', true, NOW(), NOW());

-- 验证插入结果
SELECT COUNT(*) AS competitor_count FROM competitors;
SELECT COUNT(*) AS product_count FROM competitor_products;
SELECT COUNT(*) AS change_count FROM competitor_changes;
