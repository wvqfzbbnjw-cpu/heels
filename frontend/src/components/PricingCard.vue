<template>
  <div 
    class="pricing-card" 
    :class="[planClass, { 'featured': plan.is_featured, 'glow-effect': true }]"
    @mouseenter="onMouseEnter"
    @mouseleave="onMouseLeave"
  >
    <span v-if="plan.is_featured" class="popular-badge">最受欢迎</span>
    
    <div class="plan-icon">
      <i :class="iconClass"></i>
    </div>
    
    <h3 class="plan-name">{{ plan.name }}</h3>
    <p class="plan-description">{{ plan.description }}</p>
    
    <div class="plan-price">
      <span class="price-amount">{{ formatPrice(plan.price) }}</span>
      <span class="price-currency">¥</span>
      <span class="price-period">/ {{ plan.price_unit }}</span>
    </div>
    
    <ul class="plan-features">
      <li 
        v-for="(feature, index) in plan.features_list" 
        :key="index"
        :class="{ 'disabled': !feature.included }"
      >
        <i :class="feature.included ? 'fas fa-check' : 'fas fa-times'"></i>
        {{ feature.name }}
      </li>
    </ul>
    
    <button 
      class="plan-button"
      :class="{ 'primary': plan.is_featured }"
      @click="onSubscribe"
      :disabled="loading"
    >
      {{ loading ? '处理中...' : buttonText }}
    </button>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { pricingApi } from '../api/index.js'

const props = defineProps({
  plan: {
    type: Object,
    required: true
  },
  userId: {
    type: String,
    default: 'anonymous'
  }
})

const emit = defineEmits(['subscribe'])

const loading = ref(false)

const planClass = computed(() => {
  const typeMap = {
    'starter': 'starter',
    'professional': 'professional',
    'enterprise': 'enterprise'
  }
  return typeMap[props.plan.plan_type] || 'starter'
})

const iconClass = computed(() => {
  const iconMap = {
    'starter': 'fas fa-shoe-prints',
    'professional': 'fas fa-star',
    'enterprise': 'fas fa-crown'
  }
  return iconMap[props.plan.plan_type] || 'fas fa-shoe-prints'
})

const buttonText = computed(() => {
  const textMap = {
    'starter': '开始学习',
    'professional': '立即升级',
    'enterprise': '获取尊享'
  }
  return textMap[props.plan.plan_type] || '选择此方案'
})

const formatPrice = (price) => {
  return Number(price).toLocaleString('zh-CN')
}

const onMouseEnter = () => {
  
}

const onMouseLeave = () => {
  
}

const onSubscribe = async () => {
  if (loading.value) return
  
  loading.value = true
  try {
    await pricingApi.createSubscription({
      user_id: props.userId,
      plan_id: props.plan.id
    })
    emit('subscribe', props.plan)
    alert(`成功订阅 ${props.plan.name}！`)
  } catch (error) {
    console.error('订阅失败:', error)
    alert('订阅失败，请稍后重试')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.pricing-card {
  background: #fff;
  border-radius: 20px;
  padding: 50px 40px;
  position: relative;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  border: 1px solid #e8e8e8;
  overflow: hidden;
  animation: fadeInUp 0.6s ease-out forwards;
}

.pricing-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(90deg, #667eea, #764ba2);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.pricing-card:hover::before {
  opacity: 1;
}

.pricing-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 25px 50px -12px rgba(102, 126, 234, 0.15);
  border-color: transparent;
}

.pricing-card.featured {
  border: 2px solid #667eea;
  transform: scale(1.05);
}

.pricing-card.featured::before {
  opacity: 1;
}

.pricing-card.featured:hover {
  transform: scale(1.05) translateY(-10px);
}

.pricing-card:nth-child(1) {
  animation-delay: 0.1s;
}

.pricing-card:nth-child(2) {
  animation-delay: 0.2s;
}

.pricing-card:nth-child(3) {
  animation-delay: 0.3s;
}

.popular-badge {
  position: absolute;
  top: 20px;
  right: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  padding: 6px 16px;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.plan-icon {
  width: 70px;
  height: 70px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 30px;
  font-size: 1.8rem;
}

.starter .plan-icon {
  background: linear-gradient(135deg, #e0e5ec 0%, #c4c9d4 100%);
  color: #667eea;
}

.professional .plan-icon {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
}

.enterprise .plan-icon {
  background: linear-gradient(135deg, #e0e5ec 0%, #c4c9d4 100%);
  color: #764ba2;
}

.plan-name {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1a1a2e;
  margin-bottom: 10px;
}

.plan-description {
  color: #888;
  font-size: 0.95rem;
  margin-bottom: 30px;
}

.plan-price {
  margin-bottom: 30px;
}

.price-amount {
  font-size: 3.5rem;
  font-weight: 700;
  color: #1a1a2e;
  letter-spacing: -2px;
}

.price-currency {
  font-size: 1.5rem;
  vertical-align: super;
  color: #888;
}

.price-period {
  font-size: 1rem;
  color: #888;
}

.plan-features {
  list-style: none;
  margin-bottom: 40px;
}

.plan-features li {
  padding: 12px 0;
  color: #555;
  font-size: 0.95rem;
  display: flex;
  align-items: center;
  gap: 12px;
  border-bottom: 1px solid #f0f0f0;
}

.plan-features li:last-child {
  border-bottom: none;
}

.plan-features li i {
  color: #667eea;
  font-size: 1rem;
  width: 20px;
}

.plan-features li.disabled {
  color: #bbb;
}

.plan-features li.disabled i {
  color: #ddd;
}

.plan-button {
  width: 100%;
  padding: 16px 32px;
  border-radius: 12px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid #667eea;
  background: transparent;
  color: #667eea;
}

.plan-button:hover:not(:disabled) {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border-color: transparent;
  box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
}

.plan-button.primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border-color: transparent;
}

.plan-button.primary:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
}

.plan-button:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.glow-effect {
  position: relative;
}

.glow-effect::after {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: 200px;
  height: 200px;
  background: radial-gradient(circle, rgba(102, 126, 234, 0.08) 0%, transparent 70%);
  pointer-events: none;
  z-index: -1;
}

@media (max-width: 992px) {
  .pricing-card.featured {
    transform: none;
    order: -1;
  }
  
  .pricing-card.featured:hover {
    transform: translateY(-10px);
  }
  
  .price-amount {
    font-size: 2.8rem;
  }
}

@media (max-width: 576px) {
  .pricing-card {
    padding: 40px 30px;
  }
  
  .price-amount {
    font-size: 2.5rem;
  }
}
</style>
