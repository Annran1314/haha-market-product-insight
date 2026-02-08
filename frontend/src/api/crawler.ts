import request from './request'

export const crawlerApi = {
  // 获取任务列表
  getTasks: (params?: any) => 
    request.get('/crawler/tasks', { params }),
  
  // 创建竞品爬虫任务
  createCompetitorTask: (data: any) => 
    request.post('/crawler/tasks/competitor', data),
  
  // 创建舆情爬虫任务
  createSentimentTask: (data: any) => 
    request.post('/crawler/tasks/sentiment', data),
  
  // 创建新闻爬虫任务
  createNewsTask: (data: any) => 
    request.post('/crawler/tasks/news', data),
  
  // 获取任务详情
  getTask: (id: number) => 
    request.get(`/crawler/tasks/${id}`),
  
  // 取消任务
  cancelTask: (id: number) => 
    request.post(`/crawler/tasks/${id}/cancel`)
}
