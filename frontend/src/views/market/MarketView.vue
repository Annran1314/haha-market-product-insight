<template>
  <div class="market-container">
    <h1 class="page-title">市场洞察</h1>
    
    <!-- 统计卡片 -->
    <el-row :gutter="30" class="stats-row">
      <el-col :span="6" v-for="stat in marketStats" :key="stat.label">
        <div class="stat-card">
          <div class="stat-icon">
            <el-icon :size="24"><component :is="stat.icon" /></el-icon>
          </div>
          <div class="stat-info">
            <div class="stat-value data-highlight">{{ stat.value }}</div>
            <div class="stat-label">{{ stat.label }}</div>
          </div>
        </div>
      </el-col>
    </el-row>

    <!-- 筛选和操作 -->
    <div class="filter-section">
      <el-form :inline="true" :model="filterForm" class="filter-form">
        <el-form-item label="地区">
          <el-select v-model="filterForm.region" placeholder="选择地区" clearable>
            <el-option
              v-for="region in regions"
              :key="region"
              :label="region"
              :value="region"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="情报类型">
          <el-select v-model="filterForm.sourceType" placeholder="选择类型" clearable>
            <el-option label="行业新闻" value="news" />
            <el-option label="政策变化" value="policy" />
            <el-option label="竞品动态" value="competitor" />
          </el-select>
        </el-form-item>
        <el-form-item label="时间范围">
          <el-select v-model="filterForm.days" placeholder="选择时间">
            <el-option label="最近7天" :value="7" />
            <el-option label="最近30天" :value="30" />
            <el-option label="最近90天" :value="90" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="fetchIntelligence">
            <el-icon><Search /></el-icon>查询
          </el-button>
          <el-button @click="resetFilter">重置</el-button>
        </el-form-item>
      </el-form>
      
      <div class="action-buttons">
        <el-button type="primary" @click="showAddDialog = true">
          <el-icon><Plus /></el-icon>新增情报
        </el-button>
        <el-button type="warning" @click="showAnalyzeDialog = true">
          <el-icon><TrendCharts /></el-icon>AI分析
        </el-button>
      </div>
    </div>

    <!-- 情报列表 -->
    <div class="list-section">
      <div class="section-header">
        <h2 class="section-title">市场情报列表</h2>
        <el-radio-group v-model="viewMode" size="small" class="view-mode-toggle">
          <el-radio-button value="list">列表</el-radio-button>
          <el-radio-button value="chart">图表</el-radio-button>
        </el-radio-group>
      </div>
      
      <!-- 列表视图 -->
      <div v-if="viewMode === 'list'" class="list-view">
        <el-table :data="intelligenceList" v-loading="loading" class="intelligence-table">
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="title" label="标题" min-width="200" show-overflow-tooltip />
          <el-table-column prop="region" label="地区" width="100">
            <template #default="{ row }">
              <el-tag size="small" class="region-tag">{{ row.region }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="source_type" label="类型" width="100">
            <template #default="{ row }">
              <el-tag :type="getTypeTag(row.source_type)" size="small" class="type-tag">
                {{ getTypeLabel(row.source_type) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="source" label="来源" width="150" show-overflow-tooltip />
          <el-table-column prop="created_at" label="时间" width="180">
            <template #default="{ row }">
              {{ formatDate(row.created_at) }}
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="viewDetail(row)">查看</el-button>
              <el-button type="danger" size="small" @click="deleteIntelligence(row)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
        
        <!-- 分页 -->
        <el-pagination
          class="pagination"
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.pageSize"
          :total="pagination.total"
          :page-sizes="[10, 20, 50, 100]"
          layout="total, sizes, prev, pager, next"
          @size-change="fetchIntelligence"
          @current-change="fetchIntelligence"
        />
      </div>
      
      <!-- 图表视图 -->
      <div v-else class="chart-view">
        <el-row :gutter="30">
          <el-col :span="12">
            <div class="chart-card">
              <h3 class="chart-title">情报类型分布</h3>
              <div ref="typeChartRef" class="chart-container"></div>
            </div>
          </el-col>
          <el-col :span="12">
            <div class="chart-card">
              <h3 class="chart-title">地区分布</h3>
              <div ref="regionChartRef" class="chart-container"></div>
            </div>
          </el-col>
        </el-row>
        <el-row :gutter="30" class="trend-row">
          <el-col :span="24">
            <div class="chart-card">
              <h3 class="chart-title">情报趋势分析</h3>
              <div ref="trendChartRef" class="chart-container"></div>
            </div>
          </el-col>
        </el-row>
      </div>
    </div>

    <!-- AI分析报告 -->
    <div class="report-section" v-if="reports.length > 0">
      <div class="section-header">
        <h2 class="section-title">AI分析报告</h2>
        <el-button type="primary" size="small" @click="fetchReports">刷新</el-button>
      </div>
      
      <el-timeline class="report-timeline">
        <el-timeline-item
          v-for="report in reports"
          :key="report.id"
          :type="'primary'"
          :timestamp="formatDate(report.created_at)"
        >
          <div class="report-card">
            <div class="report-header">
              <h4>{{ report.region }} - 市场趋势分析</h4>
              <el-tag size="small" type="info">{{ report.ai_model }}</el-tag>
            </div>
            <div class="report-content">
              <p><strong>趋势分析:</strong> {{ report.trend_analysis?.substring(0, 100) }}...</p>
              <p><strong>行动建议:</strong> {{ report.action_recommendations?.substring(0, 100) }}...</p>
            </div>
            <div class="report-actions">
              <el-button type="primary" size="small" @click="viewReport(report)">查看详情</el-button>
            </div>
          </div>
        </el-timeline-item>
      </el-timeline>
    </div>

    <!-- 新增情报对话框 -->
    <el-dialog v-model="showAddDialog" title="新增市场情报" width="600px">
      <el-form :model="addForm" label-width="100px" :rules="addRules" ref="addFormRef">
        <el-form-item label="标题" prop="title">
          <el-input v-model="addForm.title" placeholder="请输入情报标题" />
        </el-form-item>
        <el-form-item label="内容" prop="content">
          <el-input
            v-model="addForm.content"
            type="textarea"
            :rows="4"
            placeholder="请输入情报内容"
          />
        </el-form-item>
        <el-form-item label="地区" prop="region">
          <el-select v-model="addForm.region" placeholder="选择地区">
            <el-option
              v-for="region in regions"
              :key="region"
              :label="region"
              :value="region"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="类型" prop="source_type">
          <el-select v-model="addForm.source_type" placeholder="选择类型">
            <el-option label="行业新闻" value="news" />
            <el-option label="政策变化" value="policy" />
            <el-option label="竞品动态" value="competitor" />
          </el-select>
        </el-form-item>
        <el-form-item label="来源" prop="source">
          <el-input v-model="addForm.source" placeholder="请输入情报来源" />
        </el-form-item>
        <el-form-item label="URL">
          <el-input v-model="addForm.url" placeholder="请输入相关链接（可选）" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="submitAdd">确定</el-button>
      </template>
    </el-dialog>

    <!-- AI分析对话框 -->
    <el-dialog v-model="showAnalyzeDialog" title="AI市场分析" width="600px">
      <el-form :model="analyzeForm" label-width="100px">
        <el-form-item label="目标地区" prop="region">
          <el-select v-model="analyzeForm.region" placeholder="选择要分析的地区">
            <el-option
              v-for="region in regions"
              :key="region"
              :label="region"
              :value="region"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="AI模型">
          <el-select v-model="analyzeForm.ai_model" placeholder="选择AI模型">
            <!-- 国内免费大模型 -->
            <el-option-group label="国内免费大模型">
              <el-option label="智谱AI GLM-4" value="glm-4" />
              <el-option label="百度文心一言ERNIE" value="ernie" />
              <el-option label="阿里通义千问Qwen" value="qwen" />
            </el-option-group>
            <!-- ChatGPT系列 -->
            <el-option-group label="ChatGPT系列">
              <el-option label="GPT-5.2 Instant" value="gpt-5.2-instant" />
              <el-option label="GPT-4o" value="gpt-4o" />
              <el-option label="GPT-4o Mini" value="gpt-4o-mini" />
              <el-option label="GPT-3.5 Turbo" value="gpt-3.5-turbo" />
            </el-option-group>
            <!-- Google Gemini系列 -->
            <el-option-group label="Google Gemini系列">
              <el-option label="Gemini 3 Flash" value="gemini-3-flash" />
              <el-option label="Gemini Pro" value="gemini-pro" />
            </el-option-group>
            <!-- Anthropic系列 -->
            <el-option-group label="Anthropic系列">
              <el-option label="Claude 3.5 Sonnet" value="claude-3-5-sonnet" />
              <el-option label="Claude 3 Haiku" value="claude-3-haiku" />
            </el-option-group>
          </el-select>
        </el-form-item>
        <el-form-item label="自定义提示">
          <el-input
            v-model="analyzeForm.custom_prompt"
            type="textarea"
            :rows="3"
            placeholder="输入自定义分析提示词（可选）"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAnalyzeDialog = false">取消</el-button>
        <el-button type="primary" @click="submitAnalyze" :loading="analyzing">
          开始分析
        </el-button>
      </template>
    </el-dialog>

    <!-- 报告详情对话框 -->
    <el-dialog v-model="showReportDialog" title="分析报告详情" width="800px">
      <div v-if="currentReport" class="report-detail">
        <h3>{{ currentReport.region }} - 市场趋势分析报告</h3>
        <el-divider />
        
        <div class="report-section-content">
          <h4>趋势分析</h4>
          <p>{{ currentReport.trend_analysis }}</p>
        </div>
        
        <div class="report-section-content">
          <h4>行动建议</h4>
          <p>{{ currentReport.action_recommendations }}</p>
        </div>
        
        <div class="report-section-content">
          <h4>风险评估</h4>
          <p>{{ currentReport.risk_assessment }}</p>
        </div>
        
        <div class="report-section-content">
          <h4>机会识别</h4>
          <p>{{ currentReport.opportunities }}</p>
        </div>
        
        <div class="report-meta">
          <p><strong>AI模型:</strong> {{ currentReport.ai_model }}</p>
          <p><strong>生成时间:</strong> {{ formatDate(currentReport.created_at) }}</p>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, nextTick, watch } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import * as echarts from 'echarts'
import {
  Search,
  Plus,
  TrendCharts,
  Document,
  News,
  Warning,
  Aim
} from '@element-plus/icons-vue'
import { marketApi } from '@/api/market'

const router = useRouter()

// 统计数据
const marketStats = ref([
  { label: '情报总数', value: 0, icon: 'Document', color: '#409EFF' },
  { label: '行业新闻', value: 0, icon: 'News', color: '#67C23A' },
  { label: '政策变化', value: 0, icon: 'Warning', color: '#E6A23C' },
  { label: '竞品动态', value: 0, icon: 'Aim', color: '#F56C6C' }
])

// 地区列表
const regions = ref<string[]>([])

// 筛选表单
const filterForm = reactive({
  region: '',
  sourceType: '',
  days: 30
})

// 视图模式
const viewMode = ref('list')

// 加载状态
const loading = ref(false)
const analyzing = ref(false)

// 数据列表
const intelligenceList = ref<any[]>([])
const reports = ref<any[]>([])

// 分页
const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
})

// 对话框显示状态
const showAddDialog = ref(false)
const showAnalyzeDialog = ref(false)
const showReportDialog = ref(false)

// 当前报告
const currentReport = ref<any>(null)

// 新增表单
const addForm = reactive({
  title: '',
  content: '',
  region: '',
  source_type: '',
  source: '',
  url: ''
})

const addFormRef = ref()
const addRules = {
  title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
  content: [{ required: true, message: '请输入内容', trigger: 'blur' }],
  region: [{ required: true, message: '请选择地区', trigger: 'change' }],
  source_type: [{ required: true, message: '请选择类型', trigger: 'change' }],
  source: [{ required: true, message: '请输入来源', trigger: 'blur' }]
}

// 分析表单
const analyzeForm = reactive({
  region: '',
  ai_model: 'gpt-4o',
  custom_prompt: ''
})

// 图表引用
const typeChartRef = ref<HTMLElement>()
const regionChartRef = ref<HTMLElement>()
const trendChartRef = ref<HTMLElement>()

let typeChart: echarts.ECharts | null = null
let regionChart: echarts.ECharts | null = null
let trendChart: echarts.ECharts | null = null

// 获取地区列表
const fetchRegions = async () => {
  try {
    const res: any = await marketApi.getRegions()
    regions.value = res
  } catch (error) {
    console.error('获取地区列表失败', error)
  }
}

// 获取情报列表
const fetchIntelligence = async () => {
  loading.value = true
  try {
    const res: any = await marketApi.getIntelligence({
      region: filterForm.region,
      source_type: filterForm.sourceType,
      days: filterForm.days
    })
    intelligenceList.value = res.items || res
    pagination.total = res.total || res.length
    
    // 更新统计数据
    updateStats(res.items || res)
  } catch (error) {
    ElMessage.error('获取情报列表失败')
  } finally {
    loading.value = false
  }
}

// 更新统计数据
const updateStats = (data: any[]) => {
  marketStats.value[0].value = data.length
  marketStats.value[1].value = data.filter(i => i.source_type === 'news').length
  marketStats.value[2].value = data.filter(i => i.source_type === 'policy').length
  marketStats.value[3].value = data.filter(i => i.source_type === 'competitor').length
}

// 获取报告列表
const fetchReports = async () => {
  try {
    const res: any = await marketApi.getReports({
      region: filterForm.region,
      days: filterForm.days
    })
    reports.value = res
  } catch (error) {
    console.error('获取报告列表失败', error)
  }
}

// 重置筛选
const resetFilter = () => {
  filterForm.region = ''
  filterForm.sourceType = ''
  filterForm.days = 30
  fetchIntelligence()
}

// 提交新增
const submitAdd = async () => {
  addFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      try {
        await marketApi.createIntelligence(addForm)
        ElMessage.success('新增成功')
        showAddDialog.value = false
        fetchIntelligence()
        // 重置表单
        addForm.title = ''
        addForm.content = ''
        addForm.region = ''
        addForm.source_type = ''
        addForm.source = ''
        addForm.url = ''
      } catch (error) {
        ElMessage.error('新增失败')
      }
    }
  })
}

// 提交分析
const submitAnalyze = async () => {
  if (!analyzeForm.region) {
    ElMessage.warning('请选择目标地区')
    return
  }
  
  analyzing.value = true
  try {
    const res: any = await marketApi.analyzeMarket(analyzeForm)
    ElMessage.success('分析完成')
    showAnalyzeDialog.value = false
    fetchReports()
    // 显示报告
    currentReport.value = res
    showReportDialog.value = true
  } catch (error) {
    ElMessage.error('分析失败')
  } finally {
    analyzing.value = false
  }
}

// 删除情报
const deleteIntelligence = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要删除这条情报吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await marketApi.deleteIntelligence(row.id)
    ElMessage.success('删除成功')
    fetchIntelligence()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

// 查看详情
const viewDetail = (row: any) => {
  ElMessage.info(`查看详情: ${row.title}`)
}

// 查看报告
const viewReport = (report: any) => {
  currentReport.value = report
  showReportDialog.value = true
}

// 获取类型标签
const getTypeTag = (type: string) => {
  const map: Record<string, string> = {
    news: 'primary',
    policy: 'warning',
    competitor: 'danger'
  }
  return map[type] || 'info'
}

// 获取类型标签文本
const getTypeLabel = (type: string) => {
  const map: Record<string, string> = {
    news: '行业新闻',
    policy: '政策变化',
    competitor: '竞品动态'
  }
  return map[type] || type
}

// 格式化日期
const formatDate = (date: string) => {
  if (!date) return '-'
  return new Date(date).toLocaleString('zh-CN')
}



// 初始化图表
const initCharts = () => {
  if (viewMode.value !== 'chart') return
  
  nextTick(() => {
    // 类型分布图
    if (typeChartRef.value) {
      typeChart = echarts.init(typeChartRef.value)
      const typeData = [
        { value: intelligenceList.value.filter(i => i.source_type === 'news').length, name: '行业新闻' },
        { value: intelligenceList.value.filter(i => i.source_type === 'policy').length, name: '政策变化' },
        { value: intelligenceList.value.filter(i => i.source_type === 'competitor').length, name: '竞品动态' }
      ]
      typeChart.setOption({
        backgroundColor: 'transparent',
        tooltip: { 
          trigger: 'item',
          textStyle: { color: '#fff' }
        },
        series: [{
          type: 'pie',
          radius: '60%',
          data: typeData,
          itemStyle: {
            borderRadius: 4,
            borderColor: 'var(--bg-tertiary)',
            borderWidth: 2
          },
          label: {
            color: 'var(--text-light)'
          },
          labelLine: {
            lineStyle: {
              color: 'var(--text-secondary)'
            }
          },
          emphasis: {
            itemStyle: {
              shadowBlur: 10,
              shadowOffsetX: 0,
              shadowColor: 'rgba(255, 215, 0, 0.5)'
            }
          }
        }]
      })
    }
    
    // 地区分布图
    if (regionChartRef.value) {
      regionChart = echarts.init(regionChartRef.value)
      const regionData = regions.value.map(r => ({
        name: r,
        value: intelligenceList.value.filter(i => i.region === r).length
      }))
      regionChart.setOption({
        backgroundColor: 'transparent',
        tooltip: { 
          trigger: 'axis',
          textStyle: { color: '#fff' }
        },
        xAxis: { 
          type: 'category', 
          data: regionData.map(d => d.name),
          axisLine: { lineStyle: { color: 'var(--text-secondary)' } },
          axisLabel: { color: 'var(--text-light)' }
        },
        yAxis: { 
          type: 'value',
          axisLine: { lineStyle: { color: 'var(--text-secondary)' } },
          axisLabel: { color: 'var(--text-light)' },
          splitLine: { lineStyle: { color: 'rgba(255, 255, 255, 0.1)' } }
        },
        series: [{
          type: 'bar',
          data: regionData.map(d => d.value),
          itemStyle: {
            color: 'var(--accent-yellow)',
            borderRadius: [4, 4, 0, 0]
          },
          emphasis: {
            itemStyle: {
              color: '#ffed4e',
              shadowBlur: 10,
              shadowOffsetX: 0,
              shadowColor: 'rgba(255, 215, 0, 0.5)'
            }
          }
        }]
      })
    }
    
    // 趋势图
    if (trendChartRef.value) {
      trendChart = echarts.init(trendChartRef.value)
      // 按日期分组统计
      const dateMap = new Map()
      intelligenceList.value.forEach(item => {
        const date = new Date(item.created_at).toLocaleDateString('zh-CN')
        dateMap.set(date, (dateMap.get(date) || 0) + 1)
      })
      const dates = Array.from(dateMap.keys()).sort()
      const values = dates.map(d => dateMap.get(d))
      
      trendChart.setOption({
        backgroundColor: 'transparent',
        tooltip: { 
          trigger: 'axis',
          textStyle: { color: '#fff' }
        },
        xAxis: { 
          type: 'category', 
          data: dates,
          axisLine: { lineStyle: { color: 'var(--text-secondary)' } },
          axisLabel: { color: 'var(--text-light)' }
        },
        yAxis: { 
          type: 'value',
          axisLine: { lineStyle: { color: 'var(--text-secondary)' } },
          axisLabel: { color: 'var(--text-light)' },
          splitLine: { lineStyle: { color: 'rgba(255, 255, 255, 0.1)' } }
        },
        series: [{
          type: 'line',
          data: values,
          smooth: true,
          lineStyle: {
            color: 'var(--accent-yellow)',
            width: 2
          },
          symbol: 'circle',
          symbolSize: 8,
          itemStyle: {
            color: 'var(--accent-yellow)',
            borderColor: 'var(--bg-tertiary)',
            borderWidth: 2
          },
          emphasis: {
            symbolSize: 12,
            itemStyle: {
              color: '#ffed4e',
              shadowBlur: 10,
              shadowOffsetX: 0,
              shadowColor: 'rgba(255, 215, 0, 0.8)'
            }
          }
        }]
      })
    }
  })
}

// 监听视图模式变化
watch(viewMode, (newVal) => {
  if (newVal === 'chart') {
    initCharts()
  }
})

// 监听数据变化
watch(intelligenceList, () => {
  if (viewMode.value === 'chart') {
    initCharts()
  }
})

onMounted(() => {
  fetchRegions()
  fetchIntelligence()
  fetchReports()
})
</script>

<style scoped lang="scss">
.market-container {
  padding: 0;
}

.page-title {
  font-size: 28px;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: var(--spacing-xl);
  padding: 0;
}

.stats-row {
  margin-bottom: var(--spacing-xl);
}

.stat-card {
  background-color: var(--bg-card);
  border-radius: var(--border-radius-md);
  padding: var(--spacing-lg);
  box-shadow: var(--shadow-md);
  transition: all var(--transition-normal);
  display: flex;
  align-items: center;
  gap: var(--spacing-lg);
  
  &:hover {
    box-shadow: var(--shadow-lg);
    transform: translateY(-2px);
  }
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: var(--border-radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: rgba(255, 215, 0, 0.1);
  color: var(--accent-yellow);
  font-size: 24px;
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 28px;
  font-weight: 700;
  color: var(--accent-yellow);
  margin-bottom: var(--spacing-xs);
}

.stat-label {
  font-size: 14px;
  color: var(--text-light);
}

.filter-section {
  background-color: var(--bg-secondary);
  border-radius: var(--border-radius-md);
  padding: var(--spacing-lg);
  margin-bottom: var(--spacing-xl);
  box-shadow: var(--shadow-sm);
  
  .filter-form {
    margin-bottom: var(--spacing-lg);
  }
  
  .action-buttons {
    display: flex;
    gap: var(--spacing-md);
    padding-top: var(--spacing-md);
    border-top: 1px solid var(--border-light);
  }
}

.list-section {
  margin-bottom: var(--spacing-xl);
  
  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: var(--spacing-lg);
  }
  
  .section-title {
    font-size: 20px;
    font-weight: 600;
    color: var(--text-primary);
    margin: 0;
  }
  
  .view-mode-toggle {
    .el-radio-button__orig-radio:checked + .el-radio-button__inner {
      background-color: var(--accent-yellow);
      border-color: var(--accent-yellow);
      color: var(--text-primary);
    }
  }
  
  .list-view {
    background-color: var(--bg-primary);
    border-radius: var(--border-radius-md);
    padding: var(--spacing-lg);
    box-shadow: var(--shadow-sm);
    
    .intelligence-table {
      width: 100%;
      margin-bottom: var(--spacing-lg);
      
      .el-table__header-wrapper th {
        background-color: var(--bg-secondary);
        color: var(--text-primary);
        font-weight: 600;
      }
      
      .el-table__body-wrapper tr:hover > td {
        background-color: rgba(255, 215, 0, 0.05);
      }
    }
  }
}

.pagination {
  margin-top: var(--spacing-lg);
  display: flex;
  justify-content: flex-end;
  
  .el-pagination__sizes .el-input__wrapper {
    border-color: var(--border-light);
  }
  
  .el-pagination__button:hover {
    color: var(--accent-yellow);
  }
  
  .el-pager li:hover {
    color: var(--accent-yellow);
  }
  
  .el-pager li.active {
    background-color: var(--accent-yellow);
    color: var(--text-primary);
  }
}

.chart-view {
  .chart-card {
    background-color: var(--bg-tertiary);
    border-radius: var(--border-radius-md);
    padding: var(--spacing-lg);
    box-shadow: var(--shadow-md);
    margin-bottom: var(--spacing-lg);
  }
  
  .chart-title {
    font-size: 16px;
    font-weight: 600;
    color: var(--text-light);
    margin-bottom: var(--spacing-md);
    text-align: center;
  }
  
  .chart-container {
    height: 320px;
  }
  
  .trend-row {
    margin-top: var(--spacing-lg);
    
    .chart-container {
      height: 380px;
    }
  }
}

.report-section {
  margin-bottom: var(--spacing-xl);
  
  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: var(--spacing-lg);
  }
  
  .section-title {
    font-size: 20px;
    font-weight: 600;
    color: var(--text-primary);
    margin: 0;
  }
  
  .report-timeline {
    .el-timeline-item {
      padding-bottom: var(--spacing-xl);
      
      .el-timeline-item__node {
        background-color: var(--accent-yellow);
        border: none;
      }
    }
  }
}

.report-card {
  background-color: var(--bg-card);
  border-radius: var(--border-radius-md);
  padding: var(--spacing-lg);
  box-shadow: var(--shadow-md);
  transition: all var(--transition-normal);
  
  &:hover {
    box-shadow: var(--shadow-lg);
    transform: translateY(-2px);
  }
  
  .report-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: var(--spacing-md);
    
    h4 {
      margin: 0;
      color: var(--text-light);
      font-weight: 600;
    }
  }
  
  .report-content {
    color: var(--text-light);
    font-size: 14px;
    line-height: 1.6;
    margin-bottom: var(--spacing-md);
    
    p {
      margin: var(--spacing-xs) 0;
    }
  }
  
  .report-actions {
    display: flex;
    justify-content: flex-end;
  }
}

.report-detail {
  h3 {
    margin-top: 0;
    color: var(--text-primary);
    font-weight: 600;
  }
  
  .report-section-content {
    margin-bottom: var(--spacing-xl);
    
    h4 {
      color: var(--accent-yellow);
      margin-bottom: var(--spacing-md);
      font-weight: 600;
    }
    
    p {
      line-height: 1.8;
      color: var(--text-secondary);
      margin: 0;
    }
  }
  
  .report-meta {
    background-color: var(--bg-secondary);
    padding: var(--spacing-lg);
    border-radius: var(--border-radius-md);
    margin-top: var(--spacing-xl);
    
    p {
      margin: var(--spacing-xs) 0;
      color: var(--text-secondary);
    }
  }
}

// 响应式设计
@media (max-width: 768px) {
  .stats-row {
    .el-col {
      width: 100% !important;
      margin-bottom: var(--spacing-lg);
    }
  }
  
  .chart-view {
    .el-col {
      width: 100% !important;
      margin-bottom: var(--spacing-lg);
    }
  }
  
  .filter-section {
    .filter-form {
      .el-form-item {
        margin-bottom: var(--spacing-md);
      }
    }
    
    .action-buttons {
      flex-direction: column;
    }
  }
}

// 4K分辨率优化
@media (min-width: 3840px) {
  .page-title {
    font-size: 36px;
  }
  
  .stat-card {
    padding: var(--spacing-xl);
    
    .stat-value {
      font-size: 36px;
    }
    
    .stat-label {
      font-size: 16px;
    }
  }
  
  .chart-container {
    height: 400px !important;
  }
  
  .trend-row {
    .chart-container {
      height: 480px !important;
    }
  }
}
</style>
