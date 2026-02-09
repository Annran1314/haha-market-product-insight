<template>
  <div class="settings-view">
    <el-page-header title="系统设置" content="系统配置与模型管理" />
    
    <el-row :gutter="20" class="mt-20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>AI模型配置</span>
          </template>
          
          <el-form :model="aiSettings" label-position="top">
            <el-form-item label="OpenAI API Key">
              <el-input
                v-model="aiSettings.openai_key"
                type="password"
                show-password
                placeholder="sk-..."
              />
            </el-form-item>
            
            <el-form-item label="Anthropic API Key">
              <el-input
                v-model="aiSettings.anthropic_key"
                type="password"
                show-password
                placeholder="sk-ant-..."
              />
            </el-form-item>
            
            <el-form-item label="默认模型">
              <el-select v-model="aiSettings.default_model" style="width: 100%">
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
            
            <el-form-item>
              <el-button type="primary" @click="saveAISettings">保存配置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>爬虫配置</span>
          </template>
          
          <el-form :model="crawlerSettings" label-position="top">
            <el-form-item label="竞品官网爬取频率">
              <el-select v-model="crawlerSettings.competitor_interval" style="width: 100%">
                <el-option label="每6小时" :value="6" />
                <el-option label="每12小时" :value="12" />
                <el-option label="每24小时" :value="24" />
                <el-option label="每48小时" :value="48" />
              </el-select>
            </el-form-item>
            
            <el-form-item label="舆情监测频率">
              <el-select v-model="crawlerSettings.sentiment_interval" style="width: 100%">
                <el-option label="每30分钟" :value="0.5" />
                <el-option label="每小时" :value="1" />
                <el-option label="每2小时" :value="2" />
                <el-option label="每6小时" :value="6" />
              </el-select>
            </el-form-item>
            
            <el-form-item label="代理服务器 (可选)">
              <el-input
                v-model="crawlerSettings.proxy"
                type="textarea"
                :rows="3"
                placeholder="每行一个代理地址，格式: http://ip:port"
              />
            </el-form-item>
            
            <el-form-item>
              <el-button type="primary" @click="saveCrawlerSettings">保存配置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
    </el-row>
    
    <el-row :gutter="20" class="mt-20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>通知设置</span>
          </template>
          
          <el-form :model="notificationSettings" label-position="top">
            <el-form-item>
              <el-checkbox v-model="notificationSettings.email_enabled">
                启用邮件通知
              </el-checkbox>
            </el-form-item>
            
            <el-form-item label="通知邮箱">
              <el-input
                v-model="notificationSettings.email"
                placeholder="admin@example.com"
                :disabled="!notificationSettings.email_enabled"
              />
            </el-form-item>
            
            <el-form-item>
              <el-checkbox v-model="notificationSettings.competitor_alert">
                竞品变更预警
              </el-checkbox>
            </el-form-item>
            
            <el-form-item>
              <el-checkbox v-model="notificationSettings.sentiment_alert">
                负面舆情预警
              </el-checkbox>
            </el-form-item>
            
            <el-form-item>
              <el-button type="primary" @click="saveNotificationSettings">保存配置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>系统信息</span>
          </template>
          
          <el-descriptions :column="1" border>
            <el-descriptions-item label="系统版本">v1.0.0</el-descriptions-item>
            <el-descriptions-item label="最后更新">2024-01-15</el-descriptions-item>
            <el-descriptions-item label="数据库状态">
              <el-tag type="success">正常</el-tag>
            </el-descriptions-item>
            <el-descriptions-item label="爬虫调度器">
              <el-tag type="success">运行中</el-tag>
            </el-descriptions-item>
            <el-descriptions-item label="向量数据库">
              <el-tag type="success">正常</el-tag>
            </el-descriptions-item>
          </el-descriptions>
          
          <div class="system-actions">
            <el-button type="danger" @click="clearCache">清除缓存</el-button>
            <el-button @click="exportData">导出数据</el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { ElMessage } from 'element-plus'

const aiSettings = ref({
  openai_key: '',
  anthropic_key: '',
  default_model: 'gpt-4o'
})

const crawlerSettings = ref({
  competitor_interval: 24,
  sentiment_interval: 1,
  proxy: ''
})

const notificationSettings = ref({
  email_enabled: false,
  email: '',
  competitor_alert: true,
  sentiment_alert: true
})

const saveAISettings = () => {
  ElMessage.success('AI配置已保存')
}

const saveCrawlerSettings = () => {
  ElMessage.success('爬虫配置已保存')
}

const saveNotificationSettings = () => {
  ElMessage.success('通知配置已保存')
}

const clearCache = () => {
  ElMessageBox.confirm('确定要清除系统缓存吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    ElMessage.success('缓存已清除')
  })
}

const exportData = () => {
  ElMessage.info('数据导出功能开发中')
}
</script>

<style scoped lang="scss">
.settings-view {
  background-color: #ffffff;
  padding: 20px;
  
  .mt-20 {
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
  
  :deep(.el-form-item__label) {
    color: #000000;
  }
  
  :deep(.el-checkbox__label) {
    color: #000000;
  }
  
  :deep(.el-descriptions__cell) {
    color: #000000;
    border-color: #e0e0e0;
  }
  
  :deep(.el-descriptions__label) {
    color: #000000;
    font-weight: 600;
  }
  
  .system-actions {
    margin-top: 20px;
    display: flex;
    gap: 12px;
  }
}
</style>
