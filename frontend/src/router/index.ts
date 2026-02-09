import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/login',
      name: 'Login',
      component: () => import('@/views/LoginView.vue'),
      meta: { public: true }
    },
    {
      path: '/',
      name: 'Layout',
      component: () => import('@/layouts/MainLayout.vue'),
      redirect: '/dashboard',
      children: [
        {
          path: 'dashboard',
          name: 'Dashboard',
          component: () => import('@/views/DashboardView.vue'),
          meta: { title: '数据看板', icon: 'DataLine' }
        },
        {
          path: 'market',
          name: 'Market',
          component: () => import('@/views/market/MarketView.vue'),
          meta: { title: '市场洞察', icon: 'TrendCharts' }
        },
        {
      path: 'ai-analysis',
      name: 'AIAnalysis',
      component: () => import('@/views/sentiment/SentimentView.vue'),
      meta: { title: '舆情分析', icon: 'DataAnalysis' }
    },
    {
      path: 'sentiment',
      redirect: '/ai-analysis'
    },
        {
          path: 'competitor',
          name: 'Competitor',
          component: () => import('@/views/competitor/CompetitorView.vue'),
          meta: { title: '竞品管理', icon: 'Aim' }
        },
        {
          path: 'product-analysis',
          name: 'ProductAnalysis',
          component: () => import('@/views/product-analysis/ProductAnalysisView.vue'),
          meta: { title: '产品分析', icon: 'DocumentChecked' }
        },
        {
          path: 'knowledge',
          name: 'Knowledge',
          component: () => import('@/views/knowledge/KnowledgeView.vue'),
          meta: { title: '知识库', icon: 'Collection' }
        },
        {
          path: 'crawler',
          name: 'Crawler',
          component: () => import('@/views/crawler/CrawlerView.vue'),
          meta: { title: '数据采集', icon: 'Download' }
        },
        {
          path: 'settings',
          name: 'Settings',
          component: () => import('@/views/settings/SettingsView.vue'),
          meta: { title: '系统设置', icon: 'Setting' }
        },
        {
          path: 'admin',
          name: 'Admin',
          component: () => import('@/views/admin/AdminView.vue'),
          meta: { title: '后台管理', icon: 'Tools', adminOnly: true }
        }
      ]
    }
  ]
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const userStore = useUserStore()
  
  if (!to.meta.public && !userStore.token) {
    next('/login')
  } else {
    next()
  }
})

export default router
