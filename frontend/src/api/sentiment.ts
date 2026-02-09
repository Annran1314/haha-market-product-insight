import request from './request'

export const aiAnalysisApi = {
  // 获取平台列表
  getPlatforms() {
    return request.get('/ai-analysis/platforms')
  },

  // 获取地区列表（复用市场洞察的接口）
  getRegions() {
    return request.get('/market/regions')
  },

  // 获取分析数据列表
  getAnalysisData(params: {
    platform?: string
    region?: string
    days?: number
  }) {
    return request.get('/ai-analysis/data', { params })
  },

  // 创建分析数据
  createAnalysisData(data: {
    content: string
    platform: string
    region: string
    author?: string
    post_url?: string
  }) {
    return request.post('/ai-analysis/data', data)
  },

  // 删除分析数据
  deleteAnalysisData(id: number) {
    return request.delete(`/ai-analysis/data/${id}`)
  },

  // 上传文件
  uploadFile(formData: FormData, platform: string, region: string) {
    return request.post(`/ai-analysis/upload?platform=${platform}&region=${region}`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
  },

  // AI分析
  analyzeData(data: {
    data_ids: number[]
    aspects?: string[]
    use_ai?: boolean
  }) {
    return request.post('/ai-analysis/analyze', data)
  },

  // 获取仪表盘数据
  getDashboard(params: {
    region: string
    platform?: string
    days?: number
  }) {
    return request.get('/ai-analysis/dashboard', { params })
  },

  // 获取分析结果列表
  getAnalyses(dataId?: number) {
    return request.get('/ai-analysis/analyses', { params: { data_id: dataId } })
  }
}
