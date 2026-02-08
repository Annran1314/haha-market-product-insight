import request from './request'

export const marketApi = {
  // 获取地区列表
  getRegions() {
    return request.get('/market/regions')
  },

  // 获取市场情报列表
  getIntelligence(params: {
    region?: string
    source_type?: string
    days?: number
  }) {
    return request.get('/market/intelligence', { params })
  },

  // 创建市场情报
  createIntelligence(data: {
    title: string
    content: string
    region: string
    source_type: string
    source: string
    url?: string
  }) {
    return request.post('/market/intelligence', data)
  },

  // 删除市场情报
  deleteIntelligence(id: number) {
    return request.delete(`/market/intelligence/${id}`)
  },

  // AI分析市场
  analyzeMarket(data: {
    region: string
    ai_model: string
    custom_prompt?: string
  }) {
    return request.post('/market/analyze', data)
  },

  // 获取分析报告列表
  getReports(params: {
    region?: string
    days?: number
  }) {
    return request.get('/market/reports', { params })
  },

  // 获取单个报告详情
  getReport(id: number) {
    return request.get(`/market/reports/${id}`)
  }
}
