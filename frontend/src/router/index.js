import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue')
  },
  {
    path: '/',
    redirect: '/dashboard',
    component: () => import('@/components/Layout.vue'),
    children: [
      { path: 'dashboard', component: () => import('@/views/Dashboard.vue'), meta: { title: '首页' }},
      { path: 'upload', component: () => import('@/views/ThesisUpload.vue'), meta: { title: '论文上传' }},
      { path: 'list', component: () => import('@/views/ThesisList.vue'), meta: { title: '论文列表' }},
      { path: 'evaluate/:id', component: () => import('@/views/Evaluation.vue'), meta: { title: '智能评级' }},
      { path: 'result/:id', component: () => import('@/views/Result.vue'), meta: { title: '评级结果' }},
      { path: 'system', component: () => import('@/views/System.vue'), meta: { title: '系统配置' }}
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router