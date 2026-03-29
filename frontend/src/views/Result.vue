<template>
  <el-card title="评级结果可视化">
    <div ref="chart" style="width:600px;height:400px;margin:0 auto"></div>
    <el-descriptions :column="1" border style="margin-top:20px">
      <el-descriptions-item label="整改建议">{{ data.suggestions }}</el-descriptions-item>
    </el-descriptions>
  </el-card>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getResult } from '@/api'
import { useRoute } from 'vue-router'
import * as echarts from 'echarts'
const route = useRoute()
const chart = ref(null)
const data = ref({})

onMounted(async () => {
  const res = await getResult(route.params.id)
  data.value = res.data
  const myChart = echarts.init(chart.value)
  myChart.setOption({
    radar: { indicator: [{ name: '技术实现', max: 100 }, { name: '学术规范', max: 100 }, { name: '创新价值', max: 100 }, { name: '结构完整性', max: 100 }] },
    series: [{ type: 'radar', data: [{ value: res.data.scores }] }]
  })
})
</script>