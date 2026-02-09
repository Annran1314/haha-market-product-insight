# HAHA 全球市场竞品情报系统

> 从情报感知到战略决策的闭环引擎

## 系统概述

HAHA 全球市场竞品情报系统是一个企业级竞争情报平台，通过自动化数据采集与 AI 深度分析，输出市场趋势、产品优化建议及销售对垒策略，助力 HAHA 全球领先。

## 核心架构 ("1+3"架构)

### 1 个数据中台
- 全球爬虫引擎
- 舆情接入（API/网页）
- 内部文档向量化处理

### 3 个核心能力引擎
1. **AI 分析引擎** - 报告生成、情感提炼、趋势预测
2. **动态对比引擎** - 竞品/产品多维度结构化参数对比
3. **知识问答引擎 (RAG)** - 基于本地大模型的检索增强生成

## 功能模块

### 1. 市场洞察模块 (Market Intelligence)
- 覆盖7大市场：中国、北美、欧洲、澳新、日韩、东南亚、中东
- 支持多模型选择：
  - **国际主流模型**：GPT-5.2 Instant、GPT-4o、GPT-4o Mini、Gemini 3 Flash、Gemini Pro、Claude 3.5 Sonnet、Claude 3 Haiku
  - **国内免费大模型**：智谱AI GLM-4、百度文心一言ERNIE、阿里通义千问Qwen
- 自定义 Prompt 输出报告
- 核心产出：市场趋势分析及 "HAHA 领先行动建议"
- 模型配置：在系统设置页面可配置默认模型和API密钥

### 2. 舆情分析模块 (Public Sentiment)
- 海外渠道：Google News, Instagram, Facebook, TikTok
- 国内渠道：小红书、抖音、知乎、行业论坛
- Aspect-Based Sentiment 分析
- 维度：稳定性、外观、维护便利性等

### 3. 竞品管理与监测 (Competitor Management)
- 重点监控：HAHA, Micromart, 365, vendera, sandstar, Qingo, TCN, Grabotech, Hiron
- 自动爬取官网 News、产品详情、定价页面
- 变更追踪：自动高亮参数变更
- 可视化：SWOT 动态象限图、声量雷达图

### 4. 产品对比与销售赋能 (Battle Cards)
- 非结构化参数转结构化数据
- 优劣势分析
- 销售对垒策略：优势话术、弱势应对
- 产品优化建议及下一代产品定义

### 5. AI 本地大脑 (RAG & Settings)
- 私有知识库：PDF、Word、网页导入
- 快速问答：自然语言查询历史项目
- 系统设置：外部模型 API 及本地模型训练
- 模型配置：多模型选择和默认模型设置

### 6. 登录认证系统
- **登录页面**：提供用户名/密码登录界面
- **认证机制**：基于JWT令牌的认证系统
- **权限控制**：基于角色的权限管理（admin、editor、user）
- **演示账号**：
  - 用户名：admin
  - 密码：admin123
- **登录状态**：自动保存登录状态，支持退出登录
- **访问控制**：未登录用户自动重定向到登录页面

## 技术栈

### 后端
- **框架**: FastAPI (Python)
- **数据库**: PostgreSQL (推荐) / SQLite (开发)
- **缓存**: Redis
- **任务队列**: Celery
- **AI/ML**: LangChain, OpenAI, Anthropic, Google Generative AI
- **向量数据库**: ChromaDB
- **数据库迁移**: Alembic
- **认证**: JWT

### 前端
- **框架**: Vue 3 + TypeScript
- **UI 组件**: Element Plus
- **状态管理**: Pinia
- **图表**: ECharts
- **构建工具**: Vite

## 快速开始

### 环境要求
- Python 3.11+
- Node.js 20+
- PostgreSQL 15+ (推荐，用于生产环境)
- SQLite (内置，用于开发环境)
- Redis 7+

### 安装步骤

1. 克隆仓库
```bash
git clone <repository-url>
cd haha-intelligence-system
```

2. 配置后端环境
```bash
cd backend
cp .env.example .env
# 编辑 .env 文件，配置数据库和 API 密钥
pip install -r requirements.txt
```

3. 配置前端环境
```bash
cd frontend
npm install
```

4. 启动服务
```bash
# 启动后端 (在 backend 目录)
uvicorn app.main:app --reload

# 启动前端 (在 frontend 目录)
npm run dev
```

### Docker 部署
```bash
docker-compose up -d
```

## API 文档

启动服务后访问：http://localhost:8000/docs

## 项目结构

```
haha-intelligence-system/
├── backend/
│   ├── app/
│   │   ├── api/v1/endpoints/    # API 路由
│   │   ├── core/                # 核心配置
│   │   ├── models/              # 数据库模型
│   │   ├── schemas/             # Pydantic 模型
│   │   └── services/            # 业务逻辑
│   │       ├── ai/              # AI 服务
│   │       └── crawler/         # 爬虫服务
│   ├── alembic/                 # 数据库迁移工具
│   ├── .env.example             # 环境变量示例
│   ├── DATABASE.md              # 数据库配置文档
│   ├── Dockerfile               # Docker 构建文件
│   ├── alembic.ini              # Alembic 配置文件
│   └── requirements.txt         # Python 依赖
├── frontend/
│   ├── src/
│   │   ├── api/                 # API 接口
│   │   ├── components/          # 公共组件
│   │   ├── layouts/             # 布局组件
│   │   ├── router/              # 路由配置
│   │   ├── stores/              # Pinia 状态管理
│   │   ├── styles/              # 样式文件
│   │   ├── views/               # 页面组件
│   │   ├── App.vue              # 根组件
│   │   └── main.ts              # 入口文件
│   ├── Dockerfile               # Docker 构建文件
│   ├── index.html               # HTML 模板
│   ├── package.json             # npm 依赖
│   ├── tsconfig.json            # TypeScript 配置
│   └── vite.config.ts           # Vite 配置
├── .gitignore                   # Git 忽略文件
├── README.md                    # 项目文档
└── docker-compose.yml           # Docker Compose 配置
```

## 数据采集频率

| 数据源 | 频率 |
|--------|------|
| 竞品官网 | 24h/次 |
| 社交舆情 | 1h/次 |
| 新闻资讯 | 6h/次 |

## 安全要求

- 本地大模型数据物理隔离
- API 密钥环境变量管理
- 核心商业机密不外泄

## 核心输出对象示例

```json
{
  "Target": "North America - Micromart",
  "Findings": "Competitor used low-price strategy to grab 15% market share.",
  "Optimization": "Develop a Lite version for micro-scenes.",
  "NextGen_Definition": "Introduce AI vision recognition restock technology."
}
```

## 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 许可证

[MIT](LICENSE)

## 联系方式

- 项目维护者: HAHA 技术团队
- 邮箱: tech@haha.com
