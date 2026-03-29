import axios from 'axios'
import { ElMessage } from 'element-plus'

const request = axios.create({
  baseURL: 'http://localhost:5000/api',
  timeout: 60000
})

request.interceptors.response.use(res => {
  if (res.data.code !== 200) {
    ElMessage.error(res.data.msg || '请求失败')
    return Promise.reject(res.data)
  }
  return res.data
}, err => {
  ElMessage.error('网络异常')
  return Promise.reject(err)
})

export default request