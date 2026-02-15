<template>
  <div class="dashboard">
    <!-- 统计卡片 -->
    <el-row :gutter="20" class="stat-row">
      <el-col :span="4" v-for="stat in statCards" :key="stat.key">
        <el-card class="stat-card" shadow="hover">
          <div class="stat-icon" :style="{ backgroundColor: stat.color }">
            <el-icon size="24" color="#fff">
              <component :is="stat.icon" />
            </el-icon>
          </div>
          <div class="stat-info">
            <div class="stat-value">{{ stat.value }}</div>
            <div class="stat-label">{{ stat.label }}</div>
          </div>
        </el-card>
      </el-col>
    </el-row>
    
    <!-- 图表区域 -->
    <el-row :gutter="20" class="chart-row">
      <el-col :span="16">
        <el-card class="chart-card">
          <template #header>
            <div class="card-header">
              <span>AI分析趋势</span>
              <el-radio-group v-model="trendDays" size="small" @change="fetchAIAnalysisTrend">
                <el-radio-button :label="7">近7天</el-radio-button>
                <el-radio-button :label="30">近30天</el-radio-button>
              </el-radio-group>
            </div>
          </template>
          <div ref="sentimentChartRef" class="chart-container"></div>
        </el-card>
      </el-col>
      
      <el-col :span="8">
        <el-card class="chart-card">
          <template #header>
            <div class="card-header">
              <span>地区分布</span>
            </div>
          </template>
          <div ref="regionChartRef" class="chart-container"></div>
        </el-card>
      </el-col>
    </el-row>
    
    <!-- 预警和竞品动态 -->
    <el-row :gutter="20" class="info-row">
      <el-col :span="12">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>
                <el-icon><Warning /></el-icon>
                近期预警
              </span>
              <el-button text type="primary" @click="viewAllAlerts">查看全部</el-button>
            </div>
          </template>
          <el-timeline v-if="recentAlerts.length > 0">
            <el-timeline-item
              v-for="alert in recentAlerts"
              :key="alert.id"
              :type="alert.level === 'high' ? 'danger' : 'warning'"
              :timestamp="formatTime(alert.time)"
            >
              <h4>{{ alert.title }}</h4>
              <p class="alert-desc">{{ alert.description }}</p>
            </el-timeline-item>
          </el-timeline>
          <EmptyState
            v-else
            icon="Warning"
            title="暂无预警信息"
            description="当前没有需要关注的预警"
            :actions="[{ text: '开始数据采集', type: 'primary', handler: () => {} }]"
          />
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>
                <el-icon><Aim /></el-icon>
                竞品活跃度
              </span>
            </div>
          </template>
          <el-table :data="competitorActivity" style="width: 100%">
            <el-table-column prop="name" label="竞品" />
            <el-table-column prop="changes_7d" label="7天变更" sortable>
              <template #default="{ row }">
                <el-tag :type="row.changes_7d > 5 ? 'danger' : 'info'">
                  {{ row.changes_7d }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column label="趋势">
              <template #default="{ row }">
                <el-icon v-if="row.changes_7d > 3" color="#f56c6c"><Top /></el-icon>
                <el-icon v-else-if="row.changes_7d > 0" color="#e6a23c"><Right /></el-icon>
                <el-icon v-else color="#67c23a"><Bottom /></el-icon>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import * as echarts from 'echarts'
import dayjs from 'dayjs'
import { dashboardApi } from '@/api/dashboard'
import { ElMessage } from 'element-plus'
import EmptyState from '@/components/EmptyState.vue'

const statCards = ref([
  { key: 'intelligence', label: '市场情报', value: 0, icon: 'Document', color: '#409EFF' },
  { key: 'aiAnalysis', label: 'AI分析数据', value: 0, icon: 'DataAnalysis', color: '#67C23A' },
  { key: 'competitors', label: '监控竞品', value: 0, icon: 'Aim', color: '#E6A23C' },
  { key: 'battleCards', label: 'Battle Cards', value: 0, icon: 'DocumentChecked', color: '#F56C6C' },
  { key: 'pendingChanges', label: '待处理变更', value: 0, icon: 'Bell', color: '#909399' }
])

const trendDays = ref(30)
const recentAlerts = ref([])
const competitorActivity = ref([])

let sentimentChart: echarts.ECharts | null = null
let regionChart: echarts.ECharts | null = null

const sentimentChartRef = ref<HTMLElement>()
const regionChartRef = ref<HTMLElement>()

// 获取概览数据
const fetchOverview = async () => {
  try {
    const res: any = await dashboardApi.getOverview()
    const stats = res.stats
    
    statCards.value[0].value = stats.total_intelligence
    statCards.value[1].value = stats.total_sentiment_data
    statCards.value[2].value = stats.active_competitors
    statCards.value[3].value = stats.total_battle_cards
    statCards.value[4].value = stats.pending_changes
    
    competitorActivity.value = res.competitor_activity || []
  } catch (error) {
    console.error('获取概览数据失败', error)
  }
}

// 获取AI分析趋势
const fetchAIAnalysisTrend = async () => {
  try {
    const res: any = await dashboardApi.getSentimentTrend(trendDays.value)
    const trend = res.trend || []
    
    const dates = trend.map((item: any) => item.date)
    const scores = trend.map((item: any) => item.sentiment)
    const counts = trend.map((item: any) => item.count)
    
    if (sentimentChart) {
      sentimentChart.setOption({
        backgroundColor: '#ffffff',
        textStyle: { color: '#333333' },
        tooltip: { trigger: 'axis' },
        legend: { data: ['分析得分', '数据量'] },
        xAxis: { type: 'category', data: dates },
        yAxis: [
          { type: 'value', name: '分析得分', min: -1, max: 1 },
          { type: 'value', name: '数据量' }
        ],
        series: [
          {
            name: '分析得分',
            type: 'line',
            data: scores,
            smooth: true,
            lineStyle: { color: '#409EFF' },
            itemStyle: { color: '#409EFF' },
            areaStyle: {
              color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: 'rgba(64, 158, 255, 0.3)' },
                { offset: 1, color: 'rgba(64, 158, 255, 0.05)' }
              ])
            }
          },
          {
            name: '数据量',
            type: 'bar',
            yAxisIndex: 1,
            data: counts,
            itemStyle: { color: '#67C23A' }
          }
        ]
      })
    }
  } catch (error) {
    console.error('获取AI分析趋势失败', error)
  }
}

// 获取地区分布
const fetchRegionDistribution = async () => {
  try {
    const res: any = await dashboardApi.getRegionComparison()
    const regions = res.regions || []
    
    const data = regions.map((item: any) => ({
      name: item.region,
      value: item.intelligence_count
    }))
    
    if (regionChart) {
      regionChart.setOption({
        backgroundColor: '#ffffff',
        textStyle: { color: '#333333' },
        tooltip: { trigger: 'item' },
        series: [{
          type: 'pie',
          radius: ['40%', '70%'],
          avoidLabelOverlap: false,
          itemStyle: {
            borderRadius: 10,
            borderColor: '#fff',
            borderWidth: 2
          },
          label: { show: true, formatter: '{b}: {c}', color: '#333333' },
          color: ['#409EFF', '#67C23A', '#E6A23C', '#F56C6C', '#909399', '#667EEA'],
          data
        }]
      })
    }
  } catch (error) {
    console.error('获取地区分布失败', error)
  }
}

// 获取预警
const fetchAlerts = async () => {
  try {
    const res: any = await dashboardApi.getRecentAlerts(5)
    recentAlerts.value = res.alerts || []
  } catch (error) {
    console.error('获取预警失败', error)
  }
}

const formatTime = (time: string) => {
  return dayjs(time).format('MM-DD HH:mm')
}

const viewAllAlerts = () => {
  ElMessage.info('查看全部预警功能开发中')
}

// 初始化图表
const initCharts = () => {
  if (sentimentChartRef.value) {
    sentimentChart = echarts.init(sentimentChartRef.value)
  }
  if (regionChartRef.value) {
    regionChart = echarts.init(regionChartRef.value)
  }
}

// 响应式调整
const handleResize = () => {
  sentimentChart?.resize()
  regionChart?.resize()
}

onMounted(() => {
  initCharts()
  fetchOverview()
  fetchAIAnalysisTrend()
  fetchRegionDistribution()
  fetchAlerts()
  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  sentimentChart?.dispose()
  regionChart?.dispose()
})
</script>

<style scoped lang="scss">
.dashboard {
  background-color: #ffffff;
  padding: 20px;
  
  .stat-row {
    margin-bottom: 20px;
    
    .stat-card {
      :deep(.el-card__body) {
        display: flex;
        align-items: center;
        padding: 16px;
        background-color: #ffffff;
      }
      
      .stat-icon {
        width: 48px;
        height: 48px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-right: 12px;
      }
      
      .stat-info {
        .stat-value {
          font-size: 24px;
          font-weight: 600;
          color: #000000;
        }
        
        .stat-label {
          font-size: 12px;
          color: #666666;
          margin-top: 4px;
        }
      }
    }
  }
  
  .chart-row {
    margin-bottom: 20px;
    
    .chart-card {
      :deep(.el-card__body) {
        background-color: #ffffff;
      }
      
      .card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: #000000;
      }
      
      .chart-container {
        height: 300px;
      }
    }
  }
  
  .info-row {
    .card-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      color: #000000;
      
      span {
        display: flex;
        align-items: center;
        gap: 8px;
      }
    }
    
    .alert-desc {
      color: #333333;
      font-size: 13px;
      margin-top: 4px;
    }
  }
  
  // 响应式设计
  @media (max-width: 1200px) {
    .stat-row {
      .el-col {
        margin-bottom: 12px;
      }
    }
    
    .chart-row {
      .el-col {
        margin-bottom: 20px;
      }
    }
  }
  
  @media (max-width: 768px) {
    padding: 12px;
    
    .stat-row {
      margin-bottom: 12px;
      
      .stat-card {
        :deep(.el-card__body) {
          padding: 12px;
        }
        
        .stat-icon {
          width: 40px;
          height: 40px;
        }
        
        .stat-info {
          .stat-value {
            font-size: 20px;
          }
          
          .stat-label {
            font-size: 11px;
          }
        }
      }
    }
    
    .chart-row {
      margin-bottom: 12px;
      
      .chart-card {
        .card-header {
          flex-direction: column;
          align-items: flex-start;
          gap: 8px;
        }
        
        .chart-container {
          height: 250px;
        }
      }
    }
    
    .info-row {
      .el-col {
        margin-bottom: 16px;
      }
    }
  }
  
  @media (max-width: 480px) {
    padding: 8px;
    
    .stat-row {
      .stat-card {
        :deep(.el-card__body) {
          padding: 8px;
        }
        
        .stat-icon {
          width: 36px;
          height: 36px;
        }
        
        .stat-info {
          .stat-value {
            font-size: 18px;
          }
        }
      }
    }
    
    .chart-card {
      .chart-container {
        height: 200px;
      }
    }
  }
  
  @media (min-width: 2560px) {
    padding: 32px;
    
    .stat-row {
      margin-bottom: 32px;
      
      .stat-card {
        :deep(.el-card__body) {
          padding: 24px;
        }
        
        .stat-icon {
          width: 56px;
          height: 56px;
        }
        
        .stat-info {
          .stat-value {
            font-size: 28px;
          }
          
          .stat-label {
            font-size: 14px;
          }
        }
      }
    }
    
    .chart-row {
      margin-bottom: 32px;
      
      .chart-card {
        .chart-container {
          height: 400px;
        }
      }
    }
  }
  
  @media (min-width: 3840px) {
    padding: 48px;
    
    .stat-row {
      margin-bottom: 48px;
      
      .stat-card {
        :deep(.el-card__body) {
          padding: 32px;
        }
        
        .stat-icon {
          width: 64px;
          height: 64px;
        }
        
        .stat-info {
          .stat-value {
            font-size: 32px;
          }
        }
      }
    }
    
    .chart-card {
      .chart-container {
        height: 500px;
      }
    }
  }
}
</style>
