from django.db import models


class PricingPlan(models.Model):
    PLAN_TYPE_CHOICES = [
        ('starter', '入门版'),
        ('professional', '专业版'),
        ('enterprise', '尊享版'),
    ]
    
    name = models.CharField('方案名称', max_length=100)
    plan_type = models.CharField('方案类型', max_length=50, choices=PLAN_TYPE_CHOICES, unique=True)
    description = models.TextField('方案描述')
    price = models.DecimalField('价格', max_digits=10, decimal_places=2)
    price_unit = models.CharField('价格单位', max_length=20, default='月')
    is_featured = models.BooleanField('是否推荐', default=False)
    display_order = models.IntegerField('显示顺序', default=0)
    is_active = models.BooleanField('是否激活', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '付费方案'
        verbose_name_plural = '付费方案'
        ordering = ['display_order']
    
    def __str__(self):
        return self.name


class PlanFeature(models.Model):
    plan = models.ForeignKey(PricingPlan, on_delete=models.CASCADE, related_name='features')
    feature_name = models.CharField('功能名称', max_length=200)
    is_included = models.BooleanField('是否包含', default=True)
    display_order = models.IntegerField('显示顺序', default=0)
    
    class Meta:
        verbose_name = '方案功能'
        verbose_name_plural = '方案功能'
        ordering = ['display_order']
    
    def __str__(self):
        return f"{self.plan.name} - {self.feature_name}"


class Subscription(models.Model):
    STATUS_CHOICES = [
        ('active', '活跃'),
        ('cancelled', '已取消'),
        ('expired', '已过期'),
        ('pending', '待支付'),
    ]
    
    user_id = models.CharField('用户ID', max_length=100)
    plan = models.ForeignKey(PricingPlan, on_delete=models.PROTECT, related_name='subscriptions')
    status = models.CharField('状态', max_length=20, choices=STATUS_CHOICES, default='pending')
    start_date = models.DateTimeField('开始时间')
    end_date = models.DateTimeField('结束时间')
    payment_amount = models.DecimalField('支付金额', max_digits=10, decimal_places=2)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '订阅记录'
        verbose_name_plural = '订阅记录'
    
    def __str__(self):
        return f"{self.user_id} - {self.plan.name}"


class FAQ(models.Model):
    question = models.CharField('问题', max_length=300)
    answer = models.TextField('答案')
    display_order = models.IntegerField('显示顺序', default=0)
    is_active = models.BooleanField('是否显示', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '常见问题'
        verbose_name_plural = '常见问题'
        ordering = ['display_order']
    
    def __str__(self):
        return self.question
