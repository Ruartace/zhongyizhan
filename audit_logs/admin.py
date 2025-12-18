from django.contrib import admin
from .models import LogRecord
from django.utils.html import format_html
from django.contrib.admin import DateFieldListFilter

@admin.register(LogRecord)
class LogRecordAdmin(admin.ModelAdmin):
    # 显示字段
    list_display = ('operator', 'operation', 'target_object', 'operation_time', 'ip_address')
    # 过滤条件
    list_filter = (
        'operation',
        ('operation_time', DateFieldListFilter),  # 按日期范围过滤
    )
    # 搜索字段 - 修复为正确的username字段
    search_fields = ('operator__username', 'target_object', 'ip_address')
    # 只读字段 - 包括所有字段，因为日志记录不应被修改
    readonly_fields = ('operator', 'operation', 'target_object', 'operation_time', 'ip_address')
    # 排序
    ordering = ('-operation_time',)
    # 分页设置
    list_per_page = 50
    # 详情页配置
    fieldsets = (
        (None, {
            'fields': ('operator', 'operation', 'target_object', 'ip_address', 'operation_time')
        }),
    )
    # 禁用添加、编辑和删除功能
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False