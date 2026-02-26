<template>
  <div class="sentiment-container">
    <h1 class="page-title">舆情分析</h1>

    <!-- 统计卡片 -->
    <el-row :gutter="20" class="stats-row">
      <el-col :span="6" v-for="stat in analysisStats" :key="stat.label">
        <el-card shadow="hover">
          <div class="stat-item">
            <div class="stat-icon" :style="{ backgroundColor: stat.color }">
              <el-icon :size="24">
                <component :is="stat.icon" />
              </el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stat.value }}</div>
              <div class="stat-label">{{ stat.label }}</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 筛选和操作 -->
    <el-card class="filter-card">
      <el-form :inline="true" :model="filterForm">
        <el-form-item label="地区">
          <el-select v-model="filterForm.region" placeholder="选择地区" clearable>
            <el-option v-for="region in regions" :key="region" :label="region" :value="region" />
          </el-select>
        </el-form-item>
        <el-form-item label="平台">
          <el-select v-model="filterForm.platform" placeholder="选择平台" clearable>
            <el-option v-for="platform in allPlatforms" :key="platform" :label="platform" :value="platform" />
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
          <el-button type="primary" @click="fetchData">
            <el-icon>
              <Search />
            </el-icon>查询
          </el-button>
          <el-button @click="resetFilter">重置</el-button>
        </el-form-item>
      </el-form>

      <div class="action-buttons">
        <el-button type="success" @click="showAddDialog = true">
          <el-icon>
            <Plus />
          </el-icon>新增数据
        </el-button>
        <el-button type="warning" @click="showUploadDialog = true">
          <el-icon>
            <Upload />
          </el-icon>批量导入
        </el-button>
        <el-button type="primary" @click="showAnalyzeDialog = true" :disabled="selectedData.length === 0">
          <el-icon>
            <DataAnalysis />
          </el-icon>AI分析 ({{ selectedData.length }})
        </el-button>
      </div>
    </el-card>

    <!-- 数据列表 -->
    <el-card class="list-card">
      <template #header>
        <div class="card-header">
          <span>AI分析数据列表</span>
          <el-radio-group v-model="viewMode" size="small">
            <el-radio-button value="list">列表</el-radio-button>
            <el-radio-button value="dashboard">仪表盘</el-radio-button>
          </el-radio-group>
        </div>
      </template>

      <!-- 列表视图 -->
      <div v-if="viewMode === 'list'">
        <el-table :data="analysisDataList" v-loading="loading" @selection-change="handleSelectionChange">
          <el-table-column type="selection" width="55" />
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="content" label="内容" min-width="300" show-overflow-tooltip />
          <el-table-column prop="platform" label="平台" width="120">
            <template #default="{ row }">
              <el-tag size="small" :type="getPlatformType(row.platform)">{{ row.platform }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="region" label="地区" width="100">
            <template #default="{ row }">
              <el-tag size="small">{{ row.region }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="author" label="作者" width="120" show-overflow-tooltip />
          <el-table-column prop="engagement_score" label="互动分" width="100">
            <template #default="{ row }">
              <el-rate v-model="row.engagement_score" disabled :max="5" />
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="时间" width="180">
            <template #default="{ row }">
              {{ formatDate(row.created_at) }}
            </template>
          </el-table-column>
          <el-table-column label="分析状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.has_analysis ? 'success' : 'info'" size="small">
                {{ row.has_analysis ? '已分析' : '未分析' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="viewDetail(row)">查看</el-button>
              <el-button type="danger" size="small" @click="deleteData(row)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>

        <!-- 分页 -->
        <el-pagination class="pagination" v-model:current-page="pagination.page" v-model:page-size="pagination.pageSize"
          :total="pagination.total" :page-sizes="[10, 20, 50, 100]" layout="total, sizes, prev, pager, next"
          @size-change="fetchData" @current-change="fetchData" />
      </div>

      <!-- 仪表盘视图 -->
      <div v-else class="dashboard-view">
        <el-row :gutter="20">
          <el-col :span="8">
            <el-card>
              <template #header>整体情感得分</template>
              <div class="score-display">
                <div class="score-value" :style="{ color: getScoreColor(dashboardData.overall_score) }">
                  {{ dashboardData.overall_score?.toFixed(2) || '0.00' }}
                </div>
                <div class="score-label">{{ getScoreLabel(dashboardData.overall_score) }}</div>
              </div>
            </el-card>
          </el-col>
          <el-col :span="16">
            <el-card>
              <template #header>维度分析</template>
              <div ref="aspectChartRef" class="chart-container"></div>
            </el-card>
          </el-col>
        </el-row>

        <el-row :gutter="20" class="chart-row">
          <el-col :span="12">
            <el-card>
              <template #header>品牌对比</template>
              <div ref="brandChartRef" class="chart-container"></div>
            </el-card>
          </el-col>
          <el-col :span="12">
            <el-card>
              <template #header>趋势分析</template>
              <div ref="trendChartRef" class="chart-container"></div>
            </el-card>
          </el-col>
        </el-row>
      </div>
    </el-card>

    <!-- 新增数据对话框 -->
    <el-dialog v-model="showAddDialog" title="新增数据" width="600px">
      <el-form :model="addForm" label-width="100px" :rules="addRules" ref="addFormRef">
        <el-form-item label="内容" prop="content">
          <el-input v-model="addForm.content" type="textarea" :rows="4" placeholder="请输入分析内容" />
        </el-form-item>
        <el-form-item label="平台" prop="platform">
          <el-select v-model="addForm.platform" placeholder="选择平台">
            <el-option v-for="platform in allPlatforms" :key="platform" :label="platform" :value="platform" />
          </el-select>
        </el-form-item>
        <el-form-item label="地区" prop="region">
          <el-select v-model="addForm.region" placeholder="选择地区">
            <el-option v-for="region in regions" :key="region" :label="region" :value="region" />
          </el-select>
        </el-form-item>
        <el-form-item label="作者">
          <el-input v-model="addForm.author" placeholder="请输入作者（可选）" />
        </el-form-item>
        <el-form-item label="链接">
          <el-input v-model="addForm.post_url" placeholder="请输入帖子链接（可选）" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="submitAdd">确定</el-button>
      </template>
    </el-dialog>

    <!-- 批量导入对话框 -->
    <el-dialog v-model="showUploadDialog" title="批量导入数据" width="500px">
      <el-form :model="uploadForm" label-width="100px">
        <el-form-item label="平台">
          <el-select v-model="uploadForm.platform" placeholder="选择数据来源平台">
            <el-option v-for="platform in allPlatforms" :key="platform" :label="platform" :value="platform" />
          </el-select>
        </el-form-item>
        <el-form-item label="地区">
          <el-select v-model="uploadForm.region" placeholder="选择地区">
            <el-option v-for="region in regions" :key="region" :label="region" :value="region" />
          </el-select>
        </el-form-item>
        <el-form-item label="文件">
          <el-upload class="upload-demo" drag action="#" :auto-upload="false" :on-change="handleFileChange"
            accept=".csv,.xlsx,.xls">
            <el-icon class="el-icon--upload">
              <Upload />
            </el-icon>
            <div class="el-upload__text">
              拖拽文件到此处或 <em>点击上传</em>
            </div>
            <template #tip>
              <div class="el-upload__tip">
                支持 Excel/CSV 格式文件
              </div>
            </template>
          </el-upload>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showUploadDialog = false">取消</el-button>
        <el-button type="primary" @click="submitUpload" :loading="uploading">导入</el-button>
      </template>
    </el-dialog>

    <!-- AI分析对话框 -->
    <el-dialog v-model="showAnalyzeDialog" title="AI分析" width="600px">
      <el-form :model="analyzeForm" label-width="100px">
        <el-form-item label="分析维度">
          <el-select v-model="analyzeForm.aspects" multiple placeholder="选择分析维度（可选）">
            <el-option label="稳定性" value="稳定性" />
            <el-option label="外观" value="外观" />
            <el-option label="维护便利性" value="维护便利性" />
            <el-option label="价格" value="价格" />
            <el-option label="服务" value="服务" />
          </el-select>
        </el-form-item>
        <el-form-item label="使用AI">
          <el-switch v-model="analyzeForm.use_ai" active-text="是" inactive-text="否" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAnalyzeDialog = false">取消</el-button>
        <el-button type="primary" @click="submitAnalyze" :loading="analyzing">
          开始分析
        </el-button>
      </template>
    </el-dialog>

    <!-- 详情对话框 -->
    <el-dialog v-model="showDetailDialog" title="分析详情" width="700px">
      <div v-if="currentData" class="detail-content">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="ID">{{ currentData.id }}</el-descriptions-item>
          <el-descriptions-item label="平台">
            <el-tag>{{ currentData.platform }}</el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="地区">{{ currentData.region }}</el-descriptions-item>
          <el-descriptions-item label="作者">{{ currentData.author || '-' }}</el-descriptions-item>
          <el-descriptions-item label="互动分">
            <el-rate v-model="currentData.engagement_score" disabled :max="5" />
          </el-descriptions-item>
          <el-descriptions-item label="时间">{{ formatDate(currentData.created_at) }}</el-descriptions-item>
        </el-descriptions>

        <div class="content-section">
          <h4>内容</h4>
          <p>{{ currentData.content }}</p>
        </div>

        <div v-if="currentData.analysis" class="analysis-section">
          <h4>AI分析结果</h4>
          <el-descriptions :column="1" border>
            <el-descriptions-item label="整体分析">
              <el-tag :type="getAnalysisType(currentData.analysis.overall_sentiment)">
                {{ currentData.analysis.overall_sentiment?.toFixed(2) }}
              </el-tag>
            </el-descriptions-item>
            <el-descriptions-item label="维度得分">
              <div v-for="(score, aspect) in currentData.analysis.aspect_scores" :key="aspect">
                {{ aspect }}: {{ score.toFixed(2) }}
              </div>
            </el-descriptions-item>
            <el-descriptions-item label="提及品牌">
              <el-tag v-for="brand in currentData.analysis.mentioned_brands" :key="brand" size="small" class="brand-tag">
                {{ brand }}
              </el-tag>
            </el-descriptions-item>
            <el-descriptions-item label="摘要">
              {{ currentData.analysis.summary }}
            </el-descriptions-item>
          </el-descriptions>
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
  DataAnalysis
} from '@element-plus/icons-vue'
import { aiAnalysisApi } from '@/api/sentiment'

const router = useRouter()

// 统计数据
const analysisStats = ref([
  { label: '数据总数', value: 0, icon: 'ChatDotRound', color: '#409EFF' },
  { label: '已分析', value: 0, icon: 'DataAnalysis', color: '#67C23A' },
  { label: '海外平台', value: 0, icon: 'Platform', color: '#E6A23C' },
  { label: '国内平台', value: 0, icon: 'User', color: '#F56C6C' }
])

// 地区列表
const regions = ref<string[]>([])

// 平台列表
const allPlatforms = ref<string[]>([])

// 筛选表单
const filterForm = reactive({
  region: '',
  platform: '',
  days: 7
})

// 视图模式
const viewMode = ref('list')

// 加载状态
const loading = ref(false)
const analyzing = ref(false)
const uploading = ref(false)

// 数据列表
const analysisDataList = ref<any[]>([])
const selectedData = ref<any[]>([])

// 仪表盘数据
const dashboardData = ref<any>({})

// 分页
const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
})

// 对话框显示状态
const showAddDialog = ref(false)
const showUploadDialog = ref(false)
const showAnalyzeDialog = ref(false)
const showDetailDialog = ref(false)

// 当前数据
const currentData = ref<any>(null)

// 新增表单
const addForm = reactive({
  content: '',
  platform: '',
  region: '',
  author: '',
  post_url: ''
})

const addFormRef = ref()
const addRules = {
  content: [{ required: true, message: '请输入内容', trigger: 'blur' }],
  platform: [{ required: true, message: '请选择平台', trigger: 'change' }],
  region: [{ required: true, message: '请选择地区', trigger: 'change' }]
}

// 上传表单
const uploadForm = reactive({
  platform: '',
  region: ''
})

const uploadFile = ref<File | null>(null)

// 分析表单
const analyzeForm = reactive({
  aspects: [] as string[],
  use_ai: true
})

// 图表引用
const aspectChartRef = ref<HTMLElement>()
const brandChartRef = ref<HTMLElement>()
const trendChartRef = ref<HTMLElement>()

let aspectChart: echarts.ECharts | null = null
let brandChart: echarts.ECharts | null = null
let trendChart: echarts.ECharts | null = null

// 获取平台列表
const fetchPlatforms = async () => {
  try {
    const res: any = await aiAnalysisApi.getPlatforms()
    allPlatforms.value = [...res.overseas, ...res.domestic]
  } catch (error) {
    console.error('获取平台列表失败', error)
  }
}

// 获取地区列表
const fetchRegions = async () => {
  try {
    const res: any = await aiAnalysisApi.getRegions()
    regions.value = res
  } catch (error) {
    console.error('获取地区列表失败', error)
  }
}

// 获取分析数据
const fetchData = async () => {
  loading.value = true
  try {
    const res: any = await aiAnalysisApi.getAnalysisData({
      platform: filterForm.platform,
      region: filterForm.region,
      days: filterForm.days
    })
    analysisDataList.value = res.items || res
    pagination.total = res.total || res.length

    // 更新统计数据
    updateStats(res.items || res)
  } catch (error) {
    ElMessage.error('获取数据失败')
  } finally {
    loading.value = false
  }
}

// 更新统计数据
const updateStats = (data: any[]) => {
  analysisStats.value[0].value = data.length
  analysisStats.value[1].value = data.filter((d: any) => d.has_analysis).length
  analysisStats.value[2].value = data.filter((d: any) =>
    ['Google News', 'Instagram', 'Facebook', 'TikTok'].includes(d.platform)
  ).length
  analysisStats.value[3].value = data.filter((d: any) =>
    ['小红书', '抖音', '知乎'].includes(d.platform)
  ).length
}

// 获取仪表盘数据
const fetchDashboard = async () => {
  if (!filterForm.region) return

  try {
    const res: any = await aiAnalysisApi.getDashboard({
      region: filterForm.region,
      platform: filterForm.platform,
      days: filterForm.days
    })
    dashboardData.value = res
    initCharts()
  } catch (error) {
    console.error('获取仪表盘数据失败', error)
  }
}

// 重置筛选
const resetFilter = () => {
  filterForm.region = ''
  filterForm.platform = ''
  filterForm.days = 7
  fetchData()
}

// 提交新增
const submitAdd = async () => {
  addFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      try {
          await aiAnalysisApi.createAnalysisData(addForm)
          ElMessage.success('新增成功')
          showAddDialog.value = false
          fetchData()
          // 重置表单
          addForm.content = ''
          addForm.platform = ''
          addForm.region = ''
          addForm.author = ''
          addForm.post_url = ''
        } catch (error) {
          ElMessage.error('新增失败')
        }
    }
  })
}

// 文件选择
const handleFileChange = (file: any) => {
  uploadFile.value = file.raw
}

// 提交上传
const submitUpload = async () => {
  if (!uploadFile.value) {
    ElMessage.warning('请选择文件')
    return
  }
  if (!uploadForm.platform || !uploadForm.region) {
    ElMessage.warning('请选择平台和地区')
    return
  }

  uploading.value = true
  try {
    const formData = new FormData()
    formData.append('file', uploadFile.value)
    await aiAnalysisApi.uploadFile(formData, uploadForm.platform, uploadForm.region)
    ElMessage.success('导入成功')
    showUploadDialog.value = false
    fetchData()
  } catch (error) {
    ElMessage.error('导入失败')
  } finally {
    uploading.value = false
  }
}

// 提交分析
const submitAnalyze = async () => {
  if (selectedData.value.length === 0) {
    ElMessage.warning('请选择要分析的数据')
    return
  }

  analyzing.value = true
  try {
    const dataIds = selectedData.value.map(d => d.id)
    await aiAnalysisApi.analyzeData({
      data_ids: dataIds,
      aspects: analyzeForm.aspects,
      use_ai: analyzeForm.use_ai
    })
    ElMessage.success('分析完成')
    showAnalyzeDialog.value = false
    fetchData()
  } catch (error) {
    ElMessage.error('分析失败')
  } finally {
    analyzing.value = false
  }
}

// 删除数据
const deleteData = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要删除这条数据吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await aiAnalysisApi.deleteAnalysisData(row.id)
    ElMessage.success('删除成功')
    fetchData()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

// 查看详情
const viewDetail = (row: any) => {
  currentData.value = row
  showDetailDialog.value = true
}

// 选择变化
const handleSelectionChange = (selection: any[]) => {
  selectedData.value = selection
}

// 获取平台类型
const getPlatformType = (platform: string) => {
  const overseas = ['Google News', 'Instagram', 'Facebook', 'TikTok']
  return overseas.includes(platform) ? 'warning' : 'success'
}

// 获取分析类型
const getAnalysisType = (score: number) => {
  if (score > 0.3) return 'success'
  if (score < -0.3) return 'danger'
  return 'info'
}

// 获取得分颜色
const getScoreColor = (score: number) => {
  if (score > 0.3) return '#67C23A'
  if (score < -0.3) return '#F56C6C'
  return '#909399'
}

// 获取得分标签
const getScoreLabel = (score: number) => {
  if (score > 0.3) return '正面'
  if (score < -0.3) return '负面'
  return '中性'
}

// 格式化日期
const formatDate = (date: string) => {
  if (!date) return '-'
  return new Date(date).toLocaleString('zh-CN')
}

// 返回
const goBack = () => {
  router.push('/')
}

// 初始化图表
const initCharts = () => {
  if (viewMode.value !== 'dashboard') return

  nextTick(() => {
    // 维度分析图
    if (aspectChartRef.value && dashboardData.value.aspect_breakdown) {
      aspectChart = echarts.init(aspectChartRef.value)
      const aspects = Object.keys(dashboardData.value.aspect_breakdown)
      const scores = Object.values(dashboardData.value.aspect_breakdown)
      aspectChart.setOption({
        tooltip: { trigger: 'axis' },
        radar: {
          indicator: aspects.map((a: string) => ({ name: a, max: 1 }))
        },
        series: [{
          type: 'radar',
          data: [{ value: scores, name: '维度得分' }]
        }]
      })
    }

    // 品牌对比图
    if (brandChartRef.value && dashboardData.value.brand_comparison) {
      brandChart = echarts.init(brandChartRef.value)
      const brands = Object.keys(dashboardData.value.brand_comparison)
      const brandScores = Object.values(dashboardData.value.brand_comparison)
      brandChart.setOption({
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: brands },
        yAxis: { type: 'value', min: -1, max: 1 },
        series: [{
          type: 'bar',
          data: brandScores,
          itemStyle: {
            color: (params: any) => params.value > 0 ? '#67C23A' : '#F56C6C'
          }
        }]
      })
    }

    // 趋势图
    if (trendChartRef.value && dashboardData.value.trend_data) {
      trendChart = echarts.init(trendChartRef.value)
      const trendData = dashboardData.value.trend_data
      trendChart.setOption({
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: trendData.map((t: any) => t.date) },
        yAxis: { type: 'value', min: -1, max: 1 },
        series: [{
          type: 'line',
          data: trendData.map((t: any) => t.score),
          smooth: true,
          areaStyle: {}
        }]
      })
    }
  })
}

// 监听视图模式变化
watch(viewMode, (newVal) => {
  if (newVal === 'dashboard') {
    fetchDashboard()
  }
})

onMounted(() => {
  fetchPlatforms()
  fetchRegions()
  fetchData()
})
</script>

<style scoped lang="scss">
.sentiment-container {
  background-color: #ffffff;
  padding: 20px;
}

.page-title {
  color: #000000;
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 20px;
}

.stats-row {
  margin: 20px 0;
}

.stat-item {
  display: flex;
  align-items: center;
  padding: 10px;
  background-color: #ffffff;
}

.stat-icon {
  width: 50px;
  height: 50px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  margin-right: 15px;
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #000000;
}

.stat-label {
  font-size: 14px;
  color: #666666;
  margin-top: 5px;
}

.filter-card {
  margin-bottom: 20px;
  :deep(.el-card__body) {
    background-color: #ffffff;
  }

  .action-buttons {
    margin-top: 15px;
    padding-top: 15px;
    border-top: 1px solid #e0e0e0;
  }
}

.list-card {
  margin-bottom: 20px;
  :deep(.el-card__body) {
    background-color: #ffffff;
  }
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  color: #000000;
}

.pagination {
  margin-top: 20px;
  justify-content: flex-end;
}

.dashboard-view {
  :deep(.el-card__body) {
    background-color: #ffffff;
  }
  
  .score-display {
    text-align: center;
    padding: 20px;

    .score-value {
      font-size: 48px;
      font-weight: bold;
    }

    .score-label {
      font-size: 16px;
      color: #666666;
      margin-top: 10px;
    }
  }

  .chart-container {
    height: 300px;
  }

  .chart-row {
    margin-top: 20px;
  }
}

.detail-content {
  .content-section {
    margin: 20px 0;

    h4 {
      margin-bottom: 10px;
      color: #000000;
    }

    p {
      line-height: 1.8;
      color: #333333;
      white-space: pre-wrap;
    }
  }

  .analysis-section {
    margin-top: 20px;

    h4 {
      margin-bottom: 10px;
      color: #000000;
    }

    .brand-tag {
      margin-right: 5px;
      margin-bottom: 5px;
    }
  }
}

.upload-demo {
  width: 100%;
}
</style>
