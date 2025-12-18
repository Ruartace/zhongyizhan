# recitationperformance/admin.py
from django.contrib import admin
from .models import RecitationPerformance, UserRecitationperformance, GroupCategory, GroupOption

@admin.register(RecitationPerformance)
class RecitationPerformanceAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'code', 'is_active']  # 移除 created_at 和 updated_at
    list_filter = ['is_active']  # 移除 created_at
    search_fields = ['name', 'code']
    list_editable = ['is_active']
    
    # 如果需要显示创建时间，可以添加自定义方法
    def get_queryset(self, request):
        return super().get_queryset(request).defer('description')  # 优化查询

@admin.register(UserRecitationperformance)
class UserRecitationperformanceAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'recitationperformance_type', 'title', 'created_at']
    list_filter = ['recitationperformance_type', 'created_at']
    search_fields = ['user__username', 'title', 'recitationperformance_type']
    raw_id_fields = ['user']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')

@admin.register(GroupCategory)
class GroupCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'code', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'code']
    list_editable = ['is_active']

@admin.register(GroupOption)
class GroupOptionAdmin(admin.ModelAdmin):
    list_display = ['id', 'category', 'display_name', 'value', 'max_members', 'is_active']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['display_name', 'value', 'category__name']
    list_editable = ['is_active', 'max_members']
    raw_id_fields = ['category']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('category')