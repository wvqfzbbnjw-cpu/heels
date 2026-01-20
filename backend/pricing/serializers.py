from rest_framework import serializers
from .models import PricingPlan, PlanFeature, Subscription, FAQ


class PlanFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlanFeature
        fields = ['id', 'feature_name', 'is_included', 'display_order']


class PricingPlanSerializer(serializers.ModelSerializer):
    features = PlanFeatureSerializer(many=True, read_only=True)
    
    class Meta:
        model = PricingPlan
        fields = [
            'id', 'name', 'plan_type', 'description', 'price',
            'price_unit', 'is_featured', 'display_order', 'features'
        ]


class SubscriptionSerializer(serializers.ModelSerializer):
    plan_name = serializers.CharField(source='plan.name', read_only=True)
    
    class Meta:
        model = Subscription
        fields = [
            'id', 'user_id', 'plan', 'plan_name', 'status',
            'start_date', 'end_date', 'payment_amount',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ['id', 'question', 'answer', 'display_order', 'is_active']
