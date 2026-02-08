import request from './request'

export const competitorApi = {
  // 获取竞品列表
  getCompetitors(params: {
    region?: string
    is_active?: boolean
  }) {
    return request.get('/competitor', { params })
  },

  // 创建竞品
  createCompetitor(data: {
    name: string
    region: string
    website?: string
    tags?: string[]
    strengths?: string[]
    weaknesses?: string[]
    is_active?: boolean
  }) {
    return request.post('/competitor', data)
  },

  // 更新竞品
  updateCompetitor(id: number, data: any) {
    return request.put(`/competitor/${id}`, data)
  },

  // 删除竞品
  deleteCompetitor(id: number) {
    return request.delete(`/competitor/${id}`)
  },

  // 获取竞品详情
  getCompetitor(id: number) {
    return request.get(`/competitor/${id}`)
  },

  // 获取产品列表
  getProducts(competitorId: number, category?: string) {
    return request.get(`/competitor/${competitorId}/products`, { params: { category } })
  },

  // 创建产品
  createProduct(competitorId: number, data: {
    name: string
    category: string
    price?: number
    description?: string
    specifications?: Record<string, string>
  }) {
    return request.post(`/competitor/${competitorId}/products`, data)
  },

  // 更新产品
  updateProduct(competitorId: number, productId: number, data: any) {
    return request.put(`/competitor/${competitorId}/products/${productId}`, data)
  },

  // 删除产品
  deleteProduct(competitorId: number, productId: number) {
    return request.delete(`/competitor/${competitorId}/products/${productId}`)
  },

  // 获取变更记录
  getChanges(competitorId: number, params?: {
    change_type?: string
    is_read?: boolean
    days?: number
  }) {
    return request.get(`/competitor/${competitorId}/changes`, { params })
  },

  // 标记变更为已读
  markChangeAsRead(competitorId: number, changeId: number) {
    return request.post(`/competitor/${competitorId}/changes/${changeId}/read`)
  },

  // 获取SWOT分析
  getSwot(competitorId: number) {
    return request.get(`/competitor/${competitorId}/swot`)
  },

  // 更新监控配置
  updateMonitorConfig(competitorId: number, config: {
    keywords: string[]
    platforms: string[]
    frequency: string
  }) {
    return request.post(`/competitor/${competitorId}/monitor-config`, config)
  },

  // 获取地区列表（复用市场洞察的接口）
  getRegions() {
    return request.get('/market/regions')
  }
}
