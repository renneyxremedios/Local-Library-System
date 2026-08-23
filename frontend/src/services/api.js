import axios from 'axios'

const apiClient = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json',
    Accept: 'application/json'
  },
  timeout: 10000
})

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const errorMsg = error.response?.data
      ? JSON.stringify(error.response.data)
      : error.message || 'An unexpected network error occurred'
    console.error('API Error:', errorMsg)
    return Promise.reject(error)
  }
)

export default apiClient
