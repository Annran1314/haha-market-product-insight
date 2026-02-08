import request from './request'

export const knowledgeApi = {
  // 获取文档列表
  getDocuments: (params?: any) => 
    request.get('/knowledge/documents', { params }),
  
  // 上传文档
  uploadDocument: (formData: FormData) => 
    request.post('/knowledge/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    }),
  
  // 查询知识库
  queryKnowledge: (data: any) => 
    request.post('/knowledge/query', data),
  
  // 搜索文档
  searchDocuments: (params: any) => 
    request.get('/knowledge/search', { params }),
  
  // 获取统计信息
  getStats: () => request.get('/knowledge/stats'),
  
  // 删除文档
  deleteDocument: (id: number) => 
    request.delete(`/knowledge/documents/${id}`),
  
  // 获取文档详情
  getDocument: (id: number) => 
    request.get(`/knowledge/documents/${id}`),
  
  // 重新处理文档
  reprocessDocument: (id: number) => 
    request.post(`/knowledge/documents/${id}/reprocess`)
}
