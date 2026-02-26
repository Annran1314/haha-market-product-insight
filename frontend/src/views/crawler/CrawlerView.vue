<template>
  <div class="crawler-view">
    <el-page-header title="数据采集" content="爬虫任务管理与监控" />
    
    <el-row :gutter="20" class="mt-20">
      <el-col :span="8">
        <el-card>
          <template #header>
            <span>创建任务</span>
          </template>
          
          <el-tabs v-model="activeTab">
            <el-tab-pane label="竞品爬虫" name="competitor">
              <el-form :model="competitorForm" label-position="top">
                <el-form-item label="竞品名称">
                  <el-input v-model="competitorForm.competitor_name" placeholder="例如: Micromart" />
                </el-form-item>
                <el-form-item label="官网地址">
                  <el-input v-model="competitorForm.website" placeholder="https://..." />
                </el-form-item>
                <el-form-item label="产品页面路径">
                  <el-input
                    v-model="competitorForm.product_pages"
                    type="textarea"
                    :rows="3"
                    placeholder="每行一个路径，例如:&#10;/products/model-a&#10;/products/model-b"
                  />
                </el-form-item>
                <el-form-item>
                  <el-button type="primary" @click="createCompetitorTask" :loading="creating">
                    创建任务
                  </el-button>
                </el-form-item>
              </el-form>
            </el-tab-pane>
            
            <el-tab-pane label="舆情爬虫" name="sentiment">
              <el-form :model="sentimentForm" label-position="top">
                <el-form-item label="目标平台">
                  <el-select
                    v-model="sentimentForm.platforms"
                    multiple
                    style="width: 100%"
                  >
                    <el-option label="小红书" value="小红书" />
                    <el-option label="抖音" value="抖音" />
                    <el-option label="知乎" value="知乎" />
                    <el-option label="Google News" value="Google News" />
                  </el-select>
                </el-form-item>
                <el-form-item label="关键词">
                  <el-input
                    v-model="sentimentForm.keywords"
                    type="textarea"
                    :rows="3"
                    placeholder="每行一个关键词"
                  />
                </el-form-item>
                <el-form-item>
                  <el-button type="primary" @click="createSentimentTask" :loading="creating">
                    创建任务
                  </el-button>
                </el-form-item>
              </el-form>
            </el-tab-pane>
            
            <el-tab-pane label="新闻爬虫" name="news">
              <el-form :model="newsForm" label-position="top">
                <el-form-item label="地区">
                  <el-select v-model="newsForm.region" style="width: 100%">
                    <el-option
                      v-for="region in regions"
                      :key="region"
                      :label="region"
                      :value="region"
                    />
                  </el-select>
                </el-form-item>
                <el-form-item label="类别">
                  <el-select v-model="newsForm.category" clearable style="width: 100%">
                    <el-option label="零售" value="retail" />
                    <el-option label="自动售货机" value="vending" />
                    <el-option label="技术" value="technology" />
                  </el-select>
                </el-form-item>
                <el-form-item>
                  <el-button type="primary" @click="createNewsTask" :loading="creating">
                    创建任务
                  </el-button>
                </el-form-item>
              </el-form>
            </el-tab-pane>
          </el-tabs>
        </el-card>
      </el-col>
      
      <el-col :span="16">
        <el-card>
          <template #header>
            <div class="task-header">
              <span>任务列表</span>
              <el-radio-group v-model="taskFilter" size="small">
                <el-radio-button value="">全部</el-radio-button>
                <el-radio-button value="competitor">竞品</el-radio-button>
                <el-radio-button value="sentiment">舆情</el-radio-button>
                <el-radio-button value="news">新闻</el-radio-button>
              </el-radio-group>
            </div>
          </template>
          
          <el-table :data="filteredTasks" style="width: 100%" v-loading="loading">
            <el-table-column prop="task_name" label="任务名称" />
            <el-table-column prop="task_type" label="类型" width="100">
              <template #default="{ row }">
                <el-tag :type="getTaskTypeType(row.task_type)">
                  {{ getTaskTypeLabel(row.task_type) }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="status" label="状态" width="100">
              <template #default="{ row }">
                <el-tag :type="getStatusType(row.status)">
                  {{ getStatusLabel(row.status) }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="progress" label="进度" width="150">
              <template #default="{ row }">
                <el-progress :percentage="row.progress" :status="row.status === 'failed' ? 'exception' : ''" />
              </template>
            </el-table-column>
            <el-table-column prop="items_crawled" label="采集数" width="100" />
            <el-table-column prop="created_at" label="创建时间" width="150">
              <template #default="{ row }">
                {{ formatTime(row.created_at) }}
              </template>
            </el-table-column>
            <el-table-column label="操作" width="150" fixed="right">
              <template #default="{ row }">
                <el-button
                  v-if="row.status === 'running'"
                  link
                  type="danger"
                  @click="cancelTask(row.id)"
                >
                  取消
                </el-button>
                <el-button link type="primary" @click="viewTaskDetail(row)">详情</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import dayjs from 'dayjs'
import { crawlerApi } from '@/api/crawler'
import { marketApi } from '@/api/market'

const regions = ref([])
const tasks = ref([])
const loading = ref(false)
const creating = ref(false)
const activeTab = ref('competitor')
const taskFilter = ref('')

const competitorForm = ref({
  competitor_name: '',
  website: '',
  product_pages: ''
})

const sentimentForm = ref({
  platforms: [],
  keywords: ''
})

const newsForm = ref({
  region: '',
  category: ''
})

const filteredTasks = computed(() => {
  if (!taskFilter.value) return tasks.value
  return tasks.value.filter((t: any) => t.task_type === taskFilter.value)
})

// 获取地区列表
const fetchRegions = async () => {
  try {
    const res: any = await marketApi.getRegions()
    regions.value = res
    if (regions.value.length > 0) {
      newsForm.value.region = regions.value[0]
    }
  } catch (error) {
    console.error('获取地区失败', error)
  }
}

// 获取任务列表
const fetchTasks = async () => {
  loading.value = true
  try {
    const res: any = await crawlerApi.getTasks()
    tasks.value = res
  } catch (error) {
    console.error('获取任务失败', error)
  } finally {
    loading.value = false
  }
}

// 创建竞品爬虫任务
const createCompetitorTask = async () => {
  if (!competitorForm.value.competitor_name || !competitorForm.value.website) {
    ElMessage.warning('请填写完整信息')
    return
  }
  
  creating.value = true
  
  try {
    const pages = competitorForm.value.product_pages
      .split('\n')
      .map(p => p.trim())
      .filter(p => p)
    
    await crawlerApi.createCompetitorTask({
      competitor_name: competitorForm.value.competitor_name,
      website: competitorForm.value.website,
      product_pages: pages
    })
    
    ElMessage.success('任务创建成功')
    fetchTasks()
  } catch (error) {
    ElMessage.error('创建失败')
  } finally {
    creating.value = false
  }
}

// 创建舆情爬虫任务
const createSentimentTask = async () => {
  if (sentimentForm.value.platforms.length === 0) {
    ElMessage.warning('请选择平台')
    return
  }
  
  creating.value = true
  
  try {
    const keywords = sentimentForm.value.keywords
      .split('\n')
      .map(k => k.trim())
      .filter(k => k)
    
    await crawlerApi.createSentimentTask({
      platforms: sentimentForm.value.platforms,
      keywords
    })
    
    ElMessage.success('任务创建成功')
    fetchTasks()
  } catch (error) {
    ElMessage.error('创建失败')
  } finally {
    creating.value = false
  }
}

// 创建新闻爬虫任务
const createNewsTask = async () => {
  if (!newsForm.value.region) {
    ElMessage.warning('请选择地区')
    return
  }
  
  creating.value = true
  
  try {
    await crawlerApi.createNewsTask({
      region: newsForm.value.region,
      category: newsForm.value.category
    })
    
    ElMessage.success('任务创建成功')
    fetchTasks()
  } catch (error) {
    ElMessage.error('创建失败')
  } finally {
    creating.value = false
  }
}

// 取消任务
const cancelTask = async (id: number) => {
  try {
    await crawlerApi.cancelTask(id)
    ElMessage.success('任务已取消')
    fetchTasks()
  } catch (error) {
    ElMessage.error('取消失败')
  }
}

const viewTaskDetail = (row: any) => {
  ElMessage.info('任务详情功能开发中')
}

const getTaskTypeType = (type: string) => {
  const map: Record<string, string> = {
    competitor: 'primary',
    sentiment: 'success',
    news: 'warning'
  }
  return map[type] || 'info'
}

const getTaskTypeLabel = (type: string) => {
  const map: Record<string, string> = {
    competitor: '竞品',
    sentiment: '舆情',
    news: '新闻'
  }
  return map[type] || type
}

const getStatusType = (status: string) => {
  const map: Record<string, string> = {
    pending: 'info',
    running: 'primary',
    completed: 'success',
    failed: 'danger',
    cancelled: 'warning'
  }
  return map[status] || 'info'
}

const getStatusLabel = (status: string) => {
  const map: Record<string, string> = {
    pending: '待执行',
    running: '执行中',
    completed: '已完成',
    failed: '失败',
    cancelled: '已取消'
  }
  return map[status] || status
}

const formatTime = (time: string) => {
  return dayjs(time).format('MM-DD HH:mm')
}

onMounted(() => {
  fetchRegions()
  fetchTasks()
  
  // 定时刷新任务状态
  setInterval(fetchTasks, 10000)
})
</script>

<style scoped lang="scss">
.crawler-view {
  .mt-20 {
    margin-top: 20px;
  }
  
  .task-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
}
</style>
