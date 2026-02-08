import request from './request'

export const battleCardApi = {
  // 获取Battle Card列表
  getBattleCards: (params?: any) => 
    request.get('/battle-card', { params }),
  
  // 创建Battle Card
  createBattleCard: (data: any) => 
    request.post('/battle-card', data),
  
  // 获取Battle Card详情
  getBattleCard: (id: number) => 
    request.get(`/battle-card/${id}`),
  
  // 更新Battle Card
  updateBattleCard: (id: number, data: any) => 
    request.put(`/battle-card/${id}`, data),
  
  // 删除Battle Card
  deleteBattleCard: (id: number) => 
    request.delete(`/battle-card/${id}`),
  
  // AI生成Battle Card
  generateBattleCard: (data: any) => 
    request.post('/battle-card/generate', data),
  
  // 获取雷达图数据
  getRadarData: (id: number) => 
    request.get(`/battle-card/${id}/radar-data`),
  
  // 获取SWOT数据
  getSwotData: (id: number) => 
    request.get(`/battle-card/${id}/swot-data`),
  
  // 添加对比项
  addComparison: (id: number, data: any) => 
    request.post(`/battle-card/${id}/comparisons`, data)
}
