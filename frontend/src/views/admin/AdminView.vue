<template>
  <div class="admin-container">
    <el-page-header title="后台管理" @back="goBack" />
    
    <el-row :gutter="20" class="admin-stats">
      <el-col :span="6" v-for="stat in systemStats" :key="stat.label">
        <el-card shadow="hover">
          <div class="stat-item">
            <div class="stat-icon" :style="{ backgroundColor: stat.color }">
              <el-icon :size="24"><component :is="stat.icon" /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stat.value }}</div>
              <div class="stat-label">{{ stat.label }}</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="admin-content">
      <el-col :span="16">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>系统日志</span>
              <el-button type="primary" size="small" @click="refreshLogs">
                <el-icon><Refresh /></el-icon>刷新
              </el-button>
            </div>
          </template>
          <el-timeline>
            <el-timeline-item
              v-for="log in systemLogs"
              :key="log.id"
              :type="log.type"
              :timestamp="log.time"
            >
              {{ log.message }}
            </el-timeline-item>
          </el-timeline>
        </el-card>
      </el-col>
      
      <el-col :span="8">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>系统状态</span>
            </div>
          </template>
          <div class="status-list">
            <div v-for="status in serviceStatus" :key="status.name" class="status-item">
              <span>{{ status.name }}</span>
              <el-tag :type="status.status === 'running' ? 'success' : 'danger'" size="small">
                {{ status.status === 'running' ? '运行中' : '已停止' }}
              </el-tag>
            </div>
          </div>
        </el-card>

        <el-card class="quick-actions">
          <template #header>
            <div class="card-header">
              <span>快捷操作</span>
            </div>
          </template>
          <div class="action-buttons">
            <el-button type="primary" @click="showUserDialog = true">
              <el-icon><User /></el-icon>用户管理
            </el-button>
            <el-button type="warning" @click="showTaskDialog = true">
              <el-icon><Timer /></el-icon>定时任务
            </el-button>
            <el-button type="info" @click="backupDatabase">
              <el-icon><Download /></el-icon>数据备份
            </el-button>
            <el-button type="danger" @click="clearCache">
              <el-icon><Delete /></el-icon>清理缓存
            </el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 用户管理对话框 -->
    <el-dialog v-model="showUserDialog" title="用户管理" width="800px">
      <el-table :data="userList" style="width: 100%">
        <el-table-column prop="username" label="用户名" />
        <el-table-column prop="email" label="邮箱" />
        <el-table-column prop="role" label="角色">
          <template #default="{ row }">
            <el-tag :type="row.role === 'admin' ? 'danger' : 'info'">
              {{ row.role === 'admin' ? '管理员' : '普通用户' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="is_active" label="状态">
          <template #default="{ row }">
            <el-switch v-model="row.is_active" @change="toggleUserStatus(row)" />
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="editUser(row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteUser(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <template #footer>
        <el-button @click="showUserDialog = false">关闭</el-button>
        <el-button type="primary" @click="showAddUserDialog = true">添加用户</el-button>
      </template>
    </el-dialog>

    <!-- 定时任务对话框 -->
    <el-dialog v-model="showTaskDialog" title="定时任务管理" width="700px">
      <el-table :data="taskList" style="width: 100%">
        <el-table-column prop="name" label="任务名称" />
        <el-table-column prop="schedule" label="执行周期" />
        <el-table-column prop="last_run" label="上次执行" />
        <el-table-column prop="status" label="状态">
          <template #default="{ row }">
            <el-tag :type="row.status === 'active' ? 'success' : 'info'">
              {{ row.status === 'active' ? '启用' : '停用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button 
              :type="row.status === 'active' ? 'warning' : 'success'" 
              size="small"
              @click="toggleTask(row)"
            >
              {{ row.status === 'active' ? '停用' : '启用' }}
            </el-button>
            <el-button type="primary" size="small" @click="runTaskNow(row)">立即执行</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-dialog>

    <!-- 添加用户对话框 -->
    <el-dialog v-model="showAddUserDialog" title="添加用户" width="600px">
      <el-form :model="addUserForm" label-width="100px" :rules="addUserRules" ref="addUserFormRef">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="addUserForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="addUserForm.email" type="email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="addUserForm.password" type="password" placeholder="请输入密码" show-password />
        </el-form-item>
        <el-form-item label="角色" prop="role">
          <el-select v-model="addUserForm.role" placeholder="选择角色">
            <el-option label="管理员" value="admin" />
            <el-option label="普通用户" value="user" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddUserDialog = false">取消</el-button>
        <el-button type="primary" @click="submitAddUser">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminApi } from '@/api/admin'
import {
  DataLine,
  User,
  Timer,
  Refresh,
  Download,
  Delete,
  Cpu,
  Document,
  Database
} from '@element-plus/icons-vue'

const router = useRouter()

// 系统统计
const systemStats = ref([
  { label: '总用户数', value: 0, icon: 'User', color: '#409EFF' },
  { label: 'API调用次数', value: '0', icon: 'DataLine', color: '#67C23A' },
  { label: '数据库存储', value: '0GB', icon: 'Database', color: '#E6A23C' },
  { label: '系统运行时间', value: '0天', icon: 'Cpu', color: '#F56C6C' }
])

// 系统日志
const systemLogs = ref<any[]>([])

// 服务状态
const serviceStatus = ref<any[]>([])

// 用户列表
const userList = ref<any[]>([])

// 定时任务
const taskList = ref<any[]>([])

const showUserDialog = ref(false)
const showTaskDialog = ref(false)
const showAddUserDialog = ref(false)
const loading = ref(false)

// 添加用户表单
const addUserForm = ref({
  username: '',
  email: '',
  password: '',
  role: 'user'
})

const addUserRules = ref({
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '长度在 3 到 20 个字符', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱地址', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少 6 位', trigger: 'blur' }
  ],
  role: [
    { required: true, message: '请选择角色', trigger: 'change' }
  ]
})

const addUserFormRef = ref<any>(null)

const submitAddUser = async () => {
  if (!addUserFormRef.value) return
  
  try {
    await addUserFormRef.value.validate()
    await adminApi.createUser(addUserForm.value)
    ElMessage.success('添加用户成功')
    showAddUserDialog.value = false
    // 重置表单
    addUserForm.value = {
      username: '',
      email: '',
      password: '',
      role: 'user'
    }
    // 刷新用户列表
    await fetchUsers()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('添加失败')
    }
  }
}

const goBack = () => {
  router.push('/')
}

// 获取系统统计
const fetchSystemStats = async () => {
  try {
    const res: any = await adminApi.getSystemStats()
    systemStats.value = [
      { label: '总用户数', value: res.total_users, icon: 'User', color: '#409EFF' },
      { label: 'API调用次数', value: res.api_calls, icon: 'DataLine', color: '#67C23A' },
      { label: '数据库存储', value: res.db_size, icon: 'Database', color: '#E6A23C' },
      { label: '系统运行时间', value: res.uptime_days + '天', icon: 'Cpu', color: '#F56C6C' }
    ]
  } catch (error) {
    console.error('获取系统统计失败', error)
  }
}

// 获取系统日志
const fetchSystemLogs = async () => {
  try {
    const res: any = await adminApi.getSystemLogs(100)
    systemLogs.value = res.logs
  } catch (error) {
    console.error('获取系统日志失败', error)
  }
}

// 获取服务状态
const fetchServiceStatus = async () => {
  try {
    const res: any = await adminApi.getServiceStatus()
    serviceStatus.value = res.services
  } catch (error) {
    console.error('获取服务状态失败', error)
  }
}

// 获取用户列表
const fetchUsers = async () => {
  try {
    const res: any = await adminApi.getUsers()
    userList.value = res.users
  } catch (error) {
    console.error('获取用户列表失败', error)
  }
}

// 获取定时任务
const fetchTasks = async () => {
  try {
    const res: any = await adminApi.getScheduledTasks()
    taskList.value = res.tasks
  } catch (error) {
    console.error('获取定时任务失败', error)
  }
}

const refreshLogs = async () => {
  await fetchSystemLogs()
  ElMessage.success('日志已刷新')
}

const toggleUserStatus = async (user: any) => {
  try {
    await adminApi.updateUser(user.id, { is_active: user.is_active })
    ElMessage.success(`用户 ${user.username} 状态已更新`)
  } catch (error) {
    ElMessage.error('更新失败')
  }
}

const editUser = (user: any) => {
  ElMessage.info(`编辑用户: ${user.username}`)
}

const deleteUser = async (user: any) => {
  try {
    await ElMessageBox.confirm(`确定要删除用户 ${user.username} 吗？`, '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await adminApi.deleteUser(user.id)
    await fetchUsers()
    ElMessage.success('删除成功')
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const toggleTask = async (task: any) => {
  try {
    await adminApi.toggleTask(task.id)
    task.status = task.status === 'active' ? 'inactive' : 'active'
    ElMessage.success(`任务 ${task.name} 已${task.status === 'active' ? '启用' : '停用'}`)
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

const runTaskNow = async (task: any) => {
  try {
    await adminApi.runTaskNow(task.id)
    ElMessage.success(`任务 ${task.name} 已开始执行`)
  } catch (error) {
    ElMessage.error('执行失败')
  }
}

const backupDatabase = async () => {
  try {
    await ElMessageBox.confirm('确定要备份数据库吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'info'
    })
    await adminApi.backupDatabase()
    ElMessage.success('数据库备份成功')
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('备份失败')
    }
  }
}

const clearCache = async () => {
  try {
    await ElMessageBox.confirm('确定要清理系统缓存吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await adminApi.clearCache()
    ElMessage.success('缓存清理成功')
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error('清理失败')
    }
  }
}

onMounted(() => {
  fetchSystemStats()
  fetchSystemLogs()
  fetchServiceStatus()
  fetchUsers()
  fetchTasks()
})
</script>

<style scoped lang="scss">
.admin-container {
  background-color: #ffffff;
  padding: 20px;
}

.admin-stats {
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

.admin-content {
  margin-top: 20px;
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

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  color: #000000;
}

.status-list {
  .status-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 0;
    border-bottom: 1px solid #e0e0e0;
    color: #000000;
    
    &:last-child {
      border-bottom: none;
    }
  }
}

.quick-actions {
  margin-top: 20px;
}

.action-buttons {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  
  .el-button {
    width: 100%;
  }
}
</style>
