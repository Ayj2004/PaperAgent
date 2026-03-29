import request from '@/utils/request'

// 登录
export const login = (data) => request.post('/auth/login', data)
export const register = (data) => request.post('/auth/register', data)

// 论文
export const uploadThesis = (data) => request.post('/thesis/upload', data, { headers: { 'Content-Type': 'multipart/form-data' }})
export const getThesisList = () => request.get('/thesis/list')

// 评级
export const startEvaluate = (data) => request.post('/evaluation/start', data)
export const getResult = (id) => request.get(`/evaluation/result/${id}`)

// 系统
export const getSystemConfig = () => request.get('/system/config')