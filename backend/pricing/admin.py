from django.contrib import admin
from .models import PricingPlan, PlanFeature, Subscription, FAQ


@admin.register(PricingPlan)
class PricingPlanAdmin(admin.ModelAdmin):
    list_display = ['name', 'plan_type', 'price', 'is_featured', 'display_order', 'is_active']
    list_filter = ['is_featured', 'is_active']
    search_fields = ['name', 'description']
    ordering = ['display_order']


@admin.register(PlanFeature)
class PlanFeatureAdmin(admin.ModelAdmin):
    list_display = ['plan', 'feature_name', 'is_included', 'display_order']
    list_filter = ['plan']
    ordering = ['plan', 'display_order']


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['user_id', 'plan', 'status', 'start_date', 'end_date']
    list_filter = ['status', 'plan']
    search_fields = ['user_id']
    date_hierarchy = 'created_at'


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'display_order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['question', 'answer']
    ordering = ['display_order']
