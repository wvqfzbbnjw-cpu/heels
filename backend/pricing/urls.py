from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PricingPlanViewSet, SubscriptionViewSet, FAQViewSet

router = DefaultRouter()
router.register(r'plans', PricingPlanViewSet, basename='plan')
router.register(r'subscriptions', SubscriptionViewSet, basename='subscription')
router.register(r'faqs', FAQViewSet, basename='faq')

urlpatterns = [
    path('', include(router.urls)),
]
