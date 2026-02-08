from typing import Dict, List, Any, Optional
import re
from collections import defaultdict
from loguru import logger

from app.services.ai.analyzer import AIAnalyzer


class SentimentAnalyzer:
    """情感分析引擎 - Aspect-Based Sentiment Analysis"""
    
    # 预定义的分析维度
    DEFAULT_ASPECTS = {
        "zh": ["稳定性", "外观", "维护便利性", "价格", "功能", "售后服务", "支付体验"],
        "en": ["stability", "appearance", "maintenance", "price", "features", "service", "payment"]
    }
    
    # 情感词典 (简化版)
    SENTIMENT_WORDS = {
        "positive": [
            "好", "不错", "满意", "喜欢", "推荐", "优秀", "棒", "完美", "方便", "快捷",
            "good", "great", "excellent", "amazing", "perfect", "love", "best", "awesome"
        ],
        "negative": [
            "差", "不好", "失望", "问题", "故障", "麻烦", "慢", "贵", "糟糕", "难用",
            "bad", "terrible", "awful", "disappointing", "poor", "worst", "hate", "slow"
        ]
    }
    
    def __init__(self):
        self.ai_analyzer = AIAnalyzer()
    
    async def analyze(
        self, 
        texts: List[str], 
        aspects: Optional[List[str]] = None,
        language: str = "zh",
        use_ai: bool = True
    ) -> Dict[str, Any]:
        """
        执行情感分析
        
        Args:
            texts: 文本列表
            aspects: 分析维度
            language: 语言 (zh/en)
            use_ai: 是否使用AI增强分析
        """
        aspects = aspects or self.DEFAULT_ASPECTS.get(language, self.DEFAULT_ASPECTS["zh"])
        
        # 基础规则分析
        rule_based_results = self._rule_based_analysis(texts, aspects, language)
        
        # AI增强分析
        if use_ai:
            try:
                ai_results = await self.ai_analyzer.analyze_sentiment_aspects(
                    texts[:10],  # 限制数量以节省成本
                    aspects,
                    model="gpt-4o-mini"
                )
                # 合并结果
                results = self._merge_results(rule_based_results, ai_results)
            except Exception as e:
                logger.error(f"AI sentiment analysis failed: {str(e)}")
                results = rule_based_results
        else:
            results = rule_based_results
        
        return results
    
    def _rule_based_analysis(
        self, 
        texts: List[str], 
        aspects: List[str],
        language: str
    ) -> Dict[str, Any]:
        """基于规则的情感分析"""
        aspect_scores = defaultdict(list)
        overall_sentiments = []
        mentioned_brands = defaultdict(int)
        
        # 品牌关键词
        brand_keywords = ["HAHA", "Micromart", "365", "vendera", "sandstar", "Qingo"]
        
        for text in texts:
            text_lower = text.lower()
            
            # 计算整体情感
            sentiment = self._calculate_sentiment(text)
            overall_sentiments.append(sentiment)
            
            # 检测品牌提及
            for brand in brand_keywords:
                if brand.lower() in text_lower:
                    mentioned_brands[brand] += 1
            
            # 维度情感分析
            for aspect in aspects:
                aspect_sentiment = self._analyze_aspect(text, aspect)
                if aspect_sentiment is not None:
                    aspect_scores[aspect].append(aspect_sentiment)
        
        # 计算平均分
        avg_aspect_scores = {
            aspect: round(sum(scores) / len(scores), 2) if scores else 0
            for aspect, scores in aspect_scores.items()
        }
        
        overall_score = round(
            sum(overall_sentiments) / len(overall_sentiments), 2
        ) if overall_sentiments else 0
        
        return {
            "aspect_scores": avg_aspect_scores,
            "overall_sentiment": overall_score,
            "mentioned_brands": dict(mentioned_brands),
            "analysis_method": "rule_based",
            "sample_size": len(texts)
        }
    
    def _calculate_sentiment(self, text: str) -> float:
        """计算文本整体情感得分"""
        text_lower = text.lower()
        
        positive_count = sum(1 for word in self.SENTIMENT_WORDS["positive"] if word in text_lower)
        negative_count = sum(1 for word in self.SENTIMENT_WORDS["negative"] if word in text_lower)
        
        total = positive_count + negative_count
        if total == 0:
            return 0
        
        return (positive_count - negative_count) / total
    
    def _analyze_aspect(self, text: str, aspect: str) -> Optional[float]:
        """分析特定维度的情感"""
        # 简单的规则：查找维度词附近的情感词
        aspect_patterns = [
            f"{aspect}[^，。！？]{{0,10}}([好不错满意喜欢优秀棒方便]|[差不好失望故障麻烦])",
            f"([好不错满意喜欢优秀棒方便]|[差不好失望故障麻烦])[^，。！？]{{0,5}}{aspect}"
        ]
        
        for pattern in aspect_patterns:
            matches = re.findall(pattern, text)
            if matches:
                # 简单判断情感倾向
                positive_words = ["好", "不错", "满意", "喜欢", "优秀", "棒", "方便"]
                for match in matches:
                    if any(pw in str(match) for pw in positive_words):
                        return 1.0
                    else:
                        return -1.0
        
        return None
    
    def _merge_results(
        self, 
        rule_results: Dict[str, Any], 
        ai_results: Dict[str, Any]
    ) -> Dict[str, Any]:
        """合并规则和AI分析结果"""
        merged = {
            "aspect_scores": {},
            "overall_sentiment": 0,
            "mentioned_brands": rule_results.get("mentioned_brands", {}),
            "analysis_method": "hybrid",
            "sample_size": rule_results.get("sample_size", 0)
        }
        
        # 合并维度得分 (加权平均)
        rule_aspects = rule_results.get("aspect_scores", {})
        ai_aspects = ai_results.get("aspect_scores", {})
        
        all_aspects = set(rule_aspects.keys()) | set(ai_aspects.keys())
        for aspect in all_aspects:
            rule_score = rule_aspects.get(aspect, 0)
            ai_score = ai_aspects.get(aspect, 0)
            # AI结果权重更高
            merged["aspect_scores"][aspect] = round(rule_score * 0.3 + ai_score * 0.7, 2)
        
        # 合并整体情感
        merged["overall_sentiment"] = round(
            rule_results.get("overall_sentiment", 0) * 0.3 + 
            ai_results.get("overall_sentiment", 0) * 0.7,
            2
        )
        
        # 添加AI生成的总结
        if "summary" in ai_results:
            merged["summary"] = ai_results["summary"]
        
        return merged
    
    def generate_comparison_insights(
        self, 
        haha_sentiment: Dict[str, Any],
        competitor_sentiments: Dict[str, Dict[str, Any]]
    ) -> str:
        """生成竞品对比洞察"""
        insights = []
        
        # 对比整体情感
        haha_score = haha_sentiment.get("overall_sentiment", 0)
        
        for competitor, sentiment in competitor_sentiments.items():
            comp_score = sentiment.get("overall_sentiment", 0)
            
            if haha_score > comp_score + 0.2:
                insights.append(f"HAHA在整体口碑上明显优于{competitor}")
            elif haha_score < comp_score - 0.2:
                insights.append(f"{competitor}的整体口碑优于HAHA，需要关注")
        
        # 对比各维度
        haha_aspects = haha_sentiment.get("aspect_scores", {})
        
        for aspect, score in haha_aspects.items():
            for competitor, sentiment in competitor_sentiments.items():
                comp_aspects = sentiment.get("aspect_scores", {})
                comp_score = comp_aspects.get(aspect, 0)
                
                if score < comp_score - 0.3:
                    insights.append(f"HAHA在'{aspect}'方面落后于{competitor}，建议改进")
        
        return "\n".join(insights) if insights else "暂无显著差异"
    
    def detect_emerging_issues(
        self, 
        texts: List[str], 
        time_window: str = "7d"
    ) -> List[Dict[str, Any]]:
        """检测新兴问题"""
        # 问题关键词
        issue_keywords = [
            "故障", "问题", "bug", "error", "broken", "not working",
            "投诉", "抱怨", "complaint", "disappointed"
        ]
        
        issues = []
        
        for text in texts:
            text_lower = text.lower()
            
            for keyword in issue_keywords:
                if keyword in text_lower:
                    # 提取问题上下文
                    issue = {
                        "keyword": keyword,
                        "context": text[max(0, text_lower.find(keyword) - 30):
                                       text_lower.find(keyword) + len(keyword) + 30],
                        "severity": "high" if any(w in text_lower for w in ["严重", "无法", "broken"]) else "medium"
                    }
                    issues.append(issue)
                    break
        
        return issues[:10]  # 限制返回数量
