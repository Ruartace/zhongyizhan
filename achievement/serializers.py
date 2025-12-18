# -*- coding: utf-8 -*-
"""
achievement 模块的序列化器定义。
负责将模型实例转换为 JSON 格式，并处理数据的验证和反序列化。
"""
from rest_framework import serializers
from competition_configs.models import AchievementCategory  # 从 competition_configs 导入
from .models import UserAchievement, GroupCategory, GroupOption, AchievementType


class AchievementTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AchievementType
        fields = ['id', 'code', 'name', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class AchievementCategorySerializer(serializers.ModelSerializer):
    """
    简化的 AchievementCategory 序列化器，只包含核心字段。
    """
    parent_name = serializers.CharField(source='parent.name', read_only=True)

    class Meta:
        model = AchievementCategory
        fields = ['id', 'code', 'name', 'is_active', 'parent', 'parent_name']


class AchievementCategoryCreateSerializer(serializers.ModelSerializer):
    """
    AchievementCategory 创建序列化器。
    """
    class Meta:
        model = AchievementCategory
        fields = ['code', 'name', 'is_active', 'parent']

    def validate(self, data):
        code = data['code']
        parent = data.get('parent')
        if AchievementCategory.objects.filter(code=code, parent=parent, is_active=True).exists():
            raise serializers.ValidationError(f"在同一父类别下，已存在代码为 '{code}' 的分类")
        return data


class UserAchievementSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserAchievement
        fields = [
            'id', 'username', 'email', 'achievement_type',
            'title', 'description', 'created_at', 'updated_at'
        ]


class DropdownOptionsResponseSerializer(serializers.Serializer):
    success = serializers.BooleanField(help_text="请求是否成功")
    message = serializers.CharField(help_text="响应消息")
    data = serializers.DictField(required=False, help_text="响应数据")


class GroupOptionSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    current_member_count = serializers.IntegerField(read_only=True)
    is_full = serializers.SerializerMethodField()

    class Meta:
        model = GroupOption
        fields = [
            'id', 'category', 'category_name', 'value', 'display_name',
            'max_members', 'current_member_count', 'is_full',
            'is_active', 'created_at'
        ]

    def get_is_full(self, obj):
        if obj.max_members == 0:
            return False
        return obj.current_member_count() >= obj.max_members


class GroupOptionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = GroupOption
        fields = ['category', 'value', 'display_name', 'max_members', 'is_active']

    def validate(self, data):
        category = data['category']
        value = data['value']
        if GroupOption.objects.filter(category=category, value=value, is_active=True).exists():
            raise serializers.ValidationError(f"该分类下已存在值为 '{value}' 的组别")
        return data


class GroupCategorySerializer(serializers.ModelSerializer):
    groups = GroupOptionSerializer(many=True, read_only=True)
    group_count = serializers.IntegerField(source='groups.count', read_only=True)

    class Meta:
        model = GroupCategory
        fields = [
            'id', 'name', 'code', 'description', 'is_active', 'created_at',
            'updated_at', 'groups', 'group_count'
        ]