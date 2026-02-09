<template>
  <div class="knowledge-view">
    <el-page-header title="知识库" content="RAG 检索增强生成系统" />
    
    <el-row :gutter="20" class="mt-20">
      <el-col :span="8">
        <el-card>
          <template #header>
            <span>文档管理</span>
            <el-button type="primary" text @click="showUploadDialog">
              <el-icon><Plus /></el-icon>
              上传
            </el-button>
          </template>
          
          <el-input
            v-model="searchQuery"
            placeholder="搜索文档..."
            prefix-icon="Search"
            clearable
            class="mb-20"
          />
          
          <el-list>
            <el-list-item
              v-for="doc in filteredDocuments"
              :key="doc.id"
              class="doc-item"
            >
              <div class="doc-info">
                <div class="doc-title">
                  <el-icon><Document /></el-icon>
                  {{ doc.title }}
                </div>
                <div class="doc-meta">
                  <el-tag size="small">{{ doc.file_type }}</el-tag>
                  <el-tag
                    size="small"
                    :type="doc.is_processed === 2 ? 'success' : doc.is_processed === 3 ? 'danger' : 'info'"
                  >
                    {{ doc.is_processed === 2 ? '已处理' : doc.is_processed === 3 ? '失败' : '待处理' }}
                  </el-tag>
                  <span class="doc-time">{{ formatTime(doc.created_at) }}</span>
                </div>
              </div>
              <div class="doc-actions">
                <el-button link type="primary" @click="viewDoc(doc)">查看</el-button>
                <el-button link type="danger" @click="deleteDoc(doc)">删除</el-button>
              </div>
            </el-list-item>
          </el-list>
        </el-card>
        
        <el-card class="mt-20">
          <template #header>
            <span>统计信息</span>
          </template>
          <el-descriptions :column="1" border>
            <el-descriptions-item label="文档总数">
              {{ stats.total_documents || 0 }}
            </el-descriptions-item>
            <el-descriptions-item label="向量模型">
              {{ stats.embedding_model || '-' }}
            </el-descriptions-item>
          </el-descriptions>
        </el-card>
      </el-col>
      
      <el-col :span="16">
        <el-card>
          <template #header>
            <span>智能问答</span>
          </template>
          
          <div class="chat-container">
            <div class="chat-messages" ref="chatMessagesRef">
              <div
                v-for="(msg, idx) in chatMessages"
                :key="idx"
                class="message"
                :class="msg.role"
              >
                <div class="message-avatar">
                  <el-avatar :size="36" :icon="msg.role === 'user' ? User : ChatDotRound" />
                </div>
                <div class="message-content">
                  <div class="message-text" v-html="formatMessage(msg.content)"></div>
                  <div v-if="msg.sources" class="message-sources">
                    <el-divider content-position="left">参考来源</el-divider>
                    <el-collapse>
                      <el-collapse-item
                        v-for="(source, sidx) in msg.sources"
                        :key="sidx"
                        :title="source.metadata?.title || '来源 ' + (sidx + 1)"
                      >
                        <p class="source-content">{{ source.content }}</p>
                        <p class="source-score">相关度: {{ source.relevance_score }}</p>
                      </el-collapse-item>
                    </el-collapse>
                  </div>
                </div>
              </div>
            </div>
            
            <div class="chat-input">
              <el-input
                v-model="userQuery"
                type="textarea"
                :rows="3"
                placeholder="输入您的问题，例如：2025年北美市场快速增长的原因是什么"
                @keyup.enter.ctrl="sendQuery"
              />
              <div class="input-actions">
                <el-text type="info" size="small">Ctrl + Enter 发送</el-text>
                <el-button
                  type="primary"
                  :loading="querying"
                  @click="sendQuery"
                  :disabled="!userQuery.trim()"
                >
                  <el-icon><Promotion /></el-icon>
                  发送
                </el-button>
              </div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
    
    <!-- 上传对话框 -->
    <el-dialog v-model="uploadDialogVisible" title="上传文档" width="500px">
      <el-form :model="uploadForm" label-position="top">
        <el-form-item label="标题">
          <el-input v-model="uploadForm.title" placeholder="输入文档标题" />
        </el-form-item>
        <el-form-item label="类别">
          <el-select v-model="uploadForm.category" style="width: 100%">
            <el-option label="产品文档" value="product" />
            <el-option label="市场报告" value="market" />
            <el-option label="技术文档" value="tech" />
            <el-option label="其他" value="other" />
          </el-select>
        </el-form-item>
        <el-form-item label="标签">
          <el-input v-model="uploadForm.tags" placeholder="多个标签用逗号分隔" />
        </el-form-item>
        <el-form-item label="文件">
          <el-upload
            ref="uploadRef"
            drag
            action="/api/v1/knowledge/upload"
            :data="uploadForm"
            :on-success="handleUploadSuccess"
            :on-error="handleUploadError"
            :auto-upload="false"
            accept=".pdf,.docx,.doc,.txt,.html"
          >
            <el-icon class="el-icon--upload"><Upload /></el-icon>
            <div class="el-upload__text">
              拖拽文件到此处或 <em>点击上传</em>
            </div>
            <template #tip>
              <div class="el-upload__tip">
                支持 PDF, Word, TXT, HTML 格式文件
              </div>
            </template>
          </el-upload>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="uploadDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitUpload">上传</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, nextTick } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import dayjs from 'dayjs'
import { knowledgeApi } from '@/api/knowledge'

const documents = ref([])
const stats = ref<any>({})
const searchQuery = ref('')
const chatMessages = ref<any[]>([
  {
    role: 'assistant',
    content: '您好！我是HAHA知识库助手。您可以问我关于公司内部文档的任何问题，我会基于知识库为您提供答案。'
  }
])
const userQuery = ref('')
const querying = ref(false)

const uploadDialogVisible = ref(false)
const uploadForm = ref({
  title: '',
  category: '',
  tags: ''
})
const uploadRef = ref()

const chatMessagesRef = ref<HTMLElement>()

const filteredDocuments = computed(() => {
  if (!searchQuery.value) return documents.value
  return documents.value.filter((doc: any) =>
    doc.title.toLowerCase().includes(searchQuery.value.toLowerCase())
  )
})

// 获取文档列表
const fetchDocuments = async () => {
  try {
    const res: any = await knowledgeApi.getDocuments()
    documents.value = res
  } catch (error) {
    console.error('获取文档失败', error)
  }
}

// 获取统计信息
const fetchStats = async () => {
  try {
    const res: any = await knowledgeApi.getStats()
    stats.value = res
  } catch (error) {
    console.error('获取统计失败', error)
  }
}

// 发送查询
const sendQuery = async () => {
  if (!userQuery.value.trim()) return
  
  const query = userQuery.value.trim()
  chatMessages.value.push({ role: 'user', content: query })
  userQuery.value = ''
  querying.value = true
  
  // 滚动到底部
  nextTick(() => {
    chatMessagesRef.value?.scrollTo(0, chatMessagesRef.value.scrollHeight)
  })
  
  try {
    const res: any = await knowledgeApi.queryKnowledge({
      query,
      top_k: 5
    })
    
    chatMessages.value.push({
      role: 'assistant',
      content: res.answer,
      sources: res.sources,
      confidence: res.confidence
    })
  } catch (error) {
    chatMessages.value.push({
      role: 'assistant',
      content: '抱歉，查询失败，请稍后再试。'
    })
  } finally {
    querying.value = false
    nextTick(() => {
      chatMessagesRef.value?.scrollTo(0, chatMessagesRef.value.scrollHeight)
    })
  }
}

const showUploadDialog = () => {
  uploadDialogVisible.value = true
}

const submitUpload = () => {
  uploadRef.value?.submit()
}

const handleUploadSuccess = () => {
  ElMessage.success('上传成功')
  uploadDialogVisible.value = false
  fetchDocuments()
  fetchStats()
}

const handleUploadError = () => {
  ElMessage.error('上传失败')
}

const viewDoc = (doc: any) => {
  ElMessage.info('查看文档功能开发中')
}

const deleteDoc = async (doc: any) => {
  try {
    await ElMessageBox.confirm('确定要删除这个文档吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await knowledgeApi.deleteDocument(doc.id)
    ElMessage.success('删除成功')
    fetchDocuments()
    fetchStats()
  } catch (error) {
    // 取消删除
  }
}

const formatTime = (time: string) => {
  return dayjs(time).format('YYYY-MM-DD')
}

const formatMessage = (content: string) => {
  // 简单的换行处理
  return content.replace(/\n/g, '<br>')
}

onMounted(() => {
  fetchDocuments()
  fetchStats()
})
</script>

<style scoped lang="scss">
.knowledge-view {
  background-color: #ffffff;
  padding: 20px;
  
  .mt-20 {
    margin-top: 20px;
  }
  
  .mb-20 {
    margin-bottom: 20px;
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
  
  .doc-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px;
    border-bottom: 1px solid #e0e0e0;
    background-color: #ffffff;
    
    .doc-info {
      flex: 1;
      
      .doc-title {
        display: flex;
        align-items: center;
        gap: 8px;
        font-weight: 500;
        color: #000000;
      }
      
      .doc-meta {
        margin-top: 8px;
        display: flex;
        align-items: center;
        gap: 8px;
        
        .doc-time {
          font-size: 12px;
          color: #666666;
        }
      }
    }
    
    .doc-actions {
      display: flex;
      gap: 8px;
    }
  }
  
  .chat-container {
    display: flex;
    flex-direction: column;
    height: 600px;
    
    .chat-messages {
      flex: 1;
      overflow-y: auto;
      padding: 16px;
      background-color: #f8f9fa;
      border-radius: 8px;
      margin-bottom: 16px;
      
      .message {
        display: flex;
        gap: 12px;
        margin-bottom: 16px;
        
        &.user {
          flex-direction: row-reverse;
          
          .message-content {
            background-color: #409EFF;
            color: #fff;
          }
        }
        
        &.assistant {
          .message-content {
            background-color: #ffffff;
            border: 1px solid #e0e0e0;
            color: #000000;
          }
        }
        
        .message-content {
          max-width: 80%;
          padding: 12px 16px;
          border-radius: 8px;
          line-height: 1.6;
          
          .message-sources {
            margin-top: 12px;
            
            .source-content {
              color: #333333;
              font-size: 13px;
            }
            
            .source-score {
              color: #666666;
              font-size: 12px;
              margin-top: 4px;
            }
          }
        }
      }
    }
    
    .chat-input {
      .input-actions {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 8px;
        color: #000000;
      }
    }
  }
  
  :deep(.el-descriptions__cell) {
    color: #000000;
    border-color: #e0e0e0;
  }
  
  :deep(.el-descriptions__label) {
    color: #000000;
    font-weight: 600;
  }
}
</style>
