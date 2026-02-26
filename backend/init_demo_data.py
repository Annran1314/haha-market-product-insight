import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine
from app.models.user import User
from app.models.competitor import Competitor, CompetitorProduct, CompetitorChange
from app.models.market_intelligence import MarketIntelligence, MarketReport
from app.models.sentiment import SentimentData, SentimentAnalysis
from app.models.battle_card import BattleCard, ProductComparison
from app.models.knowledge_base import KnowledgeDocument, KnowledgeChunk
from app.models.crawler_task import CrawlerTask
import bcrypt

print("开始初始化演示数据...")

db: Session = SessionLocal()

try:
    print("\n=== 初始化用户数据 ===")
    users_data = [
        {"username": "admin", "email": "admin@haha.com", "is_active": True, "is_admin": True},
        {"username": "analyst", "email": "analyst@haha.com", "is_active": True, "is_admin": False},
        {"username": "product", "email": "product@haha.com", "is_active": True, "is_admin": False},
        {"username": "sales", "email": "sales@haha.com", "is_active": True, "is_admin": False},
        {"username": "marketing", "email": "marketing@haha.com", "is_active": True, "is_admin": False},
        {"username": "tech", "email": "tech@haha.com", "is_active": True, "is_admin": False},
        {"username": "finance", "email": "finance@haha.com", "is_active": True, "is_admin": False},
        {"username": "hr", "email": "hr@haha.com", "is_active": True, "is_admin": False},
        {"username": "operations", "email": "operations@haha.com", "is_active": True, "is_admin": False},
        {"username": "support", "email": "support@haha.com", "is_active": True, "is_admin": False},
        {"username": "intern", "email": "intern@haha.com", "is_active": True, "is_admin": False},
        {"username": "guest", "email": "guest@haha.com", "is_active": True, "is_admin": False},
    ]
    
    password = "password123"
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    for user_data in users_data:
        existing = db.query(User).filter(User.username == user_data["username"]).first()
        if not existing:
            user = User(
                username=user_data["username"],
                email=user_data["email"],
                hashed_password=hashed_password,
                is_active=user_data["is_active"],
                is_admin=user_data["is_admin"],
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            db.add(user)
    db.commit()
    print(f"用户数量: {db.query(User).count()}")

    print("\n=== 初始化竞品数据 ===")
    competitors_data = [
        {"name": "Micromart", "region": "北美", "website": "https://micromart.com", "description": "北美市场智能售货机领导者，专注于AI驱动的零售解决方案",
         "strengths": ["技术领先", "市场份额高", "产品创新能力强"], "weaknesses": ["价格较高", "客户支持响应慢", "全球扩张速度慢"]},
        {"name": "365", "region": "欧洲", "website": "https://365retail.com", "description": "欧洲无人零售解决方案提供商，拥有丰富的行业经验",
         "strengths": ["产品丰富", "欧洲市场领先", "客户服务优质"], "weaknesses": ["创新能力不足", "传统渠道依赖", "数字化转型慢"]},
        {"name": "vendera", "region": "澳新", "website": "https://vendera.com.au", "description": "澳大利亚售货机公司，专注于本地市场服务",
         "strengths": ["本地服务优质", "性价比高", "客户关系良好"], "weaknesses": ["规模较小", "技术水平一般", "全球影响力有限"]},
        {"name": "sandstar", "region": "日韩", "website": "https://sandstar.jp", "description": "AI驱动的零售技术公司，专注于计算机视觉和机器学习",
         "strengths": ["AI技术强大", "用户体验优秀", "产品设计精美"], "weaknesses": ["市场有限", "扩张速度慢", "价格较高"]},
        {"name": "Qingo", "region": "东南亚", "website": "https://qingo.sg", "description": "新加坡智能零售初创公司，专注于移动支付和本地化解决方案",
         "strengths": ["本地化程度高", "价格实惠", "移动支付集成"], "weaknesses": ["品牌知名度低", "功能简单", "技术积累不足"]},
        {"name": "TCN", "region": "日韩", "website": "https://tcn.co.kr", "description": "传统零售技术提供商，在日韩市场拥有稳固地位",
         "strengths": ["市场经验丰富", "客户基础稳固", "售后服务完善"], "weaknesses": ["创新能力不足", "数字化转型慢", "产品迭代周期长"]},
        {"name": "Grabotech", "region": "中东", "website": "https://grabotech.ae", "description": "中东地区智能零售提供商，专注于高端市场",
         "strengths": ["高端定位", "本地化服务", "政府关系良好"], "weaknesses": ["价格昂贵", "技术依赖进口", "区域扩张有限"]},
        {"name": "Hiron", "region": "全球", "website": "https://hiron.global", "description": "新兴智能零售技术公司，快速扩张的全球玩家",
         "strengths": ["增长迅速", "技术创新", "全球布局"], "weaknesses": ["经验不足", "服务网络不完善", "品牌知名度低"]},
        {"name": "HAHA", "region": "全球", "website": "https://haha.com", "description": "全球领先的智能零售解决方案提供商",
         "strengths": ["技术创新", "全球布局", "产品多样性"], "weaknesses": ["部分市场渗透率低", "本地化需加强", "成本控制"]},
        {"name": "SmartVend", "region": "北美", "website": "https://smartvend.com", "description": "北美智能零售技术创新者，专注于无人零售解决方案",
         "strengths": ["技术创新", "用户体验优秀", "市场反应迅速"], "weaknesses": ["价格较高", "服务网络有限", "品牌知名度待提升"]},
        {"name": "EuroShop", "region": "欧洲", "website": "https://euroshop.eu", "description": "欧洲传统零售转型专家，提供全方位零售技术解决方案",
         "strengths": ["行业经验丰富", "本地化服务", "客户基础稳固"], "weaknesses": ["创新能力不足", "数字化转型慢", "产品迭代周期长"]},
        {"name": "AusVend", "region": "澳新", "website": "https://ausvend.com.au", "description": "澳大利亚智能售货机市场领导者，专注于本地服务",
         "strengths": ["本地市场领先", "服务质量高", "性价比优"], "weaknesses": ["规模有限", "技术依赖进口", "全球扩张慢"]},
        {"name": "TechVend", "region": "日韩", "website": "https://techvend.jp", "description": "日韩高科技零售解决方案提供商，专注于AI和物联网技术",
         "strengths": ["技术实力强", "产品设计精美", "用户体验优秀"], "weaknesses": ["价格昂贵", "市场范围小", "服务响应慢"]},
        {"name": "AsiaVend", "region": "东南亚", "website": "https://asiavend.sg", "description": "东南亚智能零售新锐，专注于移动支付和本地化服务",
         "strengths": ["本地化程度高", "价格实惠", "移动支付集成"], "weaknesses": ["技术积累不足", "品牌知名度低", "服务网络有限"]},
        {"name": "KORetail", "region": "日韩", "website": "https://koretail.kr", "description": "韩国零售技术创新公司，专注于智能柜和自助服务解决方案",
         "strengths": ["技术创新", "产品质量高", "市场反应迅速"], "weaknesses": ["价格较高", "全球扩张慢", "服务支持不足"]},
        {"name": "MideastVend", "region": "中东", "website": "https://mideastvend.ae", "description": "中东智能零售解决方案提供商，专注于高端市场和政府项目",
         "strengths": ["高端定位", "政府关系良好", "本地化服务"], "weaknesses": ["价格昂贵", "技术依赖进口", "区域限制"]},
        {"name": "GlobalVend", "region": "全球", "website": "https://globalvend.com", "description": "快速增长的全球智能零售技术公司，业务遍布五大洲",
         "strengths": ["全球布局", "增长迅速", "技术整合能力强"], "weaknesses": ["经验不足", "服务网络不完善", "品牌知名度待提升"]},
        {"name": "FutureVend", "region": "全球", "website": "https://futurevend.com", "description": "专注于未来零售技术的创新公司，引领AI和自动化趋势",
         "strengths": ["技术领先", "创新能力强", "前瞻性战略"], "weaknesses": ["价格高", "市场接受度待验证", "服务支持有限"]},
        {"name": "QuickVend", "region": "北美", "website": "https://quickvend.com", "description": "北美快速售货机服务提供商，专注于便捷和高效",
         "strengths": ["响应速度快", "服务网络完善", "价格实惠"], "weaknesses": ["技术创新不足", "产品种类有限", "品牌影响力小"]},
        {"name": "NordicRetail", "region": "欧洲", "website": "https://nordicretail.no", "description": "北欧可持续零售技术提供商，专注于环保和智能解决方案",
         "strengths": ["可持续发展", "技术先进", "用户体验优秀"], "weaknesses": ["价格较高", "市场范围小", "服务响应慢"]},
    ]
    
    competitors = {}
    for comp_data in competitors_data:
        existing = db.query(Competitor).filter(Competitor.name == comp_data["name"]).first()
        if not existing:
            competitor = Competitor(
                name=comp_data["name"],
                region=comp_data["region"],
                website=comp_data["website"],
                description=comp_data["description"],
                logo_url=f"https://example.com/{comp_data['name'].lower()}-logo.png",
                is_active=True,
                strengths=comp_data["strengths"],
                weaknesses=comp_data["weaknesses"],
                opportunities=["市场增长", "技术创新", "战略合作"],
                threats=["竞争加剧", "成本上升", "监管变化"],
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            db.add(competitor)
            db.flush()
            competitors[comp_data["name"]] = competitor
        else:
            competitors[comp_data["name"]] = existing
    db.commit()
    print(f"竞品数量: {db.query(Competitor).count()}")

    print("\n=== 初始化竞品产品数据 ===")
    products_data = [
        {"competitor_name": "Micromart", "name": "Micromart Pro", "model_number": "MM-PRO-2026", "category": "智能售货机",
         "specifications": {"屏幕尺寸": "21.5寸", "功耗": "50W", "容量": "200件"}, "pricing": {"零售价": "$2999"}},
        {"competitor_name": "Micromart", "name": "Micromart Lite", "model_number": "MM-LITE-2026", "category": "小型售货机",
         "specifications": {"屏幕尺寸": "15.6寸", "功耗": "30W", "容量": "100件"}, "pricing": {"零售价": "$1499"}},
        {"competitor_name": "365", "name": "365 Smart Cabinet", "model_number": "365-SC-01", "category": "智能柜",
         "specifications": {"屏幕尺寸": "23.8寸", "功耗": "60W", "容量": "300件"}, "pricing": {"零售价": "€2799"}},
        {"competitor_name": "365", "name": "365 Kiosk", "model_number": "365-K-01", "category": "自助服务亭",
         "specifications": {"屏幕尺寸": "32寸", "功耗": "80W", "容量": "400件"}, "pricing": {"零售价": "€3999"}},
        {"competitor_name": "vendera", "name": "Vendera Max", "model_number": "VD-MAX-2026", "category": "标准售货机",
         "specifications": {"屏幕尺寸": "19寸", "功耗": "45W", "容量": "250件"}, "pricing": {"零售价": "A$2499"}},
        {"competitor_name": "sandstar", "name": "Sandstar Vision", "model_number": "SS-V-2026", "category": "视觉识别售货机",
         "specifications": {"屏幕尺寸": "27寸", "功耗": "70W", "容量": "350件"}, "pricing": {"零售价": "¥19999"}},
        {"competitor_name": "Qingo", "name": "Qingo Go", "model_number": "QG-GO-2026", "category": "移动支付售货机",
         "specifications": {"屏幕尺寸": "15.6寸", "功耗": "35W", "容量": "150件"}, "pricing": {"零售价": "SGD1499"}},
        {"competitor_name": "HAHA", "name": "HAHA Pro", "model_number": "HAHA-PRO-2026", "category": "专业智能售货机",
         "specifications": {"屏幕尺寸": "27寸", "功耗": "65W", "容量": "350件"}, "pricing": {"零售价": "$2699"}},
        {"competitor_name": "HAHA", "name": "HAHA Lite", "model_number": "HAHA-LITE-2026", "category": "轻量智能售货机",
         "specifications": {"屏幕尺寸": "19寸", "功耗": "40W", "容量": "180件"}, "pricing": {"零售价": "$1399"}},
        {"competitor_name": "SmartVend", "name": "SmartVend X1", "model_number": "SV-X1-2026", "category": "智能售货机",
         "specifications": {"屏幕尺寸": "21.5寸", "功耗": "55W", "容量": "220件"}, "pricing": {"零售价": "$2899"}},
    ]
    
    for prod_data in products_data:
        competitor = competitors.get(prod_data["competitor_name"])
        if competitor:
            existing = db.query(CompetitorProduct).filter(
                CompetitorProduct.competitor_id == competitor.id,
                CompetitorProduct.model_number == prod_data["model_number"]
            ).first()
            if not existing:
                product = CompetitorProduct(
                    competitor_id=competitor.id,
                    name=prod_data["name"],
                    model_number=prod_data["model_number"],
                    category=prod_data["category"],
                    specifications=prod_data["specifications"],
                    pricing=prod_data["pricing"],
                    product_url=f"https://example.com/{prod_data['model_number'].lower()}",
                    image_urls=["https://example.com/product1.jpg"],
                    created_at=datetime.now(),
                    updated_at=datetime.now()
                )
                db.add(product)
    db.commit()
    print(f"竞品产品数量: {db.query(CompetitorProduct).count()}")

    print("\n=== 初始化市场情报数据 ===")
    regions = ["北美", "欧洲", "亚太", "中东", "拉美"]
    for i, region in enumerate(regions):
        existing = db.query(MarketIntelligence).filter(MarketIntelligence.region == region).first()
        if not existing:
            intel = MarketIntelligence(
                region=region,
                title=f"{region}市场智能售货机行业分析报告",
                content=f"{region}智能售货机市场正在快速增长，预计未来5年复合年增长率将达到15%。主要驱动因素包括消费者对便捷购物体验的需求增加、移动支付技术的普及以及零售业数字化转型加速。",
                source_url=f"https://example.com/market-report-{region}",
                source_type="report",
                data_date=datetime.now() - timedelta(days=i*7)
            )
            db.add(intel)
    
    # 中国地区市场情报数据（6条）
    china_intelligence_data = [
        {
            "title": "中国智能售货机市场2025年度报告",
            "content": "中国智能售货机市场规模预计2025年达到500亿元人民币，同比增长25%。一线城市渗透率超过30%，二三线城市成为新增长点。主要玩家包括农夫山泉、友宝、HAHA等。",
            "source_type": "report",
            "source_url": "https://example.com/china-report-2025"
        },
        {
            "title": "中国移动支付推动智能零售发展",
            "content": "微信支付和支付宝的普及率达到95%以上，为智能售货机提供了完善的支付基础设施。刷脸支付技术正在快速推广，预计2025年覆盖率达到40%。",
            "source_type": "news",
            "source_url": "https://example.com/china-mobile-payment"
        },
        {
            "title": "中国新零售政策解读",
            "content": "商务部发布《关于促进新零售发展的指导意见》，支持智能售货机在社区、学校、医院等公共场所的布局。各地政府出台补贴政策，单台设备最高补贴5000元。",
            "source_type": "policy",
            "source_url": "https://example.com/china-policy-2025"
        },
        {
            "title": "友宝在中国市场的扩张策略",
            "content": "友宝宣布2025年计划新增10万台智能售货机，重点布局社区和写字楼。与多家地产商达成战略合作，租金成本降低20%。",
            "source_type": "competitor",
            "source_url": "https://example.com/ubox-expansion"
        },
        {
            "title": "中国智能售货机供应链分析",
            "content": "国内供应链日趋成熟，核心零部件国产化率达到80%。显示屏、制冷系统、支付模块等关键部件成本下降15%，提升了整体盈利能力。",
            "source_type": "news",
            "source_url": "https://example.com/china-supply-chain"
        },
        {
            "title": "中国消费者行为研究报告",
            "content": "调研显示，70%的中国消费者偏好使用智能售货机购买饮料和零食。年轻消费者（18-35岁）是主要用户群体，日均使用频次达到1.5次。",
            "source_type": "report",
            "source_url": "https://example.com/china-consumer-behavior"
        }
    ]
    
    for i, intel_data in enumerate(china_intelligence_data):
        existing = db.query(MarketIntelligence).filter(
            MarketIntelligence.region == "中国",
            MarketIntelligence.title == intel_data["title"]
        ).first()
        if not existing:
            intel = MarketIntelligence(
                region="中国",
                title=intel_data["title"],
                content=intel_data["content"],
                source_url=intel_data["source_url"],
                source_type=intel_data["source_type"],
                data_date=datetime.now() - timedelta(days=i*3)
            )
            db.add(intel)
    
    # 北美地区市场情报数据（5条）
    north_america_intelligence_data = [
        {
            "title": "北美智能零售市场趋势分析",
            "content": "北美智能售货机市场规模预计2025年达到80亿美元。无现金支付占比超过85%，AI驱动的库存管理系统成为标配。Amazon Go模式对传统零售产生深远影响。",
            "source_type": "report",
            "source_url": "https://example.com/na-market-trends"
        },
        {
            "title": "Micromart北美市场战略更新",
            "content": "Micromart宣布在北美新增5000个点位，重点布局大学校园和医疗机构。与Coca-Cola达成独家合作协议，产品线扩展到饮料以外。",
            "source_type": "competitor",
            "source_url": "https://example.com/micromart-na-strategy"
        },
        {
            "title": "北美消费者对智能售货机的接受度研究",
            "content": "调查显示，65%的北美消费者愿意尝试智能售货机购物。主要关注点是产品新鲜度和支付安全性。Z世代消费者接受度最高，达到85%。",
            "source_type": "report",
            "source_url": "https://example.com/na-consumer-acceptance"
        },
        {
            "title": "北美智能售货机监管政策变化",
            "content": "FDA更新自动售货设备食品安全指南，要求所有设备配备温度监控和远程报警系统。各州陆续出台无障碍设施要求，新设备需符合ADA标准。",
            "source_type": "policy",
            "source_url": "https://example.com/na-regulation-update"
        },
        {
            "title": "北美智能售货机技术创新报告",
            "content": "北美市场智能售货机技术创新活跃，AI视觉识别、动态定价、个性化推荐成为主流趋势。预计2025年AI功能渗透率将达到60%。",
            "source_type": "news",
            "source_url": "https://example.com/na-tech-innovation"
        }
    ]
    
    for i, intel_data in enumerate(north_america_intelligence_data):
        existing = db.query(MarketIntelligence).filter(
            MarketIntelligence.region == "北美",
            MarketIntelligence.title == intel_data["title"]
        ).first()
        if not existing:
            intel = MarketIntelligence(
                region="北美",
                title=intel_data["title"],
                content=intel_data["content"],
                source_url=intel_data["source_url"],
                source_type=intel_data["source_type"],
                data_date=datetime.now() - timedelta(days=i*4)
            )
            db.add(intel)
    
    # 欧洲地区市场情报数据（3条）
    europe_intelligence_data = [
        {
            "title": "欧洲智能零售市场发展报告",
            "content": "欧洲智能售货机市场预计2025年达到60亿欧元。西欧市场成熟度高，东欧市场增长潜力大。环保法规推动设备向节能方向发展，碳排放成为重要考量因素。",
            "source_type": "report",
            "source_url": "https://example.com/eu-market-report"
        },
        {
            "title": "365 Retail Markets欧洲扩张计划",
            "content": "365宣布在欧洲新增3000个点位，重点布局德国、法国和英国。与当地支付服务商合作，支持SEPA和本地银行卡支付。产品本地化率达到70%。",
            "source_type": "competitor",
            "source_url": "https://example.com/365-eu-expansion"
        },
        {
            "title": "欧盟GDPR对智能售货机的影响分析",
            "content": "GDPR合规要求智能售货机运营商加强用户数据保护。人脸识别功能需获得用户明确同意，数据存储期限受到严格限制。合规成本增加约15%。",
            "source_type": "policy",
            "source_url": "https://example.com/eu-gdpr-impact"
        }
    ]
    
    for i, intel_data in enumerate(europe_intelligence_data):
        existing = db.query(MarketIntelligence).filter(
            MarketIntelligence.region == "欧洲",
            MarketIntelligence.title == intel_data["title"]
        ).first()
        if not existing:
            intel = MarketIntelligence(
                region="欧洲",
                title=intel_data["title"],
                content=intel_data["content"],
                source_url=intel_data["source_url"],
                source_type=intel_data["source_type"],
                data_date=datetime.now() - timedelta(days=i*5)
            )
            db.add(intel)
    
    db.commit()
    print(f"市场情报数量: {db.query(MarketIntelligence).count()}")

    print("\n=== 初始化舆情数据 ===")
    sentiments_data = [
        {"platform": "Twitter", "content": "HAHA智能售货机的AI识别功能太棒了！购物体验非常流畅。", "author": "tech_enthusiast", "sentiment": 0.8},
        {"platform": "LinkedIn", "content": "智能售货机行业竞争激烈，HAHA需要加强本地化服务。", "author": "market_analyst", "sentiment": 0.0},
        {"platform": "Reddit", "content": "对比了几家智能售货机，HAHA的性价比最高，推荐！", "author": "retail_buyer", "sentiment": 0.9},
        {"platform": "Twitter", "content": "Micromart的新产品发布，技术规格看起来很有竞争力。", "author": "industry_watcher", "sentiment": 0.1},
        {"platform": "Facebook", "content": "365在欧洲市场的服务响应速度需要改进。", "author": "business_owner", "sentiment": -0.5},
        {"platform": "LinkedIn", "content": "智能零售行业正在经历数字化转型，HAHA处于有利位置。", "author": "investor_2024", "sentiment": 0.7},
        {"platform": "Reddit", "content": "sandstar的AI视觉技术确实领先，但价格偏高。", "author": "tech_reviewer", "sentiment": 0.2},
        {"platform": "Twitter", "content": "Qingo在东南亚市场的本地化做得很好，值得学习。", "author": "global_marketer", "sentiment": 0.6},
    ]
    
    for i, sent_data in enumerate(sentiments_data):
        existing = db.query(SentimentData).filter(
            SentimentData.platform == sent_data["platform"],
            SentimentData.content == sent_data["content"]
        ).first()
        if not existing:
            sentiment = SentimentData(
                platform=sent_data["platform"],
                region="全球",
                content=sent_data["content"],
                author=sent_data["author"],
                post_url=f"https://example.com/post/{i}",
                post_date=datetime.now() - timedelta(days=i),
                engagement_score=100.0 + i*10
            )
            db.add(sentiment)
            db.flush()
            
            analysis = SentimentAnalysis(
                sentiment_data_id=sentiment.id,
                aspect_scores={"产品": 0.8, "服务": 0.7, "价格": 0.6},
                overall_sentiment=sent_data["sentiment"],
                mentioned_brands=["HAHA", "Micromart", "365"],
                mentioned_products=["智能售货机", "AI技术"]
            )
            db.add(analysis)
    db.commit()
    print(f"舆情数据数量: {db.query(SentimentData).count()}")
    print(f"情感分析数量: {db.query(SentimentAnalysis).count()}")

    print("\n=== 初始化销售对垒卡片 ===")
    admin_user = db.query(User).filter(User.username == "admin").first()
    battle_cards_data = [
        {"title": "HAHA vs Micromart - 北美市场", "target_competitor": "Micromart", "target_region": "北美",
         "haha_product": "HAHA Pro",
         "haha_advantages": ["价格优势15%", "AI功能更全面", "本地化服务更好"],
         "competitor_advantages": ["品牌知名度高", "市场份额领先"],
         "advantage_scripts": ["强调性价比优势", "突出AI技术创新"],
         "weakness_responses": ["针对价格质疑提供分期方案", "强调长期运营成本优势"]},
        {"title": "HAHA vs 365 - 欧洲市场", "target_competitor": "365", "target_region": "欧洲",
         "haha_product": "HAHA Pro",
         "haha_advantages": ["AI识别准确率更高", "移动支付集成更完善", "部署周期更短"],
         "competitor_advantages": ["欧洲市场经验丰富", "本地化服务网络"],
         "advantage_scripts": ["突出技术创新优势", "强调快速部署能力"],
         "weakness_responses": ["提供本地化支持承诺", "展示成功案例"]},
        {"title": "HAHA vs sandstar - 日韩市场", "target_competitor": "sandstar", "target_region": "日韩",
         "haha_product": "HAHA Pro",
         "haha_advantages": ["价格更具竞争力", "全球服务网络", "产品线更丰富"],
         "competitor_advantages": ["AI技术领先", "产品设计精美"],
         "advantage_scripts": ["强调综合性价比", "展示全球服务能力"],
         "weakness_responses": ["提供定制化方案", "承诺技术持续升级"]},
    ]
    
    for bc_data in battle_cards_data:
        existing = db.query(BattleCard).filter(BattleCard.title == bc_data["title"]).first()
        if not existing:
            battle_card = BattleCard(
                title=bc_data["title"],
                target_competitor=bc_data["target_competitor"],
                target_region=bc_data["target_region"],
                haha_product=bc_data["haha_product"],
                haha_advantages=bc_data["haha_advantages"],
                competitor_advantages=bc_data["competitor_advantages"],
                advantage_scripts=bc_data["advantage_scripts"],
                weakness_responses=bc_data["weakness_responses"],
                created_by=admin_user.id if admin_user else None
            )
            db.add(battle_card)
    db.commit()
    print(f"销售对垒卡片数量: {db.query(BattleCard).count()}")

    print("\n=== 初始化知识库文档 ===")
    if admin_user:
        docs_data = [
            {"title": "2025年全球智能售货机市场分析报告", "file_type": "pdf", "category": "market_report",
             "content": "全球智能售货机市场规模预计在2025年达到150亿美元，年复合增长率12%。主要增长驱动因素包括消费者行为变化、技术进步和零售业数字化转型。"},
            {"title": "HAHA产品技术白皮书", "file_type": "pdf", "category": "product_docs",
             "content": "HAHA智能售货机采用最先进的AI视觉识别技术，识别准确率达到99.5%。支持多种支付方式，包括移动支付、信用卡和生物识别。"},
            {"title": "竞品对比分析手册", "file_type": "docx", "category": "competitive_analysis",
             "content": "详细对比HAHA与主要竞品的技术规格、价格策略、服务能力等关键指标，帮助销售团队快速定位竞争优势。"},
        ]
        
        for doc_data in docs_data:
            existing = db.query(KnowledgeDocument).filter(KnowledgeDocument.title == doc_data["title"]).first()
            if not existing:
                doc = KnowledgeDocument(
                    title=doc_data["title"],
                    file_path=f"/docs/{doc_data['title'].replace(' ', '_')}.{doc_data['file_type']}",
                    file_type=doc_data["file_type"],
                    file_size=1024000,
                    source="internal",
                    category=doc_data["category"],
                    uploaded_by=admin_user.id
                )
                db.add(doc)
                db.flush()
                
                chunk = KnowledgeChunk(
                    document_id=doc.id,
                    content=doc_data["content"],
                    chunk_index=0
                )
                db.add(chunk)
    db.commit()
    print(f"知识文档数量: {db.query(KnowledgeDocument).count()}")
    print(f"知识分块数量: {db.query(KnowledgeChunk).count()}")

    print("\n=== 初始化爬虫任务 ===")
    tasks_data = [
        {"task_name": "Micromart官网爬取", "task_type": "competitor", "target_url": "https://micromart.com", "target_platform": "website", "target_region": "北美"},
        {"task_name": "365产品页面爬取", "task_type": "competitor", "target_url": "https://365retail.com/products", "target_platform": "website", "target_region": "欧洲"},
        {"task_name": "Twitter舆情监控", "task_type": "sentiment", "target_url": "https://twitter.com/search?q=smart+vending", "target_platform": "twitter", "target_region": "全球"},
        {"task_name": "LinkedIn行业动态", "task_type": "sentiment", "target_url": "https://linkedin.com/news", "target_platform": "linkedin", "target_region": "全球"},
        {"task_name": "Reddit讨论监控", "task_type": "sentiment", "target_url": "https://reddit.com/r/vending", "target_platform": "reddit", "target_region": "北美"},
    ]
    
    for task_data in tasks_data:
        existing = db.query(CrawlerTask).filter(CrawlerTask.task_name == task_data["task_name"]).first()
        if not existing:
            task = CrawlerTask(
                task_name=task_data["task_name"],
                task_type=task_data["task_type"],
                target_url=task_data["target_url"],
                target_platform=task_data["target_platform"],
                target_region=task_data["target_region"],
                status="active",
                schedule_type="daily",
                cron_expression="0 8 * * *",
                next_run_at=datetime.now() + timedelta(hours=24)
            )
            db.add(task)
    db.commit()
    print(f"爬虫任务数量: {db.query(CrawlerTask).count()}")

    print("\n=== 数据初始化完成 ===")
    print(f"用户数量: {db.query(User).count()}")
    print(f"竞品数量: {db.query(Competitor).count()}")
    print(f"竞品产品数量: {db.query(CompetitorProduct).count()}")
    print(f"市场情报数量: {db.query(MarketIntelligence).count()}")
    print(f"舆情数据数量: {db.query(SentimentData).count()}")
    print(f"情感分析数量: {db.query(SentimentAnalysis).count()}")
    print(f"销售对垒卡片数量: {db.query(BattleCard).count()}")
    print(f"知识文档数量: {db.query(KnowledgeDocument).count()}")
    print(f"知识分块数量: {db.query(KnowledgeChunk).count()}")
    print(f"爬虫任务数量: {db.query(CrawlerTask).count()}")

except Exception as e:
    print(f"初始化失败: {e}")
    import traceback
    traceback.print_exc()
    db.rollback()
finally:
    db.close()

print("\n演示数据初始化完成！")
