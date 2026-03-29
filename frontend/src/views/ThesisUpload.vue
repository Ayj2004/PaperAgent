<template>
  <el-card title="论文多模态解析上传">
    <el-upload action="/api/thesis/upload" :on-success="success" accept=".pdf" drag>
      <div>点击或拖拽上传PDF论文</div>
    </el-upload>
  </el-card>
</template>

<script setup>
import { ElMessage } from 'element-plus'
import { useRouter } from 'vue-router'
const router = useRouter()
const success = (res) => {
  ElMessage.success('上传解析成功')
  router.push(`/evaluate/${res.data.thesis_id}`)
}
</script>