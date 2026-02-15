<template>
  <div class="loading-state" :class="[size, type]">
    <div v-if="type === 'spinner'" class="spinner">
      <div class="spinner-circle"></div>
    </div>
    <div v-else-if="type === 'dots'" class="dots">
      <div class="dot" v-for="i in 3" :key="i"></div>
    </div>
    <div v-else-if="type === 'skeleton'" class="skeleton">
      <div class="skeleton-header"></div>
      <div class="skeleton-content">
        <div class="skeleton-line" v-for="i in 3" :key="i"></div>
      </div>
    </div>
    <div v-if="text" class="loading-text">{{ text }}</div>
  </div>
</template>

<script setup lang="ts">
interface Props {
  type?: 'spinner' | 'dots' | 'skeleton'
  size?: 'small' | 'medium' | 'large'
  text?: string
}

withDefaults(defineProps<Props>(), {
  type: 'spinner',
  size: 'medium',
  text: ''
})
</script>

<style scoped lang="scss">
.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--spacing-xl);
  
  &.small {
    padding: var(--spacing-md);
  }
  
  &.large {
    padding: var(--spacing-2xl);
  }
}

.spinner {
  .spinner-circle {
    width: 40px;
    height: 40px;
    border: 3px solid var(--bg-tertiary);
    border-top-color: var(--accent-yellow);
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }
  
  .small & .spinner-circle {
    width: 24px;
    height: 24px;
    border-width: 2px;
  }
  
  .large & .spinner-circle {
    width: 56px;
    height: 56px;
    border-width: 4px;
  }
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.dots {
  display: flex;
  gap: 8px;
  
  .dot {
    width: 12px;
    height: 12px;
    background-color: var(--accent-yellow);
    border-radius: 50%;
    animation: bounce 1.4s ease-in-out infinite;
    
    &:nth-child(1) { animation-delay: 0s; }
    &:nth-child(2) { animation-delay: 0.2s; }
    &:nth-child(3) { animation-delay: 0.4s; }
  }
  
  .small & .dot {
    width: 8px;
    height: 8px;
  }
  
  .large & .dot {
    width: 16px;
    height: 16px;
  }
}

@keyframes bounce {
  0%, 80%, 100% { transform: scale(0); }
  40% { transform: scale(1); }
}

.skeleton {
  width: 100%;
  max-width: 400px;
  
  .skeleton-header {
    height: 20px;
    background: linear-gradient(90deg, var(--bg-tertiary) 25%, var(--bg-secondary) 50%, var(--bg-tertiary) 75%);
    background-size: 200% 100%;
    animation: shimmer 1.5s infinite;
    border-radius: var(--border-radius-sm);
    margin-bottom: var(--spacing-md);
  }
  
  .skeleton-content {
    .skeleton-line {
      height: 14px;
      background: linear-gradient(90deg, var(--bg-tertiary) 25%, var(--bg-secondary) 50%, var(--bg-tertiary) 75%);
      background-size: 200% 100%;
      animation: shimmer 1.5s infinite;
      border-radius: var(--border-radius-sm);
      margin-bottom: var(--spacing-sm);
      
      &:nth-child(2) { width: 80%; }
      &:nth-child(3) { width: 60%; }
    }
  }
}

@keyframes shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}

.loading-text {
  margin-top: var(--spacing-md);
  color: var(--text-light);
  font-size: 14px;
  animation: pulse 1.5s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 0.6; }
  50% { opacity: 1; }
}
</style>