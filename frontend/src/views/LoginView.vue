<template>
  <div class="login-container">
    <div class="login-box">
      <div class="login-header">
        <div class="haha-logo">HAHA</div>
        <h1>市场&产品洞察</h1>
        <p>从情报感知到战略决策的闭环引擎</p>
      </div>
      
      <!-- AI搜索框 -->
      <div class="ai-search-section">
        <el-input
          v-model="searchQuery"
          placeholder="输入产品型号或市场关键词"
          size="large"
          class="ai-search-input"
          :prefix-icon="Search"
        />
      </div>
      
      <el-form
        ref="loginFormRef"
        :model="loginForm"
        :rules="loginRules"
        class="login-form"
        @keyup.enter="handleLogin"
      >
        <el-form-item prop="username">
          <el-input
            v-model="loginForm.username"
            placeholder="用户名"
            size="large"
            :prefix-icon="User"
          />
        </el-form-item>
        
        <el-form-item prop="password">
          <el-input
            v-model="loginForm.password"
            type="password"
            placeholder="密码"
            size="large"
            :prefix-icon="Lock"
            show-password
          />
        </el-form-item>
        
        <el-form-item>
          <el-button
            type="primary"
            size="large"
            class="login-btn"
            :loading="loading"
            @click="handleLogin"
          >
            登录
          </el-button>
        </el-form-item>
      </el-form>
      
      <div class="login-tips">
        <p>演示账号: admin / admin123</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import { User, Lock, Search } from '@element-plus/icons-vue'

const router = useRouter()
const userStore = useUserStore()

const loginFormRef = ref()
const loading = ref(false)
const searchQuery = ref('')

const loginForm = reactive({
  username: 'admin',
  password: 'admin123'
})

const loginRules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

const handleLogin = async () => {
  const valid = await loginFormRef.value?.validate().catch(() => false)
  if (!valid) return
  
  loading.value = true
  
  try {
    // 模拟登录
    await new Promise(resolve => setTimeout(resolve, 1000))
    
    // 设置token
    userStore.setToken('demo-token-' + Date.now())
    userStore.setUserInfo({
      username: loginForm.username,
      role: 'admin'
    })
    
    ElMessage.success('登录成功')
    router.push('/')
  } catch (error) {
    ElMessage.error('登录失败')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped lang="scss">
.login-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: var(--bg-primary);
  padding: var(--spacing-xl);
  
  .login-box {
    width: 480px;
    padding: var(--spacing-2xl);
    background-color: var(--bg-primary);
    border-radius: var(--border-radius-lg);
    box-shadow: var(--shadow-lg);
    border: 1px solid var(--border-light);
    
    .login-header {
      text-align: center;
      margin-bottom: var(--spacing-xl);
      
      .haha-logo {
        font-size: 48px;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: var(--spacing-lg);
        letter-spacing: 2px;
      }
      
      h1 {
        font-size: 28px;
        color: var(--text-primary);
        margin-bottom: var(--spacing-md);
        font-weight: 600;
      }
      
      p {
        font-size: 16px;
        color: var(--text-secondary);
        margin: 0;
      }
    }
    
    .ai-search-section {
      margin-bottom: var(--spacing-xl);
      
      .ai-search-input {
        width: 100%;
        border: 1px solid var(--accent-yellow);
        border-radius: var(--border-radius-md);
        padding: var(--spacing-md);
        font-size: 16px;
        background-color: var(--bg-primary);
        box-shadow: 0 0 10px rgba(255, 215, 0, 0.2);
        animation: aiPulse 2s infinite;
        
        &:focus {
          border-color: var(--accent-yellow);
          box-shadow: 0 0 20px rgba(255, 215, 0, 0.4);
        }
      }
    }
    
    .login-form {
      margin-bottom: var(--spacing-lg);
      
      .login-btn {
        width: 100%;
        background-color: var(--accent-yellow);
        color: var(--text-primary);
        font-weight: 600;
        padding: var(--spacing-md);
        border: none;
        border-radius: var(--border-radius-md);
        box-shadow: 0 2px 4px rgba(255, 215, 0, 0.3);
        transition: all var(--transition-fast);
        
        &:hover {
          background-color: #ffed4e;
          box-shadow: 0 4px 8px rgba(255, 215, 0, 0.4);
          transform: translateY(-1px);
        }
      }
    }
    
    .login-tips {
      margin-top: var(--spacing-lg);
      text-align: center;
      color: var(--text-secondary);
      font-size: 14px;
    }
  }
}

@keyframes aiPulse {
  0%, 100% {
    box-shadow: 0 0 10px rgba(255, 215, 0, 0.2);
  }
  50% {
    box-shadow: 0 0 20px rgba(255, 215, 0, 0.4);
  }
}

// 响应式设计
@media (max-width: 768px) {
  .login-container {
    padding: var(--spacing-lg);
    
    .login-box {
      width: 100%;
      max-width: 420px;
      padding: var(--spacing-xl);
      
      .login-header {
        .haha-logo {
          font-size: 36px;
        }
        
        h1 {
          font-size: 24px;
        }
      }
    }
  }
}

// 4K分辨率优化
@media (min-width: 3840px) {
  .login-container {
    .login-box {
      width: 560px;
      padding: 64px;
      
      .login-header {
        .haha-logo {
          font-size: 56px;
        }
        
        h1 {
          font-size: 32px;
        }
        
        p {
          font-size: 18px;
        }
      }
      
      .ai-search-section {
        .ai-search-input {
          font-size: 18px;
          padding: 16px;
        }
      }
    }
  }
}
</style>
