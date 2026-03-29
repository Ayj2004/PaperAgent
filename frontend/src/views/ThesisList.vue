<template>
  <el-card title="论文库管理">
    <el-table :data="list">
      <el-table-column prop="title" label="论文标题" />
      <el-table-column prop="status" label="状态" />
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="primary" @click="$router.push(`/evaluate/${row.id}`)">评级</el-button>
          <el-button type="success" @click="$router.push(`/result/${row.id}`)">查看结果</el-button>
        </template>
      </el-table-column>
    </el-table>
  </el-card>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getThesisList } from '@/api'
const list = ref([])
onMounted(async () => {
  const res = await getThesisList()
  list.value = res.data
})
</script>