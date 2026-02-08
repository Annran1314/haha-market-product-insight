<template>
  <div class="product-analysis-container">
    <el-page-header title="产品分析" @back="goBack" />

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

    <!-- 功能标签页 -->
    <el-card class="main-card">
      <el-tabs v-model="activeTab" type="border-card">
        <!-- 产品参数对比 -->
        <el-tab-pane label="产品参数对比" name="comparison">
          <div class="comparison-section">
            <div class="comparison-header">
              <h3>HAHA产品与友商产品参数对比</h3>
              <el-button type="primary" @click="showAddComparisonDialog = true">
                <el-icon><Plus /></el-icon>新增对比
              </el-button>
            </div>

            <!-- 对比选择器 -->
            <el-form :inline="true" :model="comparisonForm" class="comparison-form">
              <el-form-item label="HAHA产品">
                <el-select v-model="comparisonForm.hahaProduct" placeholder="选择HAHA产品">
                  <el-option v-for="product in hahaProducts" :key="product.id" :label="product.name" :value="product.id" />
                </el-select>
              </el-form-item>
              <el-form-item label="竞品">
                <el-select v-model="comparisonForm.competitor" placeholder="选择竞品">
                  <el-option v-for="comp in competitorList" :key="comp.id" :label="comp.name" :value="comp.id" />
                </el-select>
              </el-form-item>
              <el-form-item label="竞品产品">
                <el-select v-model="comparisonForm.competitorProduct" placeholder="选择竞品产品">
                  <el-option v-for="product in competitorProducts" :key="product.id" :label="product.name" :value="product.id" />
                </el-select>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="generateComparison">
                  <el-icon><DataAnalysis /></el-icon>生成对比
                </el-button>
              </el-form-item>
            </el-form>

            <!-- 对比结果 -->
            <div v-if="comparisonResult" class="comparison-result">
              <el-row :gutter="20">
                <el-col :span="12">
                  <el-card>
                    <template #header>
                      <div class="product-header">
                        <span class="product-name">HAHA {{ comparisonResult.haha_product_name }}</span>
                        <el-tag type="success">我方产品</el-tag>
                      </div>
                    </template>
                    <div class="product-specs">
                      <div v-for="(spec, key) in comparisonResult.comparison_data.specs" :key="key" class="spec-row">
                        <span class="spec-label">{{ key }}:</span>
                        <span class="spec-value">{{ spec.haha }}</span>
                      </div>
                    </div>
                  </el-card>
                </el-col>
                <el-col :span="12">
                  <el-card>
                    <template #header>
                      <div class="product-header">
                        <span class="product-name">{{ comparisonResult.competitor_product_name }}</span>
                        <el-tag type="danger">竞品</el-tag>
                      </div>
                    </template>
                    <div class="product-specs">
                      <div v-for="(spec, key) in comparisonResult.comparison_data.specs" :key="key" class="spec-row">
                        <span class="spec-label">{{ key }}:</span>
                        <span class="spec-value">{{ spec.competitor }}</span>
                      </div>
                    </div>
                  </el-card>
                </el-col>
              </el-row>

              <!-- 优劣势分析 -->
              <el-row :gutter="20" class="analysis-row">
                <el-col :span="12">
                  <el-card class="advantage-card">
                    <template #header>HAHA优势</template>
                    <ul class="advantage-list">
                      <li v-for="(item, index) in comparisonResult.comparison_data.advantages" :key="index">
                        <el-icon><CircleCheck /></el-icon>
                        {{ item }}
                      </li>
                    </ul>
                  </el-card>
                </el-col>
                <el-col :span="12">
                  <el-card class="disadvantage-card">
                    <template #header>HAHA劣势</template>
                    <ul class="disadvantage-list">
                      <li v-for="(item, index) in comparisonResult.comparison_data.disadvantages" :key="index">
                        <el-icon><Warning /></el-icon>
                        {{ item }}
                      </li>
                    </ul>
                  </el-card>
                </el-col>
              </el-row>

              <!-- 雷达图对比 -->
              <el-card class="chart-card">
                <template #header>多维度对比</template>
                <div ref="radarChartRef" class="radar-chart"></div>
              </el-card>
            </div>
          </div>
        </el-tab-pane>

        <!-- 竞品销售话术应对 -->
        <el-tab-pane label="竞品销售话术应对" name="scripts">
          <div class="scripts-section">
            <div class="scripts-header">
              <h3>竞品销售话术应对策略</h3>
              <el-button type="primary" @click="showAddScriptDialog = true">
                <el-icon><Plus /></el-icon>新增话术
              </el-button>
            </div>

            <!-- 话术列表 -->
            <el-collapse v-model="activeScripts" accordion>
              <el-collapse-item v-for="script in scriptList" :key="script.id" :name="script.id">
                <template #title>
                  <div class="script-title">
                    <span class="competitor-name">{{ script.competitor_name }}</span>
                    <span class="script-topic">{{ script.title }}</span>
                    <el-tag type="info" size="small">
                      话术策略
                    </el-tag>
                  </div>
                </template>

                <div class="script-content">
                  <div class="script-section">
                    <h4>竞品话术</h4>
                    <el-alert :title="script.competitor_script" type="info" :closable="false" />
                  </div>

                  <div class="script-section">
                    <h4>应对策略</h4>
                    <div class="response-strategies">
                      <div class="strategy-item">
                        <div class="strategy-header">
                          <el-tag type="success">推荐策略</el-tag>
                          <span class="strategy-scenario">{{ script.scenario }}</span>
                        </div>
                        <div class="strategy-content">
                          <p><strong>回应话术:</strong> {{ script.response_script }}</p>
                          <p><strong>关键要点:</strong> {{ script.key_points?.join('; ') || '-' }}</p>
                        </div>
                      </div>
                    </div>
                  </div>

                  <div class="script-section">
                    <h4>使用效果</h4>
                    <el-descriptions :column="2" border>
                      <el-descriptions-item label="有效性评分">
                        {{ script.effectiveness_rating }}/5
                      </el-descriptions-item>
                      <el-descriptions-item label="使用次数">
                        {{ script.usage_count }}
                      </el-descriptions-item>
                      <el-descriptions-item label="创建时间" :span="2">
                        {{ formatDate(script.created_at) }}
                      </el-descriptions-item>
                    </el-descriptions>
                  </div>
                </div>
              </el-collapse-item>
            </el-collapse>
          </div>
        </el-tab-pane>

        <!-- 历史对比记录 -->
        <el-tab-pane label="历史记录" name="history">
          <el-table :data="historyList" v-loading="loading">
            <el-table-column prop="id" label="ID" width="80" />
            <el-table-column prop="haha_product" label="HAHA产品" min-width="150" />
            <el-table-column prop="competitor_name" label="竞品" min-width="150" />
            <el-table-column prop="competitor_product" label="竞品产品" min-width="150" />
            <el-table-column prop="created_at" label="创建时间" width="180">
              <template #default="{ row }">
                {{ formatDate(row.created_at) }}
              </template>
            </el-table-column>
            <el-table-column label="操作" width="150" fixed="right">
              <template #default="{ row }">
                <el-button type="primary" size="small" @click="viewHistory(row)">查看</el-button>
                <el-button type="danger" size="small" @click="deleteHistory(row)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>
      </el-tabs>
    </el-card>

    <!-- 新增对比对话框 -->
    <el-dialog v-model="showAddComparisonDialog" title="新增产品对比" width="700px">
      <el-form :model="addComparisonForm" label-width="120px" :rules="comparisonRules" ref="comparisonFormRef">
        <el-form-item label="HAHA产品" prop="haha_product">
          <el-select v-model="addComparisonForm.haha_product" placeholder="选择HAHA产品">
            <el-option v-for="product in hahaProducts" :key="product.id" :label="product.name" :value="product.name" />
          </el-select>
        </el-form-item>
        <el-form-item label="竞品" prop="competitor_name">
          <el-select v-model="addComparisonForm.competitor_name" placeholder="选择竞品">
            <el-option v-for="comp in competitorList" :key="comp.id" :label="comp.name" :value="comp.name" />
          </el-select>
        </el-form-item>
        <el-form-item label="对比维度">
          <el-checkbox-group v-model="addComparisonForm.dimensions">
            <el-checkbox label="价格">价格</el-checkbox>
            <el-checkbox label="功能">功能</el-checkbox>
            <el-checkbox label="稳定性">稳定性</el-checkbox>
            <el-checkbox label="售后">售后</el-checkbox>
            <el-checkbox label="外观">外观</el-checkbox>
            <el-checkbox label="技术">技术</el-checkbox>
          </el-checkbox-group>
        </el-form-item>
        <el-form-item label="AI模型">
          <el-select v-model="addComparisonForm.ai_model" placeholder="选择AI模型">
            <el-option label="GPT-4o" value="gpt-4o" />
            <el-option label="GPT-4o Mini" value="gpt-4o-mini" />
            <el-option label="Claude 3.5 Sonnet" value="claude-3-5-sonnet" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddComparisonDialog = false">取消</el-button>
        <el-button type="primary" @click="submitComparison" :loading="generating">生成对比</el-button>
      </template>
    </el-dialog>

    <!-- 新增话术对话框 -->
    <el-dialog v-model="showAddScriptDialog" title="新增应对话术" width="800px">
      <el-form :model="addScriptForm" label-width="120px" :rules="scriptRules" ref="scriptFormRef">
        <el-form-item label="竞品名称" prop="competitor_name">
          <el-select v-model="addScriptForm.competitor_name" placeholder="选择竞品">
            <el-option v-for="comp in competitorList" :key="comp.id" :label="comp.name" :value="comp.name" />
          </el-select>
        </el-form-item>
        <el-form-item label="话术主题" prop="topic">
          <el-input v-model="addScriptForm.topic" placeholder="例如：价格优势、功能对比" />
        </el-form-item>
        <el-form-item label="话术类型" prop="category">
          <el-radio-group v-model="addScriptForm.category">
            <el-radio label="attack">攻击型（竞品攻击我们）</el-radio>
            <el-radio label="defense">防御型（客户质疑我们）</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="竞品话术" prop="competitor_script">
          <el-input v-model="addScriptForm.competitor_script" type="textarea" :rows="3" placeholder="请输入竞品常用销售话术" />
        </el-form-item>
        <el-form-item label="应对策略">
          <div v-for="(strategy, index) in addScriptForm.response_strategies" :key="index" class="strategy-form-item">
            <el-card>
              <div class="strategy-form-row">
                <el-input v-model="strategy.scenario" placeholder="适用场景" />
                <el-input v-model="strategy.response" type="textarea" :rows="2" placeholder="回应话术" />
                <el-input v-model="strategy.key_points" type="textarea" :rows="2" placeholder="关键要点" />
                <el-button type="danger" size="small" @click="removeStrategy(index)">删除</el-button>
              </div>
            </el-card>
          </div>
          <el-button type="primary" size="small" @click="addStrategy" style="margin-top: 10px">
            <el-icon><Plus /></el-icon>添加策略
          </el-button>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddScriptDialog = false">取消</el-button>
        <el-button type="primary" @click="submitScript">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import * as echarts from 'echarts'
import {
  Plus,
  DataAnalysis,
  CircleCheck,
  Warning
} from '@element-plus/icons-vue'
import { productAnalysisApi } from '@/api/product-analysis'
import { competitorApi } from '@/api/competitor'

const router = useRouter()

// 统计数据
const analysisStats = ref([
  { label: '对比分析', value: 0, icon: 'DocumentChecked', color: '#409EFF' },
  { label: '应对话术', value: 0, icon: 'ChatDotRound', color: '#67C23A' },
  { label: 'HAHA产品', value: 0, icon: 'Aim', color: '#E6A23C' },
  { label: '覆盖竞品', value: 0, icon: 'TrendCharts', color: '#F56C6C' }
])

// 当前标签页
const activeTab = ref('comparison')

// 加载状态
const loading = ref(false)
const generating = ref(false)

// 数据列表
const competitorList = ref<any[]>([])
const hahaProducts = ref<any[]>([
  { id: 1, name: 'HAHA智能售货机V1', specs: { 屏幕尺寸: '21.5寸', 支付方式: '全渠道', 制冷: '智能温控' } },
  { id: 2, name: 'HAHA智能售货机V2', specs: { 屏幕尺寸: '32寸', 支付方式: '全渠道+刷脸', 制冷: '变频节能' } },
  { id: 3, name: 'HAHA智能柜', specs: { 屏幕尺寸: '15.6寸', 支付方式: '扫码', 制冷: '无' } }
])
const competitorProducts = ref<any[]>([])
const historyList = ref<any[]>([])
const scriptList = ref<any[]>([])

// 展开的话术
const activeScripts = ref<number[]>([])

// 对比表单
const comparisonForm = reactive({
  hahaProduct: 0,
  competitor: 0,
  competitorProduct: 0
})

// 对比结果
const comparisonResult = ref<any>(null)

// 对话框显示状态
const showAddComparisonDialog = ref(false)
const showAddScriptDialog = ref(false)

// 新增对比表单
const addComparisonForm = reactive({
  haha_product: '',
  competitor_name: '',
  dimensions: ['价格', '功能', '稳定性', '售后'],
  ai_model: 'gpt-4o'
})

const comparisonFormRef = ref()
const comparisonRules = {
  haha_product: [{ required: true, message: '请选择HAHA产品', trigger: 'change' }],
  competitor_name: [{ required: true, message: '请选择竞品', trigger: 'change' }]
}

// 新增话术表单
const addScriptForm = reactive({
  competitor_name: '',
  topic: '',
  category: 'attack',
  competitor_script: '',
  response_strategies: [] as any[]
})

const scriptFormRef = ref()
const scriptRules = {
  competitor_name: [{ required: true, message: '请选择竞品', trigger: 'change' }],
  topic: [{ required: true, message: '请输入话术主题', trigger: 'blur' }],
  category: [{ required: true, message: '请选择话术类型', trigger: 'change' }],
  competitor_script: [{ required: true, message: '请输入竞品话术', trigger: 'blur' }]
}

// 图表引用
const radarChartRef = ref<HTMLElement>()
let radarChart: echarts.ECharts | null = null

// 获取竞品列表
const fetchCompetitors = async () => {
  try {
    const res: any = await competitorApi.getCompetitors({})
    competitorList.value = res
    analysisStats.value[3].value = res.length
  } catch (error) {
    console.error('获取竞品列表失败', error)
  }
}

// 获取竞品产品
const fetchCompetitorProducts = async (competitorId: number) => {
  try {
    const res: any = await competitorApi.getProducts(competitorId)
    competitorProducts.value = res
  } catch (error) {
    console.error('获取竞品产品失败', error)
  }
}

// 获取历史记录
const fetchHistory = async () => {
  loading.value = true
  try {
    const res: any = await productAnalysisApi.getComparisons()
    historyList.value = res.items || []
    analysisStats.value[0].value = res.total || 0
  } catch (error) {
    console.error('获取历史记录失败', error)
  } finally {
    loading.value = false
  }
}

// 获取话术列表
const fetchScripts = async () => {
  try {
    const res: any = await productAnalysisApi.getScripts()
    scriptList.value = res.items || []
    analysisStats.value[1].value = res.total || 0
  } catch (error) {
    console.error('获取话术列表失败', error)
  }
}

// 生成对比
const generateComparison = async () => {
  if (!comparisonForm.hahaProduct || !comparisonForm.competitor || !comparisonForm.competitorProduct) {
    ElMessage.warning('请完整选择对比产品')
    return
  }

  generating.value = true
  try {
    const res: any = await productAnalysisApi.generateComparison({
      haha_product_id: comparisonForm.hahaProduct,
      competitor_product_id: comparisonForm.competitorProduct
    })
    comparisonResult.value = res
    initRadarChart()
    ElMessage.success('对比生成成功')
  } catch (error) {
    ElMessage.error('对比生成失败')
  } finally {
    generating.value = false
  }
}

// 提交对比
const submitComparison = async () => {
  comparisonFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      try {
        const res: any = await productAnalysisApi.createComparison(addComparisonForm)
        ElMessage.success('对比生成成功')
        showAddComparisonDialog.value = false
        fetchHistory()
        // 显示结果
        comparisonResult.value = res
        activeTab.value = 'comparison'
      } catch (error) {
        ElMessage.error('生成失败')
      }
    }
  })
}

// 添加策略
const addStrategy = () => {
  addScriptForm.response_strategies.push({
    scenario: '',
    response: '',
    key_points: ''
  })
}

// 删除策略
const removeStrategy = (index: number) => {
  addScriptForm.response_strategies.splice(index, 1)
}

// 提交话术
const submitScript = async () => {
  scriptFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      try {
        await productAnalysisApi.createScript(addScriptForm)
        ElMessage.success('话术保存成功')
        showAddScriptDialog.value = false
        fetchScripts()
        // 重置表单
        addScriptForm.competitor_name = ''
        addScriptForm.topic = ''
        addScriptForm.category = 'attack'
        addScriptForm.competitor_script = ''
        addScriptForm.response_strategies = []
      } catch (error) {
        ElMessage.error('保存失败')
      }
    }
  })
}

// 查看历史
const viewHistory = (row: any) => {
  comparisonResult.value = row
  activeTab.value = 'comparison'
  nextTick(() => {
    initRadarChart()
  })
}

// 删除历史
const deleteHistory = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要删除这条记录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await productAnalysisApi.deleteComparison(row.id)
    ElMessage.success('删除成功')
    fetchHistory()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

// 初始化雷达图
const initRadarChart = () => {
  if (!comparisonResult.value) return

  nextTick(() => {
    if (radarChartRef.value) {
      radarChart = echarts.init(radarChartRef.value)
      const radarData = comparisonResult.value.radar_chart_data || {
        indicators: [
          { name: '价格', max: 10 },
          { name: '功能', max: 10 },
          { name: '稳定性', max: 10 },
          { name: '售后', max: 10 },
          { name: '外观', max: 10 },
          { name: '技术', max: 10 }
        ],
        haha_values: [8, 9, 8, 9, 7, 9],
        competitor_values: [7, 7, 7, 6, 8, 6]
      }
      
      radarChart.setOption({
        tooltip: { trigger: 'item' },
        legend: {
          data: ['HAHA', comparisonResult.value.competitor_product_name]
        },
        radar: {
          indicator: radarData.indicators
        },
        series: [{
          type: 'radar',
          data: [
            {
              value: radarData.haha_values,
              name: 'HAHA',
              areaStyle: { color: 'rgba(64, 158, 255, 0.3)' },
              lineStyle: { color: '#409EFF' }
            },
            {
              value: radarData.competitor_values,
              name: comparisonResult.value.competitor_product_name,
              areaStyle: { color: 'rgba(245, 108, 108, 0.3)' },
              lineStyle: { color: '#F56C6C' }
            }
          ]
        }]
      })
    }
  })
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

onMounted(() => {
  fetchCompetitors()
  fetchHistory()
  fetchScripts()
})
</script>

<style scoped lang="scss">
.product-analysis-container {
  padding: 20px;
}

.stats-row {
  margin: 20px 0;
}

.stat-item {
  display: flex;
  align-items: center;
  padding: 10px;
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
  color: #303133;
}

.stat-label {
  font-size: 14px;
  color: #909399;
  margin-top: 5px;
}

.main-card {
  margin-top: 20px;
}

.comparison-section {
  .comparison-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;

    h3 {
      margin: 0;
    }
  }

  .comparison-form {
    background: #f5f7fa;
    padding: 20px;
    border-radius: 4px;
    margin-bottom: 20px;
  }

  .comparison-result {
    .product-header {
      display: flex;
      justify-content: space-between;
      align-items: center;

      .product-name {
        font-weight: bold;
        font-size: 16px;
      }
    }

    .product-specs {
      .spec-row {
        display: flex;
        padding: 8px 0;
        border-bottom: 1px solid #ebeef5;

        &:last-child {
          border-bottom: none;
        }

        .spec-label {
          width: 100px;
          color: #909399;
        }

        .spec-value {
          flex: 1;
          color: #303133;
          font-weight: 500;
        }
      }
    }

    .analysis-row {
      margin-top: 20px;
    }

    .advantage-card {
      :deep(.el-card__header) {
        background: #f0f9eb;
        color: #67c23a;
      }

      .advantage-list {
        list-style: none;
        padding: 0;
        margin: 0;

        li {
          padding: 8px 0;
          color: #67c23a;

          .el-icon {
            margin-right: 8px;
          }
        }
      }
    }

    .disadvantage-card {
      :deep(.el-card__header) {
        background: #fef0f0;
        color: #f56c6c;
      }

      .disadvantage-list {
        list-style: none;
        padding: 0;
        margin: 0;

        li {
          padding: 8px 0;
          color: #f56c6c;

          .el-icon {
            margin-right: 8px;
          }
        }
      }
    }

    .chart-card {
      margin-top: 20px;

      .radar-chart {
        height: 400px;
      }
    }
  }
}

.scripts-section {
  .scripts-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;

    h3 {
      margin: 0;
    }
  }

  .script-title {
    display: flex;
    align-items: center;
    gap: 10px;

    .competitor-name {
      font-weight: bold;
    }

    .script-topic {
      color: #606266;
    }
  }

  .script-content {
    padding: 10px;

    .script-section {
      margin-bottom: 20px;

      h4 {
        margin-bottom: 10px;
        color: #409EFF;
      }
    }

    .response-strategies {
      .strategy-item {
        margin-bottom: 15px;

        .strategy-header {
          display: flex;
          align-items: center;
          gap: 10px;
          margin-bottom: 10px;

          .strategy-scenario {
            color: #606266;
          }
        }

        .strategy-content {
          background: #f5f7fa;
          padding: 10px;
          border-radius: 4px;

          p {
            margin: 5px 0;
          }
        }
      }
    }
  }
}

.strategy-form-item {
  margin-bottom: 10px;

  .strategy-form-row {
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
}
</style>
