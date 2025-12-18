# instrumentalperformance/admin.py
from django.contrib import admin
from .models import InstrumentalPerformance, UserInstrumentalperformance

@admin.register(InstrumentalPerformance)
class InstrumentalPerformanceAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'code', 'is_active']  # 移除 created_at 和 updated_at
    list_filter = ['is_active']  # 移除 created_at
    search_fields = ['name', 'code']
    list_editable = ['is_active']
    
    # 如果需要显示创建时间，可以添加自定义方法
    def get_queryset(self, request):
        return super().get_queryset(request).defer('description')  # 优化查询

@admin.register(UserInstrumentalperformance)
class UserInstrumentalperformanceAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'instrumentalperformance_type', 'title', 'created_at']
    list_filter = ['instrumentalperformance_type', 'created_at']
    search_fields = ['user__username', 'title', 'instrumentalperformance_type']
    raw_id_fields = ['user']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')
