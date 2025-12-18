# dramaperformance/admin.py
from django.contrib import admin
from .models import DramaPerformance, UserDramaperformance
@admin.register(DramaPerformance)
class DramaPerformanceAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'code', 'is_active']  # 移除 created_at 和 updated_at
    list_filter = ['is_active']  # 移除 created_at
    search_fields = ['name', 'code']
    list_editable = ['is_active']
    
    # 如果需要显示创建时间，可以添加自定义方法
    def get_queryset(self, request):
        return super().get_queryset(request).defer('description')  # 优化查询

@admin.register(UserDramaperformance)
class UserDramaperformanceAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'dramaperformance_type', 'title', 'created_at']
    list_filter = ['dramaperformance_type', 'created_at']
    search_fields = ['user__username', 'title', 'dramaperformance_type']
    raw_id_fields = ['user']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')
