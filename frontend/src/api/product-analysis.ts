import request from './request'

export interface ComparisonItem {
  id: number
  title: string
  haha_product_id: number
  haha_product_name: string
  competitor_id: number
  competitor_name: string
  competitor_product_id: number
  competitor_product_name: string
  comparison_data: {
    specs: Record<string, { haha: string; competitor: string; advantage: 'haha' | 'competitor' | 'equal' }>
    advantages: string[]
    disadvantages: string[]
    summary: string
  }
  radar_chart_data?: {
    indicators: { name: string; max: number }[]
    haha_values: number[]
    competitor_values: number[]
  }
  created_at: string
  updated_at: string
}

export interface SalesScript {
  id: number
  title: string
  competitor_id: number
  competitor_name: string
  scenario: string
  competitor_script: string
  response_script: string
  key_points: string[]
  supporting_materials?: {
    name: string
    type: string
    url: string
  }[]
  effectiveness_rating: number
  usage_count: number
  created_at: string
  updated_at: string
}

export interface ComparisonStats {
  total_comparisons: number
  total_scripts: number
  haha_products: number
  covered_competitors: number
}

export interface ComparisonQuery {
  page?: number
  page_size?: number
  competitor_id?: number
  haha_product_id?: number
}

export interface ScriptQuery {
  page?: number
  page_size?: number
  competitor_id?: number
  scenario?: string
}

// 获取统计数据
function getComparisonStats(): Promise<ComparisonStats> {
  return request({
    url: '/api/v1/product-analysis/stats',
    method: 'get'
  })
}

// 获取对比列表
function getComparisons(params?: ComparisonQuery): Promise<{ items: ComparisonItem[]; total: number }> {
  return request({
    url: '/api/v1/product-analysis/comparisons',
    method: 'get',
    params
  })
}

// 获取单个对比详情
function getComparisonDetail(id: number): Promise<ComparisonItem> {
  return request({
    url: `/api/v1/product-analysis/comparisons/${id}`,
    method: 'get'
  })
}

// 创建对比
function createComparison(data: Partial<ComparisonItem>): Promise<ComparisonItem> {
  return request({
    url: '/api/v1/product-analysis/comparisons',
    method: 'post',
    data
  })
}

// 更新对比
function updateComparison(id: number, data: Partial<ComparisonItem>): Promise<ComparisonItem> {
  return request({
    url: `/api/v1/product-analysis/comparisons/${id}`,
    method: 'put',
    data
  })
}

// 删除对比
function deleteComparison(id: number): Promise<void> {
  return request({
    url: `/api/v1/product-analysis/comparisons/${id}`,
    method: 'delete'
  })
}

// 生成对比分析
function generateComparison(data: {
  haha_product_id: number
  competitor_product_id: number
}): Promise<ComparisonItem> {
  return request({
    url: '/api/v1/product-analysis/comparisons/generate',
    method: 'post',
    data
  })
}

// 获取话术列表
function getScripts(params?: ScriptQuery): Promise<{ items: SalesScript[]; total: number }> {
  return request({
    url: '/api/v1/product-analysis/scripts',
    method: 'get',
    params
  })
}

// 获取话术详情
function getScriptDetail(id: number): Promise<SalesScript> {
  return request({
    url: `/api/v1/product-analysis/scripts/${id}`,
    method: 'get'
  })
}

// 创建话术
function createScript(data: Partial<SalesScript>): Promise<SalesScript> {
  return request({
    url: '/api/v1/product-analysis/scripts',
    method: 'post',
    data
  })
}

// 更新话术
function updateScript(id: number, data: Partial<SalesScript>): Promise<SalesScript> {
  return request({
    url: `/api/v1/product-analysis/scripts/${id}`,
    method: 'put',
    data
  })
}

// 删除话术
function deleteScript(id: number): Promise<void> {
  return request({
    url: `/api/v1/product-analysis/scripts/${id}`,
    method: 'delete'
  })
}

// 获取HAHA产品列表
function getHahaProducts(): Promise<{ id: number; name: string; specs: Record<string, string> }[]> {
  return request({
    url: '/api/v1/product-analysis/haha-products',
    method: 'get'
  })
}

// 获取竞品产品列表
function getCompetitorProducts(competitorId?: number): Promise<{ id: number; name: string; competitor_id: number; competitor_name: string; specs: Record<string, string> }[]> {
  return request({
    url: '/api/v1/product-analysis/competitor-products',
    method: 'get',
    params: competitorId ? { competitor_id: competitorId } : undefined
  })
}

// 导出API对象
export const productAnalysisApi = {
  getComparisonStats,
  getComparisons,
  getComparisonDetail,
  createComparison,
  updateComparison,
  deleteComparison,
  generateComparison,
  getScripts,
  getScriptDetail,
  createScript,
  updateScript,
  deleteScript,
  getHahaProducts,
  getCompetitorProducts
}

// 单独导出函数
export {
  getComparisonStats,
  getComparisons,
  getComparisonDetail,
  createComparison,
  updateComparison,
  deleteComparison,
  generateComparison,
  getScripts,
  getScriptDetail,
  createScript,
  updateScript,
  deleteScript,
  getHahaProducts,
  getCompetitorProducts
}
