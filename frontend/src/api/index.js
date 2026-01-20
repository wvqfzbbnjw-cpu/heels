import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

api.interceptors.response.use(
  response => response.data,
  error => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

export const pricingApi = {
  getPlans() {
    return api.get('/plans/')
  },
  
  getPlan(id) {
    return api.get(`/plans/${id}/`)
  },
  
  createSubscription(data) {
    return api.post('/subscriptions/', data)
  },
  
  getSubscriptions(userId) {
    return api.get('/subscriptions/', { params: { user_id: userId } })
  },
  
  getFAQs() {
    return api.get('/faqs/')
  }
}

export default api
