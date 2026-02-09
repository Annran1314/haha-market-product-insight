<template>
  <div class="competitor-container">
    <el-page-header title="竞品管理" @back="goBack" />

    <!-- 统计卡片 -->
    <el-row :gutter="20" class="stats-row">
      <el-col :span="6" v-for="stat in competitorStats" :key="stat.label">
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
        <el-form-item label="状态">
          <el-select v-model="filterForm.is_active" placeholder="选择状态" clearable>
            <el-option label="活跃" :value="true" />
            <el-option label="停用" :value="false" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="fetchCompetitors">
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
          </el-icon>新增竞品
        </el-button>
        <el-button type="primary" @click="showCompareDialog = true" :disabled="selectedCompetitors.length < 2">
          <el-icon>
            <ScaleToOriginal />
          </el-icon>对比分析 ({{ selectedCompetitors.length }})
        </el-button>
      </div>
    </el-card>

    <!-- 竞品列表 -->
    <el-card class="list-card">
      <template #header>
        <div class="card-header">
          <span>竞品列表</span>
          <el-radio-group v-model="viewMode" size="small">
            <el-radio-button label="card">卡片</el-radio-button>
            <el-radio-button label="table">表格</el-radio-button>
          </el-radio-group>
        </div>
      </template>

      <!-- 卡片视图 -->
      <div v-if="viewMode === 'card'" class="card-view">
        <el-row :gutter="20">
          <el-col :span="8" v-for="competitor in competitorList" :key="competitor.id">
            <el-card shadow="hover" class="competitor-card" :class="{ 'is-selected': isSelected(competitor) }"
              @click="toggleSelection(competitor)">
              <div class="card-header-content">
                <div class="competitor-info">
                  <h3>{{ competitor.name }}</h3>
                  <el-tag :type="competitor.is_active ? 'success' : 'info'" size="small">
                    {{ competitor.is_active ? '活跃' : '停用' }}
                  </el-tag>
                </div>
                <el-checkbox v-model="competitor.selected" @click.stop />
              </div>
              <div class="competitor-meta">
                <p><el-icon>
                    <Location />
                  </el-icon> {{ competitor.region }}</p>
                <p><el-icon>
                    <Link />
                  </el-icon> <a :href="competitor.website" target="_blank">{{ competitor.website || '无官网' }}</a></p>
              </div>
              <div class="competitor-tags">
                <el-tag v-for="tag in competitor.tags" :key="tag" size="small" class="tag-item">{{ tag }}</el-tag>
              </div>
              <div class="card-actions">
                <el-button type="primary" size="small" @click.stop="viewDetail(competitor)">详情</el-button>
                <el-button type="warning" size="small" @click.stop="viewProducts(competitor)">产品</el-button>
                <el-button type="info" size="small" @click.stop="viewChanges(competitor)">变更</el-button>
                <el-button type="danger" size="small" @click.stop="deleteCompetitor(competitor)">删除</el-button>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>

      <!-- 表格视图 -->
      <el-table v-else :data="competitorList" v-loading="loading" @selection-change="handleSelectionChange">
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="竞品名称" min-width="150" />
        <el-table-column prop="region" label="地区" width="100">
          <template #default="{ row }">
            <el-tag size="small">{{ row.region }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="website" label="官网" min-width="200" show-overflow-tooltip>
          <template #default="{ row }">
            <a v-if="row.website" :href="row.website" target="_blank">{{ row.website }}</a>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="is_active" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_active ? 'success' : 'info'" size="small">
              {{ row.is_active ? '活跃' : '停用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="updated_at" label="更新时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.updated_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="250" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="viewDetail(row)">详情</el-button>
            <el-button type="warning" size="small" @click="viewProducts(row)">产品</el-button>
            <el-button type="info" size="small" @click="viewChanges(row)">变更</el-button>
            <el-button type="danger" size="small" @click="deleteCompetitor(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <el-pagination class="pagination" v-model:current-page="pagination.page" v-model:page-size="pagination.pageSize"
        :total="pagination.total" :page-sizes="[10, 20, 50, 100]" layout="total, sizes, prev, pager, next"
        @size-change="fetchCompetitors" @current-change="fetchCompetitors" />
    </el-card>

    <!-- 新增竞品对话框 -->
    <el-dialog v-model="showAddDialog" title="新增竞品" width="600px">
      <el-form :model="addForm" label-width="100px" :rules="addRules" ref="addFormRef">
        <el-form-item label="竞品名称" prop="name">
          <el-input v-model="addForm.name" placeholder="请输入竞品名称" />
        </el-form-item>
        <el-form-item label="地区" prop="region">
          <el-select v-model="addForm.region" placeholder="选择地区">
            <el-option v-for="region in regions" :key="region" :label="region" :value="region" />
          </el-select>
        </el-form-item>
        <el-form-item label="官网">
          <el-input v-model="addForm.website" placeholder="请输入官网链接" />
        </el-form-item>
        <el-form-item label="标签">
          <el-select v-model="addForm.tags" multiple placeholder="选择标签">
            <el-option label="自动售货机" value="自动售货机" />
            <el-option label="智能零售" value="智能零售" />
            <el-option label="无人零售" value="无人零售" />
            <el-option label="新零售" value="新零售" />
          </el-select>
        </el-form-item>
        <el-form-item label="优势">
          <el-input v-model="addForm.strengths" type="textarea" :rows="3" placeholder="请输入竞品优势，每行一个" />
        </el-form-item>
        <el-form-item label="劣势">
          <el-input v-model="addForm.weaknesses" type="textarea" :rows="3" placeholder="请输入竞品劣势，每行一个" />
        </el-form-item>
        <el-form-item label="状态">
          <el-switch v-model="addForm.is_active" active-text="活跃" inactive-text="停用" />
        </el-form-item>
      </el-form>
      <template #footer">
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="submitAdd">确定</el-button>
      </template>
    </el-dialog>

    <!-- 竞品详情对话框 -->
    <el-dialog v-model="showDetailDialog" title="竞品详情" width="800px">
      <div v-if="currentCompetitor" class="detail-content">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="ID">{{ currentCompetitor.id }}</el-descriptions-item>
          <el-descriptions-item label="名称">{{ currentCompetitor.name }}</el-descriptions-item>
          <el-descriptions-item label="地区">
            <el-tag>{{ currentCompetitor.region }}</el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="状态">
            <el-tag :type="currentCompetitor.is_active ? 'success' : 'info'">
              {{ currentCompetitor.is_active ? '活跃' : '停用' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="官网" :span="2">
            <a v-if="currentCompetitor.website" :href="currentCompetitor.website" target="_blank">{{ currentCompetitor.website }}</a>
            <span v-else>-</span>
          </el-descriptions-item>
        </el-descriptions>

        <div class="section">
          <h4>标签</h4>
          <el-tag v-for="tag in currentCompetitor.tags" :key="tag" class="tag-item">{{ tag }}</el-tag>
        </div>

        <div class="section">
          <h4>SWOT分析</h4>
          <el-row :gutter="20">
            <el-col :span="12">
              <el-card>
                <template #header>优势 (Strengths)</template>
                <ul>
                  <li v-for="(item, index) in swotData.strengths" :key="index">{{ item }}</li>
                </ul>
              </el-card>
            </el-col>
            <el-col :span="12">
              <el-card>
                <template #header>劣势 (Weaknesses)</template>
                <ul>
                  <li v-for="(item, index) in swotData.weaknesses" :key="index">{{ item }}</li>
                </ul>
              </el-card>
            </el-col>
          </el-row>
          <el-row :gutter="20" class="swot-row">
            <el-col :span="12">
              <el-card>
                <template #header>机会 (Opportunities)</template>
                <ul>
                  <li v-for="(item, index) in swotData.opportunities" :key="index">{{ item }}</li>
                </ul>
              </el-card>
            </el-col>
            <el-col :span="12">
              <el-card>
                <template #header>威胁 (Threats)</template>
                <ul>
                  <li v-for="(item, index) in swotData.threats" :key="index">{{ item }}</li>
                </ul>
              </el-card>
            </el-col>
          </el-row>
        </div>
      </div>
    </el-dialog>

    <!-- 产品管理对话框 -->
    <el-dialog v-model="showProductsDialog" title="产品管理" width="900px">
      <div v-if="currentCompetitor">
        <div class="dialog-header">
          <h3>{{ currentCompetitor.name }} - 产品列表</h3>
          <el-button type="primary" @click="showAddProductDialog = true">
            <el-icon>
              <Plus />
            </el-icon>新增产品
          </el-button>
        </div>
        <el-table :data="productList" v-loading="productsLoading">
          <el-table-column prop="name" label="产品名称" min-width="150" />
          <el-table-column prop="category" label="分类" width="120" />
          <el-table-column prop="price" label="价格" width="120">
            <template #default="{ row }">
              {{ row.price ? '¥' + row.price : '-' }}
            </template>
          </el-table-column>
          <el-table-column prop="specifications" label="规格" min-width="200">
            <template #default="{ row }">
              <div v-for="(value, key) in row.specifications" :key="key" class="spec-item">
                {{ key }}: {{ value }}
              </div>
            </template>
          </el-table-column>
          <el-table-column prop="updated_at" label="更新时间" width="180">
            <template #default="{ row }">
              {{ formatDate(row.updated_at) }}
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="editProduct(row)">编辑</el-button>
              <el-button type="danger" size="small" @click="deleteProduct(row)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </el-dialog>

    <!-- 新增/编辑产品对话框 -->
    <el-dialog v-model="showAddProductDialog" :title="isEditProduct ? '编辑产品' : '新增产品'" width="600px">
      <el-form :model="productForm" label-width="100px" :rules="productRules" ref="productFormRef">
        <el-form-item label="产品名称" prop="name">
          <el-input v-model="productForm.name" placeholder="请输入产品名称" />
        </el-form-item>
        <el-form-item label="分类" prop="category">
          <el-select v-model="productForm.category" placeholder="选择分类">
            <el-option label="自动售货机" value="自动售货机" />
            <el-option label="智能柜" value="智能柜" />
            <el-option label="配件" value="配件" />
            <el-option label="软件" value="软件" />
          </el-select>
        </el-form-item>
        <el-form-item label="价格">
          <el-input-number v-model="productForm.price" :min="0" :precision="2" placeholder="请输入价格" />
        </el-form-item>
        <el-form-item label="规格">
          <div v-for="(spec, index) in productSpecs" :key="index" class="spec-row">
            <el-input v-model="spec.key" placeholder="规格名" style="width: 150px" />
            <el-input v-model="spec.value" placeholder="规格值" style="width: 200px; margin-left: 10px" />
            <el-button type="danger" size="small" style="margin-left: 10px" @click="removeSpec(index)">删除</el-button>
          </div>
          <el-button type="primary" size="small" @click="addSpec" style="margin-top: 10px">
            <el-icon>
              <Plus />
            </el-icon>添加规格
          </el-button>
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="productForm.description" type="textarea" :rows="3" placeholder="请输入产品描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddProductDialog = false">取消</el-button>
        <el-button type="primary" @click="submitProduct">确定</el-button>
      </template>
    </el-dialog>

    <!-- 变更记录对话框 -->
    <el-dialog v-model="showChangesDialog" title="变更记录" width="800px">
      <div v-if="currentCompetitor">
        <h3>{{ currentCompetitor.name }} - 变更追踪</h3>
        <el-timeline>
          <el-timeline-item v-for="change in changeList" :key="change.id" :type="getChangeType(change.change_type)"
            :timestamp="formatDate(change.detected_at)">
            <el-card>
              <div class="change-header">
                <el-tag :type="getChangeType(change.change_type)" size="small">{{ change.change_type }}</el-tag>
                <span class="change-field">{{ change.field_name }}</span>
              </div>
              <div class="change-content">
                <div class="change-item">
                  <span class="label">原值:</span>
                  <span class="value old">{{ change.old_value || '-' }}</span>
                </div>
                <div class="change-item">
                  <span class="label">新值:</span>
                  <span class="value new">{{ change.new_value || '-' }}</span>
                </div>
              </div>
              <div class="change-actions" v-if="!change.is_read">
                <el-button type="primary" size="small" @click="markAsRead(change)">标记已读</el-button>
              </div>
            </el-card>
          </el-timeline-item>
        </el-timeline>
      </div>
    </el-dialog>

    <!-- 对比分析对话框 -->
    <el-dialog v-model="showCompareDialog" title="竞品对比分析" width="1000px">
      <div class="compare-content">
        <el-table :data="compareData" border>
          <el-table-column prop="attribute" label="对比项" width="150" fixed />
          <el-table-column v-for="comp in selectedCompetitors" :key="comp.id" :label="comp.name" min-width="200">
            <template #default="{ row }">
              <div v-if="row.key === 'tags'">
                <el-tag v-for="tag in row.values[comp.id]" :key="tag" size="small" class="tag-item">{{ tag }}</el-tag>
              </div>
              <div v-else-if="row.key === 'is_active'">
                <el-tag :type="row.values[comp.id] ? 'success' : 'info'">
                  {{ row.values[comp.id] ? '活跃' : '停用' }}
                </el-tag>
              </div>
              <div v-else-if="row.key === 'swot'">
                <el-button type="primary" size="small" @click="viewSwot(comp)">查看SWOT</el-button>
              </div>
              <span v-else>{{ row.values[comp.id] || '-' }}</span>
            </template>
          </el-table-column>
        </el-table>

        <div class="compare-charts" v-if="selectedCompetitors.length >= 2">
          <el-row :gutter="20">
            <el-col :span="12">
              <el-card>
                <template #header>产品数量对比</template>
                <div ref="productCountChartRef" class="chart-container"></div>
              </el-card>
            </el-col>
            <el-col :span="12">
              <el-card>
                <template #header>变更活跃度</template>
                <div ref="changeChartRef" class="chart-container"></div>
              </el-card>
            </el-col>
          </el-row>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, nextTick, watch, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import * as echarts from 'echarts'
import {
  Search,
  Plus,
  ScaleToOriginal,
  Aim,
  Goods,
  Warning,
  TrendCharts,
  Location,
  Link
} from '@element-plus/icons-vue'
import { competitorApi } from '@/api/competitor'

const router = useRouter()

// 统计数据
const competitorStats = ref([
  { label: '竞品总数', value: 0, icon: 'Aim', color: '#409EFF' },
  { label: '活跃竞品', value: 0, icon: 'Goods', color: '#67C23A' },
  { label: '产品总数', value: 0, icon: 'TrendCharts', color: '#E6A23C' },
  { label: '未读变更', value: 0, icon: 'Warning', color: '#F56C6C' }
])

// 地区列表
const regions = ref<string[]>([])

// 筛选表单
const filterForm = reactive({
  region: '',
  is_active: undefined as boolean | undefined
})

// 视图模式
const viewMode = ref('card')

// 加载状态
const loading = ref(false)
const productsLoading = ref(false)

// 数据列表
const competitorList = ref<any[]>([])
const productList = ref<any[]>([])
const changeList = ref<any[]>([])

// 分页
const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
})

// 对话框显示状态
const showAddDialog = ref(false)
const showDetailDialog = ref(false)
const showProductsDialog = ref(false)
const showAddProductDialog = ref(false)
const showChangesDialog = ref(false)
const showCompareDialog = ref(false)

// 当前竞品
const currentCompetitor = ref<any>(null)
const swotData = ref<any>({ strengths: [], weaknesses: [], opportunities: [], threats: [] })

// 新增表单
const addForm = reactive({
  name: '',
  region: '',
  website: '',
  tags: [] as string[],
  strengths: '',
  weaknesses: '',
  is_active: true
})

const addFormRef = ref()
const addRules = {
  name: [{ required: true, message: '请输入竞品名称', trigger: 'blur' }],
  region: [{ required: true, message: '请选择地区', trigger: 'change' }]
}

// 产品表单
const productForm = reactive({
  id: undefined as number | undefined,
  name: '',
  category: '',
  price: undefined as number | undefined,
  description: '',
  specifications: {} as Record<string, string>
})

const productFormRef = ref()
const productRules = {
  name: [{ required: true, message: '请输入产品名称', trigger: 'blur' }],
  category: [{ required: true, message: '请选择分类', trigger: 'change' }]
}

const isEditProduct = ref(false)
const productSpecs = ref<{ key: string; value: string }[]>([])

// 选中的竞品
const selectedCompetitors = computed(() => {
  return competitorList.value.filter(c => c.selected)
})

// 对比数据
const compareData = ref<any[]>([])

// 图表引用
const productCountChartRef = ref<HTMLElement>()
const changeChartRef = ref<HTMLElement>()

let productCountChart: echarts.ECharts | null = null
let changeChart: echarts.ECharts | null = null

// 获取地区列表
const fetchRegions = async () => {
  try {
    const res: any = await competitorApi.getRegions()
    regions.value = res
  } catch (error) {
    console.error('获取地区列表失败', error)
  }
}

// 获取竞品列表
const fetchCompetitors = async () => {
  loading.value = true
  try {
    const res: any = await competitorApi.getCompetitors({
      region: filterForm.region,
      is_active: filterForm.is_active
    })
    competitorList.value = res.map((c: any) => ({ ...c, selected: false }))
    pagination.total = res.length

    // 更新统计数据
    updateStats(res)
  } catch (error) {
    ElMessage.error('获取竞品列表失败')
  } finally {
    loading.value = false
  }
}

// 更新统计数据
const updateStats = (data: any[]) => {
  competitorStats.value[0].value = data.length
  competitorStats.value[1].value = data.filter((c: any) => c.is_active).length
}

// 重置筛选
const resetFilter = () => {
  filterForm.region = ''
  filterForm.is_active = undefined
  fetchCompetitors()
}

// 提交新增
const submitAdd = async () => {
  addFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      try {
        const data = {
          ...addForm,
          strengths: addForm.strengths.split('\n').filter(s => s.trim()),
          weaknesses: addForm.weaknesses.split('\n').filter(s => s.trim())
        }
        await competitorApi.createCompetitor(data)
        ElMessage.success('新增成功')
        showAddDialog.value = false
        fetchCompetitors()
        // 重置表单
        addForm.name = ''
        addForm.region = ''
        addForm.website = ''
        addForm.tags = []
        addForm.strengths = ''
        addForm.weaknesses = ''
        addForm.is_active = true
      } catch (error) {
        ElMessage.error('新增失败')
      }
    }
  })
}

// 查看详情
const viewDetail = async (competitor: any) => {
  currentCompetitor.value = competitor
  try {
    const res: any = await competitorApi.getSwot(competitor.id)
    swotData.value = res
  } catch (error) {
    console.error('获取SWOT失败', error)
  }
  showDetailDialog.value = true
}

// 查看产品
const viewProducts = async (competitor: any) => {
  currentCompetitor.value = competitor
  showProductsDialog.value = true
  await fetchProducts(competitor.id)
}

// 获取产品列表
const fetchProducts = async (competitorId: number) => {
  productsLoading.value = true
  try {
    const res: any = await competitorApi.getProducts(competitorId)
    productList.value = res
  } catch (error) {
    ElMessage.error('获取产品列表失败')
  } finally {
    productsLoading.value = false
  }
}

// 编辑产品
const editProduct = (product: any) => {
  isEditProduct.value = true
  productForm.id = product.id
  productForm.name = product.name
  productForm.category = product.category
  productForm.price = product.price
  productForm.description = product.description
  productSpecs.value = Object.entries(product.specifications || {}).map(([key, value]) => ({
    key,
    value: value as string
  }))
  showAddProductDialog.value = true
}

// 删除产品
const deleteProduct = async (product: any) => {
  try {
    await ElMessageBox.confirm('确定要删除这个产品吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await competitorApi.deleteProduct(currentCompetitor.value.id, product.id)
    ElMessage.success('删除成功')
    fetchProducts(currentCompetitor.value.id)
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

// 添加规格
const addSpec = () => {
  productSpecs.value.push({ key: '', value: '' })
}

// 删除规格
const removeSpec = (index: number) => {
  productSpecs.value.splice(index, 1)
}

// 提交产品
const submitProduct = async () => {
  productFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      try {
        const specs: Record<string, string> = {}
        productSpecs.value.forEach(spec => {
          if (spec.key) {
            specs[spec.key] = spec.value
          }
        })

        const data = {
          ...productForm,
          specifications: specs
        }

        if (isEditProduct.value) {
          await competitorApi.updateProduct(currentCompetitor.value.id, productForm.id!, data)
        } else {
          await competitorApi.createProduct(currentCompetitor.value.id, data)
        }
        ElMessage.success(isEditProduct.value ? '更新成功' : '新增成功')
        showAddProductDialog.value = false
        fetchProducts(currentCompetitor.value.id)
      } catch (error) {
        ElMessage.error(isEditProduct.value ? '更新失败' : '新增失败')
      }
    }
  })
}

// 查看变更
const viewChanges = async (competitor: any) => {
  currentCompetitor.value = competitor
  showChangesDialog.value = true
  try {
    const res: any = await competitorApi.getChanges(competitor.id)
    changeList.value = res
  } catch (error) {
    ElMessage.error('获取变更记录失败')
  }
}

// 标记已读
const markAsRead = async (change: any) => {
  try {
    await competitorApi.markChangeAsRead(currentCompetitor.value.id, change.id)
    change.is_read = true
    ElMessage.success('已标记为已读')
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

// 删除竞品
const deleteCompetitor = async (competitor: any) => {
  try {
    await ElMessageBox.confirm('确定要删除这个竞品吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await competitorApi.deleteCompetitor(competitor.id)
    ElMessage.success('删除成功')
    fetchCompetitors()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

// 选择变化
const handleSelectionChange = (selection: any[]) => {
  competitorList.value.forEach(c => {
    c.selected = selection.some(s => s.id === c.id)
  })
}

// 切换选择
const toggleSelection = (competitor: any) => {
  competitor.selected = !competitor.selected
}

// 是否选中
const isSelected = (competitor: any) => {
  return competitor.selected
}

// 获取变更类型
const getChangeType = (type: string) => {
  const map: Record<string, string> = {
    price: 'danger',
    spec: 'warning',
    product: 'primary',
    policy: 'success'
  }
  return map[type] || 'info'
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

// 查看SWOT
const viewSwot = (competitor: any) => {
  viewDetail(competitor)
}

// 初始化对比图表
const initCompareCharts = () => {
  nextTick(() => {
    if (productCountChartRef.value) {
      productCountChart = echarts.init(productCountChartRef.value)
      productCountChart.setOption({
        tooltip: { trigger: 'axis' },
        xAxis: { type: 'category', data: selectedCompetitors.value.map(c => c.name) },
        yAxis: { type: 'value' },
        series: [{
          type: 'bar',
          data: selectedCompetitors.value.map(() => Math.floor(Math.random() * 10) + 1)
        }]
      })
    }

    if (changeChartRef.value) {
      changeChart = echarts.init(changeChartRef.value)
      changeChart.setOption({
        tooltip: { trigger: 'axis' },
        radar: {
          indicator: [
            { name: '价格变动', max: 10 },
            { name: '产品更新', max: 10 },
            { name: '规格调整', max: 10 },
            { name: '政策变化', max: 10 }
          ]
        },
        series: [{
          type: 'radar',
          data: selectedCompetitors.value.map(c => ({
            value: [
              Math.floor(Math.random() * 10),
              Math.floor(Math.random() * 10),
              Math.floor(Math.random() * 10),
              Math.floor(Math.random() * 10)
            ],
            name: c.name
          }))
        }]
      })
    }
  })
}

// 监听对比对话框
watch(showCompareDialog, (newVal) => {
  if (newVal && selectedCompetitors.value.length >= 2) {
    // 生成对比数据
    compareData.value = [
      { attribute: '地区', key: 'region', values: Object.fromEntries(selectedCompetitors.value.map(c => [c.id, c.region])) },
      { attribute: '官网', key: 'website', values: Object.fromEntries(selectedCompetitors.value.map(c => [c.id, c.website])) },
      { attribute: '状态', key: 'is_active', values: Object.fromEntries(selectedCompetitors.value.map(c => [c.id, c.is_active])) },
      { attribute: '标签', key: 'tags', values: Object.fromEntries(selectedCompetitors.value.map(c => [c.id, c.tags])) },
      { attribute: 'SWOT分析', key: 'swot', values: Object.fromEntries(selectedCompetitors.value.map(c => [c.id, true])) }
    ]
    initCompareCharts()
  }
})

onMounted(() => {
  fetchRegions()
  fetchCompetitors()
})
</script>

<style scoped lang="scss">
.competitor-container {
  background-color: #ffffff;
  padding: 20px;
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

.card-view {
  .competitor-card {
    margin-bottom: 20px;
    cursor: pointer;
    transition: all 0.3s;
    :deep(.el-card__body) {
      background-color: #ffffff;
    }

    &:hover {
      transform: translateY(-5px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }

    &.is-selected {
      border: 2px solid #409EFF;
    }

    .card-header-content {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 15px;

      .competitor-info {
        h3 {
          margin: 0 0 5px 0;
          color: #000000;
        }
      }
    }

    .competitor-meta {
      margin-bottom: 15px;

      p {
        margin: 5px 0;
        color: #666666;

        a {
          color: #409EFF;
        }
      }
    }

    .competitor-tags {
      margin-bottom: 15px;

      .tag-item {
        margin-right: 5px;
        margin-bottom: 5px;
      }
    }

    .card-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 5px;
    }
  }
}

.pagination {
  margin-top: 20px;
  justify-content: flex-end;
}

.detail-content {
  .section {
    margin: 20px 0;

    h4 {
      margin-bottom: 15px;
      color: #000000;
    }

    .tag-item {
      margin-right: 10px;
      margin-bottom: 10px;
    }
  }

  .swot-row {
    margin-top: 20px;
  }
}

.dialog-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;

  h3 {
    margin: 0;
    color: #000000;
  }
}

.spec-row {
  display: flex;
  align-items: center;
  margin-bottom: 10px;
}

.spec-item {
  margin: 2px 0;
  color: #333333;
}

.change-header {
  display: flex;
  align-items: center;
  margin-bottom: 10px;

  .change-field {
    margin-left: 10px;
    font-weight: bold;
    color: #000000;
  }
}

.change-content {
  .change-item {
    margin: 5px 0;

    .label {
      color: #666666;
      margin-right: 10px;
    }

    .value {
      &.old {
        color: #F56C6C;
        text-decoration: line-through;
      }

      &.new {
        color: #67C23A;
      }
    }
  }
}

.change-actions {
  margin-top: 10px;
}

.compare-content {
  .tag-item {
    margin-right: 5px;
    margin-bottom: 5px;
  }

  .compare-charts {
    margin-top: 20px;

    .chart-container {
      height: 300px;
    }
  }
}
</style>
