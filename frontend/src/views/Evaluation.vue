<template>
  <el-card title="多智能体智能评级">
    <el-button type="primary" @click="start" :loading="loading">开始智能评级</el-button>
  </el-card>
</template>

<script setup>
import { ref } from 'vue'
import { startEvaluate } from '@/api'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
const route = useRoute(), router = useRouter()
const loading = ref(false)
const start = async () => {
  loading.value = true
  await startEvaluate({ thesis_id: route.params.id })
  loading.value = false
  ElMessage.success('评级完成')
  router.push(`/result/${route.params.id}`)
}
</script>