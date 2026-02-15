from typing import Dict, List, Any, Optional
import os
import hashlib
import json
from datetime import datetime
from loguru import logger

from app.core.config import settings


class RAGEngine:
    """RAG (Retrieval-Augmented Generation) 引擎 - 简化版"""
    
    def __init__(self):
        self.knowledge_base_dir = settings.KNOWLEDGE_BASE_DIR
        os.makedirs(self.knowledge_base_dir, exist_ok=True)
        
        # 简单的内存存储
        self.documents = {}
        self.chunks = {}
    
    async def add_document(
        self, 
        file_path: str, 
        metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """添加文档到知识库"""
        try:
            # 读取文件内容
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 生成文档ID
            doc_id = hashlib.md5(file_path.encode()).hexdigest()
            
            # 简单的文本分割
            chunk_data = self._simple_split(content)
            chunks = [c['content'] for c in chunk_data]
            
            # 存储文档
            self.documents[doc_id] = {
                'file_path': file_path,
                'content': content,
                'metadata': metadata or {},
                'chunks': chunk_data,
                'created_at': datetime.now().isoformat()
            }
            
            logger.info(f"Document added: {doc_id}, chunks: {len(chunks)}")
            return {
                "success": True,
                "doc_id": doc_id,
                "chunks_added": len(chunks)
            }
            
        except Exception as e:
            logger.error(f"Error adding document: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def _simple_split(self, text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
        """简单的文本分割，支持时间上下文分离"""
        chunks = []
        start = 0
        
        # 检测时间标记（如2024、2025等年份）
        time_markers = self._extract_time_markers(text)
        
        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunk = text[start:end]
            
            # 为每个chunk添加时间上下文信息
            chunk_metadata = {
                'time_context': self._detect_chunk_time_context(chunk, time_markers)
            }
            
            chunks.append({
                'content': chunk,
                'metadata': chunk_metadata
            })
            
            start = end - overlap if end < len(text) else end
        
        return chunks
    
    def _extract_time_markers(self, text: str) -> List[Dict[str, Any]]:
        """提取文本中的时间标记"""
        import re
        time_patterns = [
            r'\b(2024|2025|2026)\b',
            r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2},?\s+\d{4}\b',
            r'\b\d{1,2}/\d{1,2}/\d{4}\b'
        ]
        
        markers = []
        for pattern in time_patterns:
            matches = re.finditer(pattern, text)
            for match in matches:
                markers.append({
                    'position': match.start(),
                    'text': match.group(),
                    'type': 'year' if match.group().isdigit() else 'date'
                })
        
        return sorted(markers, key=lambda x: x['position'])
    
    def _detect_chunk_time_context(self, chunk: str, time_markers: List[Dict[str, Any]]) -> str:
        """检测chunk的时间上下文"""
        chunk_markers = [
            marker for marker in time_markers 
            if marker['position'] >= 0 and marker['position'] < len(chunk)
        ]
        
        if not chunk_markers:
            return 'unknown'
        
        # 优先返回年份
        year_markers = [m for m in chunk_markers if m['type'] == 'year']
        if year_markers:
            return year_markers[0]['text']
        
        return chunk_markers[0]['text']
    
    async def search(
        self, 
        query: str, 
        top_k: int = 5,
        time_filter: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """搜索相关知识，支持时间过滤"""
        results = []
        query_lower = query.lower()
        
        # 检测查询中的时间上下文
        query_time_context = self._detect_chunk_time_context(query, self._extract_time_markers(query))
        
        for doc_id, doc in self.documents.items():
            # 简单的关键词匹配
            score = 0
            matched_chunks = []
            
            for i, chunk_data in enumerate(doc['chunks']):
                chunk = chunk_data['content']
                chunk_metadata = chunk_data.get('metadata', {})
                chunk_time_context = chunk_metadata.get('time_context', 'unknown')
                
                # 应用时间过滤
                if time_filter and chunk_time_context != time_filter:
                    continue
                
                # 如果查询有特定时间上下文，优先匹配相同时间的chunk
                if query_time_context != 'unknown' and chunk_time_context == query_time_context:
                    time_boost = 1.5
                else:
                    time_boost = 1.0
                
                chunk_lower = chunk.lower()
                # 计算匹配分数
                matches = sum(1 for word in query_lower.split() if word in chunk_lower)
                if matches > 0:
                    score += matches * time_boost
                    matched_chunks.append({
                        'index': i,
                        'content': chunk[:500] + '...' if len(chunk) > 500 else chunk,
                        'matches': matches,
                        'time_context': chunk_time_context,
                        'relevance_score': matches * time_boost
                    })
            
            if score > 0:
                results.append({
                    'doc_id': doc_id,
                    'file_path': doc['file_path'],
                    'metadata': doc['metadata'],
                    'score': score,
                    'chunks': sorted(matched_chunks, key=lambda x: x['relevance_score'], reverse=True)[:3]
                })
        
        # 按分数排序
        results.sort(key=lambda x: x['score'], reverse=True)
        
        # 添加引用准确性验证
        for result in results:
            result['citation_accuracy'] = self._validate_citation_accuracy(result, query)
        
        return results[:top_k]
    
    def _validate_citation_accuracy(self, result: Dict[str, Any], query: str) -> Dict[str, Any]:
        """验证引用准确性"""
        accuracy_score = 1.0
        issues = []
        
        # 检查chunk内容是否真正相关
        for chunk in result['chunks']:
            content = chunk['content']
            matches = chunk['matches']
            
            # 如果匹配次数很少但分数很高，可能是误匹配
            if matches < 2 and len(content) > 200:
                accuracy_score -= 0.2
                issues.append(f"Chunk {chunk['index']}: 匹配度较低")
        
        # 检查时间上下文一致性
        time_contexts = [c['time_context'] for c in result['chunks']]
        if len(set(time_contexts)) > 1:
            issues.append("混合了不同时间上下文的内容")
            accuracy_score -= 0.1
        
        return {
            'score': max(0.0, accuracy_score),
            'issues': issues,
            'is_accurate': accuracy_score >= 0.8
        }
    
    async def query(
        self, 
        query: str, 
        top_k: int = 5,
        filter_dict: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """查询知识库"""
        search_results = await self.search(query, top_k=top_k)
        
        # 如果有过滤条件，应用过滤
        if filter_dict:
            search_results = [
                r for r in search_results 
                if all(r['metadata'].get(k) == v for k, v in filter_dict.items())
            ]
        
        # 构建上下文
        context_parts = []
        for result in search_results:
            for chunk in result['chunks']:
                context_parts.append(chunk['content'])
        
        combined_context = "\n\n".join(context_parts) if context_parts else "未找到相关知识"
        
        return {
            'query': query,
            'context': combined_context,
            'sources': [
                {
                    'doc_id': r['doc_id'],
                    'file_path': r['file_path'],
                    'score': r['score'],
                    'citation_accuracy': r.get('citation_accuracy', {})
                } for r in search_results
            ]
        }
    
    async def similarity_search(
        self, 
        query: str, 
        k: int = 5
    ) -> List[Dict[str, Any]]:
        """语义搜索（与query方法兼容的接口）"""
        results = await self.search(query, top_k=k)
        
        return [
            {
                'doc_id': r['doc_id'],
                'file_path': r['file_path'],
                'score': r['score'],
                'metadata': r['metadata'],
                'content': r['chunks'][0]['content'] if r['chunks'] else '',
                'citation_accuracy': r.get('citation_accuracy', {})
            }
            for r in results
        ]
    
    async def delete_document(self, doc_id: str) -> bool:
        """删除文档"""
        if doc_id in self.documents:
            del self.documents[doc_id]
            logger.info(f"Document deleted: {doc_id}")
            return True
        return False
    
    def get_stats(self) -> Dict[str, Any]:
        """获取知识库统计"""
        total_docs = len(self.documents)
        total_chunks = sum(len(doc['chunks']) for doc in self.documents.values())
        
        return {
            'total_documents': total_docs,
            'total_chunks': total_chunks,
            'storage_path': self.knowledge_base_dir
        }


# 全局 RAG 引擎实例
rag_engine = RAGEngine()
