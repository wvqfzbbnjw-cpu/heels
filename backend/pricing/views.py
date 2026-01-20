from rest_framework import viewsets, mixins
from rest_framework.response import Response
from datetime import datetime, timedelta
from .models import PricingPlan, PlanFeature, Subscription, FAQ
from .serializers import PricingPlanSerializer, SubscriptionSerializer, FAQSerializer


class PricingPlanViewSet(mixins.ListModelMixin, 
                         mixins.RetrieveModelMixin,
                         viewsets.GenericViewSet):
    """
    付费方案视图集
    """
    queryset = PricingPlan.objects.filter(is_active=True).prefetch_related('features')
    serializer_class = PricingPlanSerializer
    
    def list(self, request, *args, **kwargs):
        plans = self.get_queryset().order_by('display_order')
        result = []
        
        for plan in plans:
            plan_data = PricingPlanSerializer(plan).data
            features = plan.features.filter(is_included=True).order_by('display_order')
            plan_data['features_list'] = [
                {
                    'name': f.feature_name,
                    'included': f.is_included
                } for f in features
            ]
            result.append(plan_data)
        
        return Response(result)


class SubscriptionViewSet(mixins.CreateModelMixin,
                          mixins.ListModelMixin,
                          mixins.RetrieveModelMixin,
                          viewsets.GenericViewSet):
    """
    订阅视图集
    """
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    
    def create(self, request, *args, **kwargs):
        user_id = request.data.get('user_id')
        plan_id = request.data.get('plan_id')
        
        try:
            plan = PricingPlan.objects.get(id=plan_id, is_active=True)
        except PricingPlan.DoesNotExist:
            return Response({'error': '方案不存在'}, status=400)
        
        start_date = datetime.now()
        end_date = start_date + timedelta(days=30)
        
        subscription = Subscription.objects.create(
            user_id=user_id,
            plan=plan,
            status='active',
            start_date=start_date,
            end_date=end_date,
            payment_amount=plan.price
        )
        
        return Response(SubscriptionSerializer(subscription).data, status=201)


class FAQViewSet(mixins.ListModelMixin,
                 mixins.RetrieveModelMixin,
                 viewsets.GenericViewSet):
    """
    常见问题视图集
    """
    queryset = FAQ.objects.filter(is_active=True)
    serializer_class = FAQSerializer
    
    def list(self, request, *args, **kwargs):
        faqs = self.get_queryset().order_by('display_order')
        return Response([
            {
                'id': faq.id,
                'question': faq.question,
                'answer': faq.answer
            } for faq in faqs
        ])
