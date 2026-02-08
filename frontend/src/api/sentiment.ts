import request from './request'

export const sentimentApi = {
  // 获取平台列表
  getPlatforms() {
    return request.get('/sentiment/platforms')
  },

  // 获取地区列表（复用市场洞察的接口）
  getRegions() {
    return request.get('/market/regions')
  },

  // 获取舆情数据列表
  getSentimentData(params: {
    platform?: string
    region?: string
    days?: number
  }) {
    return request.get('/sentiment/data', { params })
  },

  // 创建舆情数据
  createSentimentData(data: {
    content: string
    platform: string
    region: string
    author?: string
    post_url?: string
  }) {
    return request.post('/sentiment/data', data)
  },

  // 删除舆情数据
  deleteSentimentData(id: number) {
    return request.delete(`/sentiment/data/${id}`)
  },

  // 上传文件
  uploadFile(formData: FormData, platform: string, region: string) {
    return request.post(`/sentiment/upload?platform=${platform}&region=${region}`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
  },

  // 情感分析
  analyzeSentiment(data: {
    data_ids: number[]
    aspects?: string[]
    use_ai?: boolean
  }) {
    return request.post('/sentiment/analyze', data)
  },

  // 获取仪表盘数据
  getDashboard(params: {
    region: string
    platform?: string
    days?: number
  }) {
    return request.get('/sentiment/dashboard', { params })
  },

  // 获取分析结果列表
  getAnalyses(dataId?: number) {
    return request.get('/sentiment/analyses', { params: { data_id: dataId } })
  }
}
