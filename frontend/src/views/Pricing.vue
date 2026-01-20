<template>
  <div class="pricing-page">
    <header>
      <div class="container">
        <h1>选择适合您的方案</h1>
        <p>无论是初学者还是专业舞者，我们都有合适的课程方案。立即开始您的舞蹈之旅！</p>
      </div>
    </header>

    <section class="pricing-section">
      <div class="container">
        <div v-if="loading" class="loading-container">
          <div class="loading">加载中...</div>
        </div>
        
        <div v-else-if="error" class="error-container">
          <p class="error">{{ error }}</p>
          <button class="retry-button" @click="fetchData">重试</button>
        </div>
        
        <div v-else class="pricing-grid">
          <PricingCard 
            v-for="plan in plans" 
            :key="plan.id" 
            :plan="plan"
            :user-id="userId"
            @subscribe="handleSubscribe"
          />
        </div>
      </div>
    </section>

    <section class="faq-section">
      <div class="container">
        <h2>常见问题</h2>
        <div class="faq-grid">
          <div 
            v-for="faq in faqs" 
            :key="faq.id" 
            class="faq-item"
          >
            <h3>
              <i :class="getFAQIcon(faq.id)"></i>
              {{ faq.question }}
            </h3>
            <p>{{ faq.answer }}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="guarantee-section">
      <div class="container">
        <div class="guarantee-content">
          <div class="guarantee-icon">
            <i class="fas fa-shield-alt"></i>
          </div>
          <h2>7天无理由退款保障</h2>
          <p>我们相信我们的课程能给您带来价值。如果您对课程不满意，购买后7天内可以无条件申请全额退款，无需任何理由。</p>
        </div>
      </div>
    </section>

    <footer>
      <div class="container">
        <p>&copy; {{ currentYear }} Heels舞蹈博主. 保留所有权利。</p>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import PricingCard from '../components/PricingCard.vue'
import { pricingApi } from '../api/index.js'

const plans = ref([])
const faqs = ref([])
const loading = ref(true)
const error = ref(null)
const userId = ref('anonymous')
const currentYear = new Date().getFullYear()

const fetchData = async () => {
  loading.value = true
  error.value = null
  
  try {
    const [plansData, faqsData] = await Promise.all([
      pricingApi.getPlans(),
      pricingApi.getFAQs()
    ])
    
    plans.value = plansData
    faqs.value = faqsData
  } catch (err) {
    console.error('获取数据失败:', err)
    error.value = '加载失败，请刷新页面重试'
  } finally {
    loading.value = false
  }
}

const handleSubscribe = (plan) => {
  console.log('用户订阅了:', plan.name)
}

const getFAQIcon = (id) => {
  const icons = [
    'fas fa-play-circle',
    'fas fa-sync-alt',
    'fas fa-clock',
    'fas fa-user-plus'
  ]
  return icons[(id - 1) % icons.length]
}

onMounted(() => {
  fetchData()
  
  const storedUser = localStorage.getItem('user_id')
  if (storedUser) {
    userId.value = storedUser
  } else {
    userId.value = 'user_' + Date.now()
    localStorage.setItem('user_id', userId.value)
  }
})
</script>

<style scoped>
.pricing-page {
  min-height: 100vh;
}

header {
  text-align: center;
  padding: 80px 0 60px;
  background: linear-gradient(180deg, #fff 0%, #f8f9fa 100%);
}

header h1 {
  font-size: 3rem;
  font-weight: 700;
  color: #1a1a2e;
  margin-bottom: 20px;
  letter-spacing: -1px;
}

header p {
  font-size: 1.2rem;
  color: #666;
  max-width: 600px;
  margin: 0 auto;
}

.pricing-section {
  padding: 60px 0 100px;
  background: #fff;
}

.pricing-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 30px;
  max-width: 1100px;
  margin: 0 auto;
}

.loading-container,
.error-container {
  text-align: center;
  padding: 100px 0;
}

.loading {
  font-size: 1.2rem;
  color: #667eea;
}

.error {
  color: #e91e63;
  margin-bottom: 20px;
}

.reetry-button {
  padding: 12px 30px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  cursor: pointer;
  transition: transform 0.3s ease;
}

.reetry-button:hover {
  transform: translateY(-2px);
}

.faq-section {
  padding: 80px 0;
  background: #f8f9fa;
}

.faq-section h2 {
  text-align: center;
  font-size: 2rem;
  color: #1a1a2e;
  margin-bottom: 50px;
}

.faq-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 30px;
  max-width: 1000px;
  margin: 0 auto;
}

.faq-item {
  background: #fff;
  border-radius: 12px;
  padding: 30px;
  border: 1px solid #e8e8e8;
  transition: all 0.3s ease;
}

.faq-item:hover {
  border-color: #667eea;
  box-shadow: 0 10px 30px rgba(102, 126, 234, 0.08);
}

.faq-item h3 {
  font-size: 1.1rem;
  color: #1a1a2e;
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.faq-item h3 i {
  color: #667eea;
}

.faq-item p {
  color: #666;
  font-size: 0.95rem;
  line-height: 1.7;
}

.guarantee-section {
  padding: 80px 0;
  text-align: center;
  background: #fff;
}

.guarantee-content {
  max-width: 700px;
  margin: 0 auto;
}

.guarantee-icon {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: linear-gradient(135deg, #e0e5ec 0%, #c4c9d4 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 30px;
  font-size: 2rem;
  color: #667eea;
}

.guarantee-section h2 {
  font-size: 1.8rem;
  color: #1a1a2e;
  margin-bottom: 20px;
}

.guarantee-section p {
  color: #666;
  font-size: 1.1rem;
  line-height: 1.8;
}

footer {
  padding: 40px 0;
  text-align: center;
  border-top: 1px solid #eee;
}

footer p {
  color: #999;
  font-size: 0.9rem;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 992px) {
  .pricing-grid {
    grid-template-columns: 1fr;
    max-width: 450px;
  }
  
  .faq-grid {
    grid-template-columns: 1fr;
  }
  
  header h1 {
    font-size: 2.2rem;
  }
}

@media (max-width: 576px) {
  header {
    padding: 60px 0 40px;
  }
  
  header h1 {
    font-size: 1.8rem;
  }
  
  header p {
    font-size: 1rem;
  }
}
</style>
