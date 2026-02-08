from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base


class KnowledgeDocument(Base):
    __tablename__ = "knowledge_documents"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    file_path = Column(String)
    file_type = Column(String)  # pdf, word, html
    file_size = Column(Integer)
    
    # 文档元数据
    source = Column(String)
    category = Column(String)
    tags = Column(JSON)
    
    # 处理状态
    is_processed = Column(Integer, default=0)  # 0: pending, 1: processing, 2: completed, 3: failed
    processed_at = Column(DateTime)
    
    # 文档摘要
    summary = Column(Text)
    
    uploaded_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    chunks = relationship("KnowledgeChunk", back_populates="document")


class KnowledgeChunk(Base):
    __tablename__ = "knowledge_chunks"
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("knowledge_documents.id"))
    
    # 分块内容
    content = Column(Text)
    chunk_index = Column(Integer)
    
    # 向量嵌入 (存储为JSON，实际使用向量数据库如Chroma)
    embedding = Column(JSON)
    
    # 元数据
    meta_info = Column(JSON)
    
    document = relationship("KnowledgeDocument", back_populates="chunks")
