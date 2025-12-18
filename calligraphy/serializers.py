# -*- coding: utf-8 -*-
"""
dance 模块的序列化器定义。
负责将模型实例转换为 JSON 格式，并处理数据的验证和反序列化。
"""
from rest_framework import serializers
from competition_configs.models import CalligraphyType , GroupCategory # 从 competition_configs 导入
from .models import UserCalligraphy,  Calligraphy
from submissions.models import ParticipantCalligraphy, SubmissionCalligraphy


class CalligraphySerializer(serializers.ModelSerializer):
    class Meta:
        model = Calligraphy
        fields = ['id', 'name', 'code', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class CalligraphyTypeSerializer(serializers.ModelSerializer):
    """
    简化的 CalligraphyType 序列化器，只包含核心字段。
    """
    class Meta:
        model = CalligraphyType
        fields = ['id', 'name', 'code', 'is_active']


class CalligraphyTypeCreateSerializer(serializers.ModelSerializer):
    """
    CalligraphyType 创建序列化器。
    """
    class Meta:
        model = CalligraphyType        
        fields = ['code', 'name', 'is_active']

    def validate(self, data):
        code = data['code']
        if CalligraphyType.objects.filter(code=code, is_active=True).exists():
            raise serializers.ValidationError(f"已存在代码为 '{code}' 的表演形式")
        return data


class UserCalligraphySerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserCalligraphy
        fields = [
            'id', 'username', 'email', 'calligraphy_type',
            'title', 'description', 'created_at', 'updated_at'
        ]




#报名主表
class SubmissionCalligraphyCreateSerializer(serializers.ModelSerializer):
    # 使用简单的IntegerField来处理外键ID
    calligraphy_type_id = serializers.IntegerField(write_only=True)
    group_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = SubmissionCalligraphy
        fields = [
            'title', 'contact_name', 'contact_phone', 'contact_address',
            'width_cm', 'height_cm', 'creation_time', 'description',
            'artwork_file', 'instructor_name', 'status', 'rejection_reason',
            'has_read_terms', 'created_at', 'updated_at', 'calligraphy_type_id', 'group_id', 'user_id'
        ]
    
    def validate_calligraphy_type_id(self, value):
        """验证作品类型是否存在"""
        if not CalligraphyType.objects.filter(id=value, is_active=True).exists():   
            raise serializers.ValidationError("作品类型不存在或不可用")
        return value
    
    def validate_group_id(self, value):
        """验证组别是否存在"""
        if not GroupCategory.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("组别不存在或不可用")
        return value
    
    def create(self, validated_data):
        # 提取外键ID
        calligraphy_type_id = validated_data.pop('calligraphy_type_id')
        group_id = validated_data.pop('group_id')
        user_id = self.context['request'].user.id
        
        # 创建实例
        submission = SubmissionCalligraphy.objects.create(
            user_id=user_id,
            calligraphy_type_id=calligraphy_type_id,
            group_id=group_id,
            **validated_data
        )
        return submission

class SubmissionCalligraphyListSerializer(serializers.ModelSerializer):
    calligraphy_type_name = serializers.CharField(source='calligraphy_type.name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    
    class Meta:
        model = SubmissionCalligraphy
        fields = [
            'id', 'title', 'contact_name', 'contact_phone', 'contact_address',
            'width_cm', 'height_cm', 'creation_time', 'description',
            'artwork_file', 'instructor_name', 'status', 'rejection_reason',
            'has_read_terms', 'created_at', 'updated_at', 'calligraphy_type_id', 'user_id', 'group_id',
            'calligraphy_type_name', 'group_name'
        ]


#参赛人员
class ParticipantCalligraphySerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantCalligraphy
        fields = [
            'id', 'name', 'id_card', 'student_id',
            'gender', 'contact', 'submission_id'
        ]
