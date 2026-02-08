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
    ) -> str:
        """添加文档到知识库"""
        try:
            # 读取文件内容
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 生成文档ID
            doc_id = hashlib.md5(file_path.encode()).hexdigest()
            
            # 简单的文本分割
            chunks = self._simple_split(content)
            
            # 存储文档
            self.documents[doc_id] = {
                'file_path': file_path,
                'content': content,
                'metadata': metadata or {},
                'chunks': chunks,
                'created_at': datetime.now().isoformat()
            }
            
            logger.info(f"Document added: {doc_id}, chunks: {len(chunks)}")
            return doc_id
            
        except Exception as e:
            logger.error(f"Error adding document: {e}")
            raise
    
    def _simple_split(self, text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
        """简单的文本分割"""
        chunks = []
        start = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunks.append(text[start:end])
            start = end - overlap if end < len(text) else end
        return chunks
    
    async def search(
        self, 
        query: str, 
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """搜索相关知识"""
        results = []
        query_lower = query.lower()
        
        for doc_id, doc in self.documents.items():
            # 简单的关键词匹配
            score = 0
            matched_chunks = []
            
            for i, chunk in enumerate(doc['chunks']):
                chunk_lower = chunk.lower()
                # 计算匹配分数
                matches = sum(1 for word in query_lower.split() if word in chunk_lower)
                if matches > 0:
                    score += matches
                    matched_chunks.append({
                        'index': i,
                        'content': chunk[:500] + '...' if len(chunk) > 500 else chunk,
                        'matches': matches
                    })
            
            if score > 0:
                results.append({
                    'doc_id': doc_id,
                    'file_path': doc['file_path'],
                    'metadata': doc['metadata'],
                    'score': score,
                    'chunks': sorted(matched_chunks, key=lambda x: x['matches'], reverse=True)[:3]
                })
        
        # 按分数排序
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[:top_k]
    
    async def query(
        self, 
        query: str, 
        context: Optional[str] = None
    ) -> Dict[str, Any]:
        """查询知识库"""
        search_results = await self.search(query)
        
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
                    'score': r['score']
                } for r in search_results
            ]
        }
    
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
