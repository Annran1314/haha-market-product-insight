<template>
  <div class="battle-card-view">
    <el-page-header title="销售赋能" content="Battle Cards 产品对比与销售策略" />
    
    <el-row :gutter="20" class="mt-20">
      <el-col :span="6">
        <el-card>
          <template #header>
            <span>生成Battle Card</span>
          </template>
          
          <el-form :model="generateForm" label-position="top">
            <el-form-item label="竞品名称">
              <el-select v-model="generateForm.competitor_name" style="width: 100%">
                <el-option
                  v-for="comp in competitors"
                  :key="comp"
                  :label="comp"
                  :value="comp"
                />
              </el-select>
            </el-form-item>
            
            <el-form-item label="目标地区">
              <el-select v-model="generateForm.region" style="width: 100%">
                <el-option
                  v-for="region in regions"
                  :key="region"
                  :label="region"
                  :value="region"
                />
              </el-select>
            </el-form-item>
            
            <el-form-item label="HAHA产品">
              <el-input v-model="generateForm.haha_product" placeholder="输入HAHA产品名称" />
            </el-form-item>
            
            <el-form-item label="对比维度">
              <el-select
                v-model="generateForm.dimensions"
                multiple
                style="width: 100%"
              >
                <el-option label="价格" value="价格" />
                <el-option label="功能" value="功能" />
                <el-option label="稳定性" value="稳定性" />
                <el-option label="维护便利性" value="维护便利性" />
                <el-option label="支付系统" value="支付系统" />
                <el-option label="外观设计" value="外观设计" />
              </el-select>
            </el-form-item>
            
            <el-form-item>
              <el-button
                type="primary"
                :loading="generating"
                @click="generateBattleCard"
                style="width: 100%"
              >
                <el-icon><MagicStick /></el-icon>
                AI生成
              </el-button>
            </el-form-item>
          </el-form>
        </el-card>
        
        <el-card class="mt-20">
          <template #header>
            <span>历史Battle Cards</span>
          </template>
          <el-list>
            <el-list-item
              v-for="card in battleCards"
              :key="card.id"
              @click="selectCard(card)"
              class="card-item"
              :class="{ active: selectedCard?.id === card.id }"
            >
              <div>
                <div class="card-title">{{ card.title }}</div>
                <div class="card-meta">{{ card.target_region }} | {{ formatTime(card.created_at) }}</div>
              </div>
            </el-list-item>
          </el-list>
        </el-card>
      </el-col>
      
      <el-col :span="18" v-if="selectedCard">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>{{ selectedCard.title }}</span>
              <div class="actions">
                <el-button type="danger" text @click="deleteCard">删除</el-button>
              </div>
            </div>
          </template>
          
          <el-row :gutter="20">
            <!-- 雷达图 -->
            <el-col :span="12">
              <div ref="radarChart" class="radar-chart"></div>
            </el-col>
            
            <!-- 优劣势对比 -->
            <el-col :span="12">
              <el-card class="comparison-card">
                <template #header>HAHA 优劣势</template>
                <div class="advantages">
                  <h5>优势</h5>
                  <el-tag
                    v-for="(adv, idx) in selectedCard.haha_advantages"
                    :key="idx"
                    type="success"
                    class="tag-item"
                  >
                    {{ adv }}
                  </el-tag>
                </div>
                <div class="disadvantages mt-10">
                  <h5>劣势</h5>
                  <el-tag
                    v-for="(dis, idx) in selectedCard.haha_disadvantages"
                    :key="idx"
                    type="danger"
                    class="tag-item"
                  >
                    {{ dis }}
                  </el-tag>
                </div>
              </el-card>
            </el-col>
          </el-row>
          
          <!-- 销售话术 -->
          <el-row :gutter="20" class="mt-20">
            <el-col :span="12">
              <el-card>
                <template #header>
                  <span>
                    <el-icon><CircleCheck /></el-icon>
                    优势话术
                  </span>
                </template>
                <el-collapse>
                  <el-collapse-item
                    v-for="(script, scene) in selectedCard.advantage_scripts"
                    :key="scene"
                    :title="scene"
                  >
                    <p class="script-content">{{ script }}</p>
                  </el-collapse-item>
                </el-collapse>
              </el-card>
            </el-col>
            
            <el-col :span="12">
              <el-card>
                <template #header>
                  <span>
                    <el-icon><Warning /></el-icon>
                    弱势应对
                  </span>
                </template>
                <el-collapse>
                  <el-collapse-item
                    v-for="(response, weakness) in selectedCard.weakness_responses"
                    :key="weakness"
                    :title="weakness"
                  >
                    <p class="script-content">{{ response }}</p>
                  </el-collapse-item>
                </el-collapse>
              </el-card>
            </el-col>
          </el-row>
          
          <!-- 产品建议 -->
          <el-row :gutter="20" class="mt-20">
            <el-col :span="12">
              <el-card>
                <template #header>产品优化建议</template>
                <div class="suggestion-content">
                  {{ selectedCard.product_optimization }}
                </div>
              </el-card>
            </el-col>
            
            <el-col :span="12">
              <el-card>
                <template #header>下一代产品定义</template>
                <div class="suggestion-content">
                  {{ selectedCard.next_gen_definition }}
                </div>
              </el-card>
            </el-col>
          </el-row>
        </el-card>
      </el-col>
      
      <el-col :span="18" v-else>
        <el-empty description="请生成或选择Battle Card" />
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import { ElMessage, ElMessageBox } from 'element-plus'
import dayjs from 'dayjs'
import { battleCardApi } from '@/api/battleCard'
import { competitorApi } from '@/api/competitor'
import { marketApi } from '@/api/market'

const competitors = ref([])
const regions = ref([])
const battleCards = ref([])
const selectedCard = ref<any>(null)
const generating = ref(false)

const generateForm = ref({
  competitor_name: '',
  region: '',
  haha_product: '',
  dimensions: ['价格', '功能', '稳定性'],
  ai_model: 'gpt-4o'
})

let radarChart: echarts.ECharts | null = null
const radarChartRef = ref<HTMLElement>()

// 获取竞品列表
const fetchCompetitors = async () => {
  try {
    const res: any = await competitorApi.getCompetitorList()
    competitors.value = res.filter((c: string) => c !== 'HAHA')
    if (competitors.value.length > 0) {
      generateForm.value.competitor_name = competitors.value[0]
    }
  } catch (error) {
    console.error('获取竞品失败', error)
  }
}

// 获取地区列表
const fetchRegions = async () => {
  try {
    const res: any = await marketApi.getRegions()
    regions.value = res
    if (regions.value.length > 0) {
      generateForm.value.region = regions.value[0]
    }
  } catch (error) {
    console.error('获取地区失败', error)
  }
}

// 获取Battle Cards
const fetchBattleCards = async () => {
  try {
    const res: any = await battleCardApi.getBattleCards()
    battleCards.value = res
    if (res.length > 0 && !selectedCard.value) {
      selectCard(res[0])
    }
  } catch (error) {
    console.error('获取Battle Cards失败', error)
  }
}

// 生成Battle Card
const generateBattleCard = async () => {
  if (!generateForm.value.competitor_name || !generateForm.value.region) {
    ElMessage.warning('请填写完整信息')
    return
  }
  
  generating.value = true
  
  try {
    const res: any = await battleCardApi.generateBattleCard(generateForm.value)
    selectedCard.value = res
    battleCards.value.unshift(res)
    ElMessage.success('生成成功')
    nextTick(() => {
      initRadarChart()
    })
  } catch (error) {
    ElMessage.error('生成失败')
  } finally {
    generating.value = false
  }
}

// 选择Card
const selectCard = async (card: any) => {
  selectedCard.value = card
  nextTick(() => {
    initRadarChart()
  })
}

// 删除Card
const deleteCard = async () => {
  if (!selectedCard.value) return
  
  try {
    await ElMessageBox.confirm('确定要删除这个Battle Card吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await battleCardApi.deleteBattleCard(selectedCard.value.id)
    ElMessage.success('删除成功')
    battleCards.value = battleCards.value.filter((c: any) => c.id !== selectedCard.value.id)
    selectedCard.value = null
  } catch (error) {
    // 取消删除
  }
}

// 初始化雷达图
const initRadarChart = async () => {
  if (!selectedCard.value || !radarChartRef.value) return
  
  try {
    const res: any = await battleCardApi.getRadarData(selectedCard.value.id)
    
    if (radarChart) {
      radarChart.dispose()
    }
    
    radarChart = echarts.init(radarChartRef.value)
    
    radarChart.setOption({
      tooltip: {},
      legend: { data: res.datasets.map((d: any) => d.label) },
      radar: {
        indicator: res.dimensions.map((d: string) => ({ name: d, max: 10 }))
      },
      series: [{
        type: 'radar',
        data: res.datasets.map((d: any) => ({
          value: d.data,
          name: d.label,
          areaStyle: { opacity: 0.3 }
        }))
      }]
    })
  } catch (error) {
    console.error('获取雷达图数据失败', error)
  }
}

const formatTime = (time: string) => {
  return dayjs(time).format('YYYY-MM-DD')
}

onMounted(() => {
  fetchCompetitors()
  fetchRegions()
  fetchBattleCards()
})

onUnmounted(() => {
  radarChart?.dispose()
})
</script>

<style scoped lang="scss">
.battle-card-view {
  background-color: #ffffff;
  padding: 20px;
  
  .mt-20 {
    margin-top: 20px;
  }
  
  .mt-10 {
    margin-top: 10px;
  }
  
  :deep(.el-card) {
    background-color: #ffffff;
    border: 1px solid #e0e0e0;
    
    :deep(.el-card__body) {
      background-color: #ffffff;
    }
    
    :deep(.el-card__header) {
      background-color: #ffffff;
      color: #000000;
      border-bottom: 1px solid #e0e0e0;
    }
  }
  
  .card-item {
    padding: 12px;
    cursor: pointer;
    border-bottom: 1px solid #e0e0e0;
    background-color: #ffffff;
    
    &:hover, &.active {
      background-color: #f8f9fa;
    }
    
    .card-title {
      font-weight: 500;
      color: #000000;
    }
    
    .card-meta {
      font-size: 12px;
      color: #666666;
      margin-top: 4px;
    }
  }
  
  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #000000;
  }
  
  .radar-chart {
    height: 350px;
    background-color: #ffffff;
    border-radius: 8px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    padding: 16px;
  }
  
  .comparison-card {
    h5 {
      margin-bottom: 10px;
      color: #000000;
    }
    
    .tag-item {
      margin-right: 8px;
      margin-bottom: 8px;
    }
  }
  
  .script-content {
    padding: 10px;
    background-color: #f8f9fa;
    border-radius: 4px;
    line-height: 1.6;
    color: #333333;
  }
  
  .suggestion-content {
    line-height: 1.8;
    color: #333333;
  }
}
</style>
