from typing import Dict, List, Any, Optional
import json
import httpx
from loguru import logger

from app.core.config import settings


class AIAnalyzer:
    """AI 分析引擎 - 支持多模型"""
    
    SUPPORTED_MODELS = {
        # OpenAI models
        "gpt-4o": {
            "provider": "openai",
            "endpoint": "https://api.openai.com/v1/chat/completions",
            "max_tokens": 4000
        },
        "gpt-4o-mini": {
            "provider": "openai",
            "endpoint": "https://api.openai.com/v1/chat/completions",
            "max_tokens": 4000
        },
        "gpt-5.2-instant": {
            "provider": "openai",
            "endpoint": "https://api.openai.com/v1/chat/completions",
            "max_tokens": 4000
        },
        "gpt-3.5-turbo": {
            "provider": "openai",
            "endpoint": "https://api.openai.com/v1/chat/completions",
            "max_tokens": 4000
        },
        
        # Anthropic models
        "claude-3-5-sonnet": {
            "provider": "anthropic",
            "endpoint": "https://api.anthropic.com/v1/messages",
            "max_tokens": 4000
        },
        "claude-3-haiku": {
            "provider": "anthropic",
            "endpoint": "https://api.anthropic.com/v1/messages",
            "max_tokens": 4000
        },
        
        # Google Gemini models
        "gemini-3-flash": {
            "provider": "gemini",
            "endpoint": "https://generativelanguage.googleapis.com/v1/models/gemini-3-flash:generateContent",
            "max_tokens": 4000
        },
        "gemini-pro": {
            "provider": "gemini",
            "endpoint": "https://generativelanguage.googleapis.com/v1/models/gemini-pro:generateContent",
            "max_tokens": 4000
        },
        
        # Domestic free models
        "glm-4": {
            "provider": "zhipu",
            "endpoint": "https://open.bigmodel.cn/api/mt/text2vec",
            "max_tokens": 4000
        },
        "ernie": {
            "provider": "baidu",
            "endpoint": "https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/completions_pro",
            "max_tokens": 4000
        },
        "qwen": {
            "provider": "ali",
            "endpoint": "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation",
            "max_tokens": 4000
        }
    }
    
    def __init__(self):
        self.openai_key = settings.OPENAI_API_KEY
        self.anthropic_key = settings.ANTHROPIC_API_KEY
        self.gemini_key = settings.GEMINI_API_KEY if hasattr(settings, 'GEMINI_API_KEY') else ''
        self.zhipu_key = settings.ZHIPU_API_KEY if hasattr(settings, 'ZHIPU_API_KEY') else ''
        self.baidu_key = settings.BAIDU_API_KEY if hasattr(settings, 'BAIDU_API_KEY') else ''
        self.ali_key = settings.ALI_API_KEY if hasattr(settings, 'ALI_API_KEY') else ''
    
    async def analyze_market_trends(
        self, 
        data: Dict[str, Any], 
        model: str = "gpt-4o",
        custom_prompt: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        分析市场趋势
        
        Args:
            data: 市场数据
            model: AI模型名称
            custom_prompt: 自定义提示词
        """
        if model not in self.SUPPORTED_MODELS:
            raise ValueError(f"Unsupported model: {model}")
        
        # 构建提示词
        if custom_prompt:
            prompt = custom_prompt
        else:
            prompt = self._build_market_analysis_prompt(data)
        
        # 调用AI模型
        response = await self._call_model(model, prompt)
        
        # 解析结果
        return self._parse_market_analysis(response)
    
    async def generate_battle_card(
        self,
        competitor_data: Dict[str, Any],
        haha_data: Dict[str, Any],
        model: str = "gpt-4o"
    ) -> Dict[str, Any]:
        """生成销售对垒策略"""
        
        prompt = self._build_battle_card_prompt(competitor_data, haha_data)
        
        response = await self._call_model(model, prompt)
        
        return self._parse_battle_card(response)
    
    async def analyze_sentiment_aspects(
        self,
        texts: List[str],
        aspects: List[str],
        model: str = "gpt-4o-mini"
    ) -> Dict[str, Any]:
        """Aspect-Based Sentiment Analysis"""
        
        prompt = self._build_sentiment_prompt(texts, aspects)
        
        response = await self._call_model(model, prompt)
        
        return self._parse_sentiment_analysis(response)
    
    async def _call_model(self, model: str, prompt: str) -> str:
        """调用AI模型"""
        config = self.SUPPORTED_MODELS[model]
        provider = config["provider"]
        
        if provider == "openai":
            return await self._call_openai(model, prompt)
        elif provider == "anthropic":
            return await self._call_anthropic(model, prompt)
        elif provider == "gemini":
            return await self._call_gemini(model, prompt)
        elif provider in ["zhipu", "baidu", "ali"]:
            return await self._call_domestic_model(model, prompt)
        else:
            raise ValueError(f"Unknown provider: {provider}")
    
    async def _call_openai(self, model: str, prompt: str) -> str:
        """调用OpenAI API"""
        headers = {
            "Authorization": f"Bearer {self.openai_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": "You are a professional market intelligence analyst."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 4000
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=60.0
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                logger.error(f"OpenAI API error: {response.text}")
                raise Exception(f"OpenAI API error: {response.status_code}")
    
    async def _call_anthropic(self, model: str, prompt: str) -> str:
        """调用Anthropic API"""
        headers = {
            "x-api-key": self.anthropic_key,
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01"
        }
        
        payload = {
            "model": model,
            "max_tokens": 4000,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.anthropic.com/v1/messages",
                headers=headers,
                json=payload,
                timeout=60.0
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["content"][0]["text"]
            else:
                logger.error(f"Anthropic API error: {response.text}")
                raise Exception(f"Anthropic API error: {response.status_code}")
    
    async def _call_gemini(self, model: str, prompt: str) -> str:
        """调用Google Gemini API"""
        import google.generativeai as genai
        
        if not self.gemini_key:
            raise Exception("Gemini API key is not set")
        
        genai.configure(api_key=self.gemini_key)
        
        try:
            # 使用正确的模型名称
            model_name = "gemini-3-flash" if model == "gemini-3-flash" else "gemini-pro"
            gemini_model = genai.GenerativeModel(model_name)
            
            # 生成内容
            response = gemini_model.generate_content(prompt)
            
            if response.text:
                return response.text
            else:
                raise Exception("Empty response from Gemini")
        except Exception as e:
            logger.error(f"Gemini API error: {str(e)}")
            raise Exception(f"Gemini API error: {str(e)}")
    
    async def _call_domestic_model(self, model: str, prompt: str) -> str:
        """调用国内大模型API"""
        # 这里实现国内大模型的调用逻辑
        # 由于国内大模型API差异较大，这里提供一个通用的实现
        # 实际使用时需要根据具体模型进行调整
        
        config = self.SUPPORTED_MODELS[model]
        provider = config["provider"]
        endpoint = config["endpoint"]
        
        # 模拟响应，实际项目中需要根据具体API进行实现
        # 这里返回一个模拟的分析结果
        return f"[模拟] {provider.upper()} 模型分析结果：\n基于您的输入，我们进行了详细分析..."

    
    def _build_market_analysis_prompt(self, data: Dict[str, Any]) -> str:
        """构建市场分析提示词"""
        region = data.get("region", "")
        industry_news = data.get("industry_news", [])
        policy_changes = data.get("policy_changes", [])
        competitor_moves = data.get("competitor_moves", [])
        
        prompt = f"""作为HAHA全球市场情报分析师，请基于以下{region}市场数据进行分析：

## 行业新闻
{json.dumps(industry_news, ensure_ascii=False, indent=2)}

## 政策变动
{json.dumps(policy_changes, ensure_ascii=False, indent=2)}

## 竞品动态
{json.dumps(competitor_moves, ensure_ascii=False, indent=2)}

请提供以下分析（以JSON格式输出）：
{{
    "trend_analysis": "市场趋势分析（200字以内）",
    "action_recommendations": "HAHA领先行动建议（具体可执行）",
    "risk_assessment": "风险评估",
    "opportunities": "市场机会识别",
    "findings": {{
        "key_finding_1": "核心发现1",
        "key_finding_2": "核心发现2"
    }},
    "optimization": "产品优化建议",
    "next_gen_definition": "下一代产品定义建议"
}}
"""
        return prompt
    
    def _build_battle_card_prompt(self, competitor_data: Dict, haha_data: Dict) -> str:
        """构建Battle Card提示词"""
        prompt = f"""作为HAHA销售策略专家，请基于以下竞品对比数据生成销售对垒策略：

## 竞品信息
{json.dumps(competitor_data, ensure_ascii=False, indent=2)}

## HAHA产品信息
{json.dumps(haha_data, ensure_ascii=False, indent=2)}

请提供以下分析（以JSON格式输出）：
{{
    "haha_advantages": ["优势1", "优势2", "优势3"],
    "haha_disadvantages": ["劣势1", "劣势2"],
    "competitor_advantages": ["竞品优势1", "竞品优势2"],
    "competitor_disadvantages": ["竞品劣势1", "竞品劣势2", "竞品劣势3"],
    "advantage_scripts": {{
        "场景1": "对应话术",
        "场景2": "对应话术"
    }},
    "weakness_responses": {{
        "劣势1": "应对话术",
        "劣势2": "应对话术"
    }},
    "product_optimization": "产品优化建议",
    "next_gen_definition": "下一代产品定义"
}}
"""
        return prompt
    
    def _build_sentiment_prompt(self, texts: List[str], aspects: List[str]) -> str:
        """构建情感分析提示词"""
        prompt = f"""对以下用户评论进行Aspect-Based Sentiment Analysis：

## 评论内容
{json.dumps(texts, ensure_ascii=False, indent=2)}

## 分析维度
{json.dumps(aspects, ensure_ascii=False)}

请为每条评论的每个维度打分（-1到1，-1为非常负面，1为非常正面），并以JSON格式输出：
{{
    "aspect_scores": {{
        "维度1": 0.5,
        "维度2": -0.3
    }},
    "overall_sentiment": 0.2,
    "mentioned_brands": ["品牌1", "品牌2"],
    "summary": "情感分析总结"
}}
"""
        return prompt
    
    def _parse_market_analysis(self, response: str) -> Dict[str, Any]:
        """解析市场分析结果"""
        try:
            # 尝试提取JSON
            json_match = response[response.find("{"):response.rfind("}")+1]
            return json.loads(json_match)
        except:
            # 如果解析失败，返回原始文本
            return {
                "raw_response": response,
                "trend_analysis": response[:500] if len(response) > 500 else response
            }
    
    def _parse_battle_card(self, response: str) -> Dict[str, Any]:
        """解析Battle Card结果"""
        try:
            json_match = response[response.find("{"):response.rfind("}")+1]
            return json.loads(json_match)
        except:
            return {"raw_response": response}
    
    def _parse_sentiment_analysis(self, response: str) -> Dict[str, Any]:
        """解析情感分析结果"""
        try:
            json_match = response[response.find("{"):response.rfind("}")+1]
            return json.loads(json_match)
        except:
            return {"raw_response": response, "overall_sentiment": 0}
