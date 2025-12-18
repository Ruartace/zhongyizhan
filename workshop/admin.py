# workshop/admin.py
from django.contrib import admin
from .models import WorkshopType, UserWorkshop
@admin.register(WorkshopType)
class WorkshopTypeAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'code', 'is_active']  # 移除 created_at 和 updated_at
    list_filter = ['is_active']  # 移除 created_at
    search_fields = ['name', 'code']
    list_editable = ['is_active']
    
    # 如果需要显示创建时间，可以添加自定义方法
    def get_queryset(self, request):
        return super().get_queryset(request).defer('description')  # 优化查询

@admin.register(UserWorkshop)
class UserWorkshopAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'workshop_type', 'title', 'created_at']
    list_filter = ['workshop_type', 'created_at']
    search_fields = ['user__username', 'title', 'workshop_type']
    raw_id_fields = ['user']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')
