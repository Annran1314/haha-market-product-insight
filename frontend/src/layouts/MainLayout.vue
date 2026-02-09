<template>
  <el-container class="main-layout">
    <!-- 侧边栏 -->
    <el-aside width="200px" class="sidebar">
      <div class="logo-sidebar">
        <div class="haha-logo-small">HAHA</div>
      </div>
      
      <el-menu
        :default-active="activeMenu"
        class="sidebar-menu"
        router
        background-color="var(--bg-tertiary)"
        text-color="var(--text-light)"
        active-text-color="var(--accent-yellow)"
      >
        <el-menu-item v-for="item in menuItems" :key="item.path" :index="item.path">
          <el-icon>
            <component :is="item.icon" />
          </el-icon>
          <span>{{ item.title }}</span>
        </el-menu-item>
      </el-menu>
    </el-aside>
    
    <el-container>
      <!-- 顶部导航 -->
      <el-header class="header">
        <div class="header-left">
          <div class="haha-logo" :class="{ 'ai-thinking': isAiThinking }">HAHA</div>
          <div class="header-title">市场&产品洞察</div>
          <breadcrumb class="breadcrumb" />
        </div>
        <div class="header-right">
          <el-badge :value="alertCount" class="alert-badge" v-if="alertCount > 0">
            <el-icon size="20"><Bell /></el-icon>
          </el-badge>
          <el-dropdown @command="handleCommand">
            <span class="user-info">
              <el-avatar :size="32" :icon="UserFilled" />
              <span class="username">管理员</span>
              <el-icon><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">个人中心</el-dropdown-item>
                <el-dropdown-item command="settings">系统设置</el-dropdown-item>
                <el-dropdown-item divided command="logout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>
      
      <!-- 主内容区 -->
      <el-main class="main-content">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup lang="ts">
import { computed, ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { ElMessage, ElMessageBox } from 'element-plus'
import { dashboardApi } from '@/api/dashboard'
import Breadcrumb from '@/components/Breadcrumb.vue'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const alertCount = ref(0)
const isAiThinking = ref(false)

const activeMenu = computed(() => route.path)

const menuItems = [
  { path: '/dashboard', title: '数据看板', icon: 'DataLine' },
  { path: '/market', title: '市场洞察', icon: 'TrendCharts' },
  { path: '/sentiment', title: '舆情分析', icon: 'ChatDotRound' },
  { path: '/competitor', title: '竞品管理', icon: 'Aim' },
  { path: '/product-analysis', title: '产品分析', icon: 'DocumentChecked' },
  { path: '/knowledge', title: '知识库', icon: 'Collection' },
  { path: '/crawler', title: '数据采集', icon: 'Download' },
  { path: '/settings', title: '系统设置', icon: 'Setting' },
  { path: '/admin', title: '后台管理', icon: 'Tools' }
]

const handleCommand = (command: string) => {
  switch (command) {
    case 'profile':
      ElMessage.info('个人中心功能开发中')
      break
    case 'settings':
      router.push('/settings')
      break
    case 'logout':
      ElMessageBox.confirm('确定要退出登录吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(() => {
        userStore.logout()
        router.push('/login')
        ElMessage.success('已退出登录')
      })
      break
  }
}

// 模拟AI思考过程
const simulateAiThinking = () => {
  isAiThinking.value = true
  setTimeout(() => {
    isAiThinking.value = false
  }, 3000)
}

// 获取预警数量
const fetchAlertCount = async () => {
  try {
    // 开始AI思考
    isAiThinking.value = true
    const res: any = await dashboardApi.getRecentAlerts(10)
    alertCount.value = res.alerts?.length || 0
  } catch (error) {
    console.error('获取预警失败', error)
  } finally {
    // 结束AI思考
    setTimeout(() => {
      isAiThinking.value = false
    }, 1000)
  }
}

// 监听路由变化，模拟AI思考
watch(() => route.path, () => {
  simulateAiThinking()
})

onMounted(() => {
  fetchAlertCount()
})
</script>

<style scoped lang="scss">
.main-layout {
  height: 100vh;
}

.sidebar {
  background-color: var(--bg-tertiary);
  
  .logo-sidebar {
      height: 60px;
      display: flex;
      align-items: center;
      justify-content: center;
      border-bottom: 1px solid var(--border-dark);
      
      .haha-logo-small {
        font-size: 24px;
        font-weight: 700;
        color: #000000;
        letter-spacing: 1px;
      }
    }
    
    .sidebar-menu {
      border-right: none;
      
      .el-menu-item {
        margin: 0;
        height: 56px;
        line-height: 56px;
        font-size: 16px;
        font-weight: 600;
        
        span {
          color: #000000;
        }
        
        &.is-active {
          background-color: rgba(255, 215, 0, 0.1);
        }
      }
    }
}

.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background-color: var(--bg-primary);
  box-shadow: 0 1px 4px rgba(0, 21, 41, 0.08);
  height: 60px;
  padding: 0 var(--spacing-xl);
  
  .header-left {
      display: flex;
      align-items: center;
      gap: var(--spacing-lg);
      
      .haha-logo {
        font-size: 24px;
        font-weight: 700;
        color: #000000;
        letter-spacing: 1px;
      }
      
      .header-title {
        font-size: 18px;
        color: #333333;
        font-weight: 600;
      }
      
      .breadcrumb {
        margin-left: var(--spacing-lg);
      }
    }
  
  .header-right {
    display: flex;
    align-items: center;
    gap: var(--spacing-xl);
    
    .alert-badge {
      cursor: pointer;
      color: var(--text-secondary);
      
      .el-icon {
        font-size: 20px;
      }
    }
    
    .user-info {
      display: flex;
      align-items: center;
      gap: var(--spacing-md);
      cursor: pointer;
      
      .username {
        font-size: 14px;
        color: var(--text-secondary);
      }
      
      .el-icon {
        color: var(--text-secondary);
      }
    }
  }
}

.main-content {
  background-color: var(--bg-primary);
  padding: var(--spacing-xl);
  overflow-y: auto;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

// 响应式设计
@media (max-width: 768px) {
  .sidebar {
    width: 60px !important;
    
    .logo-sidebar {
      justify-content: center;
      
      .haha-logo-small {
        font-size: 16px;
        color: #000000;
      }
    }
    
    .sidebar-menu {
      .el-menu-item {
        text-align: center;
        font-size: 14px;
        
        span {
          display: none;
        }
      }
    }
  }
  
  .header {
    padding: 0 var(--spacing-lg);
    
    .header-left {
      gap: var(--spacing-md);
      
      .haha-logo {
        font-size: 20px;
        color: #000000;
      }
      
      .header-title {
        display: none;
      }
      
      .breadcrumb {
        margin-left: var(--spacing-md);
      }
    }
    
    .header-right {
      gap: var(--spacing-lg);
      
      .user-info {
        .username {
          display: none;
        }
      }
    }
  }
  
  .main-content {
    padding: var(--spacing-lg);
  }
}

// 4K分辨率优化
@media (min-width: 3840px) {
  .sidebar {
    width: 240px !important;
    
    .logo-sidebar {
      height: 72px;
      
      .haha-logo-small {
        font-size: 28px;
        color: #000000;
      }
    }
    
    .sidebar-menu {
      .el-menu-item {
        height: 64px;
        line-height: 64px;
        font-size: 18px;
        font-weight: 600;
        
        span {
          color: #000000;
        }
        
        .el-icon {
          font-size: 20px;
        }
      }
    }
  }
  
  .header {
    height: 72px;
    padding: 0 var(--spacing-2xl);
    
    .header-left {
      .haha-logo {
        font-size: 28px;
        color: #000000;
      }
      
      .header-title {
        font-size: 20px;
        color: #333333;
        font-weight: 600;
      }
    }
  }
  
  .main-content {
    padding: var(--spacing-2xl);
  }
}
</style>
