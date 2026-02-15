<template>
  <div class="empty-state" :class="size">
    <div class="empty-icon">
      <el-icon :size="iconSize">
        <component :is="iconComponent" />
      </el-icon>
    </div>
    <h3 class="empty-title">{{ title }}</h3>
    <p class="empty-description">{{ description }}</p>
    <div class="empty-actions" v-if="actions.length > 0">
      <el-button
        v-for="action in actions"
        :key="action.text"
        :type="action.type || 'primary'"
        :size="buttonSize"
        @click="action.handler"
      >
        <el-icon v-if="action.icon">
          <component :is="action.icon" />
        </el-icon>
        {{ action.text }}
      </el-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface EmptyAction {
  text: string
  type?: 'primary' | 'success' | 'warning' | 'danger' | 'info'
  icon?: any
  handler: () => void
}

interface Props {
  icon?: any
  title?: string
  description?: string
  actions?: EmptyAction[]
  size?: 'small' | 'medium' | 'large'
}

const props = withDefaults(defineProps<Props>(), {
  title: '暂无数据',
  description: '当前没有可显示的内容',
  actions: () => [],
  size: 'medium'
})

const iconComponent = computed(() => props.icon || 'DataLine')
const iconSize = computed(() => {
  const sizeMap = {
    small: 48,
    medium: 64,
    large: 96
  }
  return sizeMap[props.size]
})

const buttonSize = computed(() => {
  const sizeMap = {
    small: 'small',
    medium: 'default',
    large: 'large'
  }
  return sizeMap[props.size]
})
</script>

<style scoped lang="scss">
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--spacing-2xl);
  text-align: center;
  
  &.small {
    padding: var(--spacing-xl);
    
    .empty-icon {
      width: 48px;
      height: 48px;
    }
    
    .empty-title {
      font-size: 16px;
    }
    
    .empty-description {
      font-size: 13px;
    }
  }
  
  &.medium {
    padding: var(--spacing-2xl);
    
    .empty-icon {
      width: 64px;
      height: 64px;
    }
    
    .empty-title {
      font-size: 18px;
    }
    
    .empty-description {
      font-size: 14px;
    }
  }
  
  &.large {
    padding: 48px;
    
    .empty-icon {
      width: 96px;
      height: 96px;
    }
    
    .empty-title {
      font-size: 20px;
    }
    
    .empty-description {
      font-size: 15px;
    }
  }
  
  .empty-icon {
    color: var(--text-light);
    opacity: 0.5;
    margin-bottom: var(--spacing-md);
    transition: all var(--transition-normal);
    
    &:hover {
      opacity: 0.7;
      transform: scale(1.05);
    }
  }
  
  .empty-title {
    color: var(--text-secondary);
    font-weight: 600;
    margin-bottom: var(--spacing-sm);
  }
  
  .empty-description {
    color: var(--text-light);
    max-width: 400px;
    margin-bottom: var(--spacing-lg);
    line-height: 1.6;
  }
  
  .empty-actions {
    display: flex;
    gap: var(--spacing-sm);
    flex-wrap: wrap;
    justify-content: center;
  }
}

@media (max-width: 768px) {
  .empty-state {
    padding: var(--spacing-xl);
    
    .empty-description {
      max-width: 100%;
      font-size: 13px;
    }
    
    .empty-actions {
      flex-direction: column;
      width: 100%;
      
      .el-button {
        width: 100%;
      }
    }
  }
}
</style>