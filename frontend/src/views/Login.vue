<template>
  <div style="max-width:400px;margin:100px auto;padding:30px;background:white;border-radius:8px">
    <h2 style="text-align:center;margin-bottom:20px">毕业论文智能评级系统</h2>
    <el-form @submit="handleLogin">
      <el-form-item label="账号"><el-input v-model="form.username" /></el-form-item>
      <el-form-item label="密码"><el-input v-model="form.password" type="password" /></el-form-item>
      <el-form-item label="角色">
        <el-select v-model="form.role"><el-option label="学生" value="student" /><el-option label="教师" value="teacher" /><el-option label="管理员" value="admin" /></el-select>
      </el-form-item>
      <el-button type="primary" block @click="handleLogin">登录</el-button>
    </el-form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { login } from '@/api'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
const router = useRouter()
const form = ref({ username: 'student1', password: '123456', role: 'student' })

const handleLogin = async () => {
  const res = await login(form.value)
  localStorage.setItem('user', JSON.stringify(res.data))
  ElMessage.success('登录成功')
  router.push('/dashboard')
}
</script>