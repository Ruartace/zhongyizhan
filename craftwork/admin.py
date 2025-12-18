# craftwork/admin.py - 最简版本
from django.contrib import admin
from .models import UserCraftwork, GroupCategory, GroupOption


@admin.register(UserCraftwork)
class UserCraftworkAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'title', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'title']
    raw_id_fields = ['user']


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
    search_fields = ['display_name', 'value']
    list_editable = ['is_active', 'max_members']
    raw_id_fields = ['category']