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
        
        # 数据一致性验证
        validation_result = self._validate_data_consistency(data)
        if not validation_result["is_valid"]:
            logger.warning(f"Data consistency issues detected: {validation_result['issues']}")
            return {
                "error": "数据一致性验证失败",
                "issues": validation_result["issues"],
                "confidence": 0.0,
                "requires_user_review": True
            }
        
        # 构建提示词
        if custom_prompt:
            prompt = custom_prompt
        else:
            prompt = self._build_market_analysis_prompt(data)
        
        # 调用AI模型
        response = await self._call_model(model, prompt)
        
        # 解析结果
        analysis_result = self._parse_market_analysis(response)
        
        # 添加置信度评分和验证信息
        analysis_result["confidence"] = self._calculate_confidence(data, analysis_result)
        analysis_result["data_sources"] = {
            "industry_news_count": len(data.get("industry_news", [])),
            "policy_changes_count": len(data.get("policy_changes", [])),
            "competitor_moves_count": len(data.get("competitor_moves", []))
        }
        analysis_result["validation"] = validation_result
        
        return analysis_result
    
    async def generate_battle_card(
        self,
        competitor_data: Dict[str, Any],
        haha_data: Dict[str, Any],
        model: str = "gpt-4o"
    ) -> Dict[str, Any]:
        """生成销售对垒策略"""
        
        prompt = self._build_battle_card_prompt(competitor_data, haha_data)
        
        response = await self._call_model(model, prompt)
        
        battle_card = self._parse_battle_card(response)
        
        # 添加内容质量验证
        quality_score = self._validate_battle_card_quality(battle_card, competitor_data, haha_data)
        battle_card["quality_score"] = quality_score
        battle_card["quality_issues"] = self._get_quality_issues(battle_card, quality_score)
        
        return battle_card
    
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
    
    def _validate_data_consistency(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        验证数据一致性，检测潜在的冲突或矛盾
        
        Returns:
            {
                "is_valid": bool,
                "issues": List[str],
                "warnings": List[str]
            }
        """
        issues = []
        warnings = []
        
        # 检查数据完整性
        industry_news = data.get("industry_news", [])
        policy_changes = data.get("policy_changes", [])
        competitor_moves = data.get("competitor_moves", [])
        
        total_data_points = len(industry_news) + len(policy_changes) + len(competitor_moves)
        
        if total_data_points == 0:
            issues.append("没有可用的市场数据进行分析")
        
        if total_data_points < 3:
            warnings.append("数据量较少，分析结果可能不够准确")
        
        # 检查数据时效性
        region = data.get("region", "")
        if not region:
            warnings.append("未指定地区，分析结果可能不够精确")
        
        # 检查数据冲突（简化版）
        # 实际项目中可以实现更复杂的冲突检测逻辑
        if len(industry_news) > 0 and len(competitor_moves) > 0:
            # 检查是否有明显矛盾的信息
            pass
        
        return {
            "is_valid": len(issues) == 0,
            "issues": issues,
            "warnings": warnings,
            "data_quality_score": self._calculate_data_quality_score(total_data_points, len(warnings))
        }
    
    def _calculate_data_quality_score(self, total_data_points: int, warning_count: int) -> float:
        """计算数据质量评分 (0-1)"""
        if total_data_points == 0:
            return 0.0
        
        # 基础分数基于数据量
        base_score = min(total_data_points / 10.0, 1.0)
        
        # 根据警告数量扣分
        penalty = min(warning_count * 0.1, 0.5)
        
        return max(0.0, base_score - penalty)
    
    def _calculate_confidence(self, data: Dict[str, Any], analysis_result: Dict[str, Any]) -> float:
        """
        计算分析结果的置信度评分 (0-1)
        
        基于以下因素：
        1. 数据质量评分
        2. 分析结果的完整性
        3. 数据源的数量
        """
        data_quality = analysis_result.get("validation", {}).get("data_quality_score", 0.5)
        
        # 检查分析结果的完整性
        required_fields = [
            "trend_analysis", "action_recommendations", "risk_assessment", 
            "opportunities", "findings"
        ]
        completeness = sum(1 for field in required_fields if analysis_result.get(field)) / len(required_fields)
        
        # 数据源数量评分
        data_sources = analysis_result.get("data_sources", {})
        source_count = sum(data_sources.values())
        source_score = min(source_count / 5.0, 1.0)
        
        # 综合计算置信度
        confidence = (data_quality * 0.4) + (completeness * 0.3) + (source_score * 0.3)
        
        return round(confidence, 2)
    
    def _validate_battle_card_quality(
        self, 
        battle_card: Dict[str, Any], 
        competitor_data: Dict[str, Any],
        haha_data: Dict[str, Any]
    ) -> float:
        """
        验证Battle Card内容质量 (0-1)
        
        评估维度：
        1. 话术自然度 - 避免AI味、重复模式
        2. 内容相关性 - 是否基于输入数据
        3. 实用性 - 话术是否可执行
        4. 完整性 - 是否包含所有必需字段
        """
        quality_score = 1.0
        issues = []
        
        # 检查完整性
        required_fields = [
            "haha_advantages", "haha_disadvantages",
            "competitor_advantages", "competitor_disadvantages",
            "advantage_scripts", "weakness_responses"
        ]
        
        missing_fields = [f for f in required_fields if not battle_card.get(f)]
        if missing_fields:
            quality_score -= 0.3 * len(missing_fields)
            issues.append(f"缺少必需字段: {', '.join(missing_fields)}")
        
        # 检查话术自然度
        advantage_scripts = battle_card.get("advantage_scripts", {})
        weakness_responses = battle_card.get("weakness_responses", {})
        
        all_scripts = list(advantage_scripts.values()) + list(weakness_responses.values())
        
        # 检测AI味
        ai_smell_patterns = [
            "作为一个", "作为", "值得注意的是", "需要注意的是",
            "总的来说", "综上所述", "因此", "所以",
            "首先", "其次", "最后", "此外"
        ]
        
        for script in all_scripts:
            if isinstance(script, str):
                # 检查机械性重复
                words = script.split()
                if len(set(words)) < len(words) * 0.7:
                    quality_score -= 0.1
                    issues.append("话术存在重复模式")
                
                # 检查AI味
                for pattern in ai_smell_patterns:
                    if pattern in script:
                        quality_score -= 0.05
                        issues.append(f"话术包含AI化表达: '{pattern}'")
                        break
        
        # 检查内容相关性
        haha_name = haha_data.get("name", "HAHA")
        competitor_name = competitor_data.get("name", "竞品")
        
        for script in all_scripts:
            if isinstance(script, str):
                # 检查是否提及品牌名称
                if haha_name not in script and competitor_name not in script:
                    quality_score -= 0.1
                    issues.append("话术未提及品牌名称，可能不够具体")
        
        # 检查实用性
        for script in all_scripts:
            if isinstance(script, str):
                # 检查话术长度 - 太短可能不够详细
                if len(script) < 20:
                    quality_score -= 0.05
                    issues.append("话术过短，可能不够详细")
                
                # 检查话术长度 - 太长可能不够简洁
                if len(script) > 200:
                    quality_score -= 0.05
                    issues.append("话术过长，可能不够简洁")
        
        return max(0.0, quality_score)
    
    def _get_quality_issues(self, battle_card: Dict[str, Any], quality_score: float) -> List[str]:
        """获取质量问题描述"""
        issues = []
        
        if quality_score < 0.6:
            issues.append("整体质量较低，需要人工审核")
        elif quality_score < 0.8:
            issues.append("质量一般，建议人工优化")
        
        # 检查具体问题
        advantage_scripts = battle_card.get("advantage_scripts", {})
        
        for scenario, script in advantage_scripts.items():
            if isinstance(script, str):
                # 检查是否过于通用
                generic_phrases = [
                    "我们的产品很好", "我们提供优质服务",
                    "我们的优势明显", "我们值得信赖"
                ]
                if any(phrase in script for phrase in generic_phrases):
                    issues.append(f"场景'{scenario}'的话术过于通用")
        
        return issues
