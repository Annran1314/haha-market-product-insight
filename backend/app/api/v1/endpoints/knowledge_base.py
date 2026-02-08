from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, Query
from sqlalchemy.orm import Session
import os
import shutil
from datetime import datetime

from app.core.database import get_db
from app.schemas.knowledge_base import (
    KnowledgeDocumentCreate,
    KnowledgeDocumentResponse,
    QueryRequest,
    QueryResponse,
    DocumentUploadResponse
)
from app.models.knowledge_base import KnowledgeDocument
from app.services.ai.rag_engine import RAGEngine
from app.core.config import settings

router = APIRouter()
rag_engine = RAGEngine()


@router.get("/documents", response_model=List[KnowledgeDocumentResponse])
async def list_documents(
    category: Optional[str] = None,
    is_processed: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """获取知识库文档列表"""
    query = db.query(KnowledgeDocument)
    
    if category:
        query = query.filter(KnowledgeDocument.category == category)
    if is_processed is not None:
        query = query.filter(KnowledgeDocument.is_processed == is_processed)
    
    return query.order_by(KnowledgeDocument.created_at.desc()).all()


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    title: str = Form(...),
    category: Optional[str] = Form(None),
    tags: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """上传文档到知识库"""
    try:
        # 保存文件
        upload_dir = settings.KNOWLEDGE_BASE_DIR
        os.makedirs(upload_dir, exist_ok=True)
        
        file_path = os.path.join(upload_dir, file.filename)
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # 获取文件大小
        file_size = os.path.getsize(file_path)
        
        # 解析tags
        tag_list = [t.strip() for t in tags.split(",")] if tags else []
        
        # 创建数据库记录
        doc_data = {
            "title": title,
            "file_path": file_path,
            "file_type": os.path.splitext(file.filename)[1].lower().replace(".", ""),
            "file_size": file_size,
            "category": category,
            "tags": tag_list,
            "is_processed": 0,
            "uploaded_by": 1  # 假设当前用户ID为1
        }
        
        db_doc = KnowledgeDocument(**doc_data)
        db.add(db_doc)
        db.commit()
        db.refresh(db_doc)
        
        # 异步处理文档 (向量化)
        # 这里简化处理，实际应该使用后台任务
        try:
            result = await rag_engine.add_document(
                file_path=file_path,
                metadata={
                    "document_id": db_doc.id,
                    "title": title,
                    "category": category,
                    "tags": tag_list
                }
            )
            
            if result["success"]:
                db_doc.is_processed = 2
                db_doc.processed_at = datetime.now()
                db.commit()
        except Exception as e:
            db_doc.is_processed = 3  # failed
            db.commit()
        
        return DocumentUploadResponse(
            document_id=db_doc.id,
            title=title,
            status="success",
            message=f"文档上传成功，ID: {db_doc.id}"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"上传失败: {str(e)}")


@router.post("/query", response_model=QueryResponse)
async def query_knowledge_base(
    request: QueryRequest,
    db: Session = Depends(get_db)
):
    """
    查询知识库
    
    - query: 查询问题
    - top_k: 返回结果数量
    - filter_category: 按类别过滤
    """
    try:
        filter_dict = None
        if request.filter_category:
            filter_dict = {"category": request.filter_category}
        
        result = await rag_engine.query(
            query=request.query,
            top_k=request.top_k,
            filter_dict=filter_dict
        )
        
        return QueryResponse(**result)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"查询失败: {str(e)}")


@router.get("/search")
async def search_documents(
    q: str,
    top_k: int = Query(default=5, ge=1, le=20)
):
    """语义搜索文档"""
    try:
        results = await rag_engine.similarity_search(q, k=top_k)
        return {
            "query": q,
            "results": results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"搜索失败: {str(e)}")


@router.get("/stats")
async def get_knowledge_base_stats():
    """获取知识库统计信息"""
    return rag_engine.get_stats()


@router.delete("/documents/{document_id}")
async def delete_document(document_id: int, db: Session = Depends(get_db)):
    """删除知识库文档"""
    doc = db.query(KnowledgeDocument).filter(KnowledgeDocument.id == document_id).first()
    
    if not doc:
        raise HTTPException(status_code=404, detail="文档不存在")
    
    # 删除文件
    try:
        if os.path.exists(doc.file_path):
            os.remove(doc.file_path)
    except Exception as e:
        pass
    
    # 删除向量数据库中的记录
    await rag_engine.delete_document(str(document_id))
    
    # 删除数据库记录
    db.delete(doc)
    db.commit()
    
    return {"message": "文档已删除"}


@router.get("/documents/{document_id}", response_model=KnowledgeDocumentResponse)
async def get_document(document_id: int, db: Session = Depends(get_db)):
    """获取文档详情"""
    doc = db.query(KnowledgeDocument).filter(KnowledgeDocument.id == document_id).first()
    
    if not doc:
        raise HTTPException(status_code=404, detail="文档不存在")
    
    return doc


@router.post("/documents/{document_id}/reprocess")
async def reprocess_document(document_id: int, db: Session = Depends(get_db)):
    """重新处理文档"""
    doc = db.query(KnowledgeDocument).filter(KnowledgeDocument.id == document_id).first()
    
    if not doc:
        raise HTTPException(status_code=404, detail="文档不存在")
    
    try:
        result = await rag_engine.add_document(
            file_path=doc.file_path,
            metadata={
                "document_id": doc.id,
                "title": doc.title,
                "category": doc.category,
                "tags": doc.tags
            }
        )
        
        if result["success"]:
            doc.is_processed = 2
            doc.processed_at = datetime.now()
            db.commit()
            return {"message": "文档重新处理成功", "chunks_added": result["chunks_added"]}
        else:
            raise HTTPException(status_code=500, detail=result.get("error", "处理失败"))
            
    except Exception as e:
        doc.is_processed = 3
        db.commit()
        raise HTTPException(status_code=500, detail=f"处理失败: {str(e)}")
