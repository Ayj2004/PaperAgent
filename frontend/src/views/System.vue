<template>
  <el-card title="系统参数配置">
    <el-descriptions :column="1" border>
      <el-descriptions-item label="评级维度">{{ config.dimensions.join('、') }}</el-descriptions-item>
      <el-descriptions-item label="模型融合权重">{{ config.weights.join('、') }}</el-descriptions-item>
      <el-descriptions-item label="NDCG阈值">{{ config.ndcg_threshold }}</el-descriptions-item>
    </el-descriptions>
  </el-card>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getSystemConfig } from '@/api'
const config = ref({})
onMounted(async () => {
  const res = await getSystemConfig()
  config.value = res.data
})
</script>