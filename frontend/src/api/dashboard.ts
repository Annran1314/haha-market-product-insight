import request from './request'

export const dashboardApi = {
  // 获取概览数据
  getOverview: () => request.get('/dashboard/overview'),
  
  // 获取情感趋势
  getSentimentTrend: (days: number = 30) => 
    request.get('/dashboard/sentiment-trend', { params: { days } }),
  
  // 获取地区对比
  getRegionComparison: () => request.get('/dashboard/region-comparison'),
  
  // 获取竞品矩阵
  getCompetitorMatrix: () => request.get('/dashboard/competitor-matrix'),
  
  // 获取近期预警
  getRecentAlerts: (limit: number = 10) => 
    request.get('/dashboard/recent-alerts', { params: { limit } }),
  
  // 获取平台分布
  getPlatformDistribution: () => request.get('/dashboard/platform-distribution'),
  
  // 获取AI使用统计
  getAIUsageStats: () => request.get('/dashboard/ai-usage-stats')
}
