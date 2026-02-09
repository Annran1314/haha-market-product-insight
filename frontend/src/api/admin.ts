import request from './request'

export const adminApi = {
  // 获取系统统计
  getSystemStats() {
    return request.get('/admin/system-stats')
  },

  // 获取系统日志
  getSystemLogs(limit: number = 50) {
    return request.get('/admin/system-logs', { params: { limit } })
  },

  // 获取服务状态
  getServiceStatus() {
    return request.get('/admin/service-status')
  },

  // 获取用户列表
  getUsers() {
    return request.get('/admin/users')
  },

  // 更新用户
  updateUser(userId: number, data: any) {
    return request.put(`/admin/users/${userId}`, data)
  },

  // 删除用户
  deleteUser(userId: number) {
    return request.delete(`/admin/users/${userId}`)
  },

  // 获取定时任务
  getScheduledTasks() {
    return request.get('/admin/scheduled-tasks')
  },

  // 切换任务状态
  toggleTask(taskId: number) {
    return request.post(`/admin/tasks/${taskId}/toggle`)
  },

  // 立即执行任务
  runTaskNow(taskId: number) {
    return request.post(`/admin/tasks/${taskId}/run`)
  },

  // 备份数据库
  backupDatabase() {
    return request.post('/admin/backup')
  },

  // 清理缓存
  clearCache() {
    return request.post('/admin/clear-cache')
  },

  // 健康检查
  healthCheck() {
    return request.get('/admin/health')
  },

  // 创建用户
  createUser(userData: any) {
    return request.post('/admin/users', userData)
  }
}
