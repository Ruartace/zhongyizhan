# -*- coding: utf-8 -*-
"""
drama 模块的序列化器定义。
负责将模型实例转换为 JSON 格式，并处理数据的验证和反序列化。
"""
from rest_framework import serializers
from competition_configs.models import DramaPerformanceType,GroupCategory  # 从 competition_configs 导入
from .models import UserDramaperformance,DramaPerformance
from submissions.models import SubmissionDrama,ParticipantTeacherDrama,ParticipantStudentDrama


class DramaPerformanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = DramaPerformance
        fields = ['id', 'name', 'code', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class DramaPerformanceCategorySerializer(serializers.ModelSerializer):
    """
    简化的 DramaPerformanceType 序列化器，只包含核心字段。
    """
    class Meta:
        model = DramaPerformanceType
        fields = ['id', 'name', 'code', 'is_active']


class DramaPerformanceCategoryCreateSerializer(serializers.ModelSerializer):
    """
    DramaPerformanceType 创建序列化器。
    """
    class Meta:
        model = DramaPerformanceType        
        fields = ['code', 'name', 'is_active']

    def validate(self, data):
        code = data['code']
        if DramaPerformanceType.objects.filter(code=code, is_active=True).exists():
            raise serializers.ValidationError(f"已存在代码为 '{code}' 的表演形式")
        return data


class UserDramaperformanceSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserDramaperformance
        fields = [
            'id', 'username', 'email', 'dramaperformance_type',
            'title', 'description', 'created_at', 'updated_at'
        ]






# 报名主表
class SubmissionDramaCreateSerializer(serializers.ModelSerializer):
    # 使用简单的IntegerField来处理外键ID
    performance_form_id = serializers.IntegerField(write_only=True)
    group_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = SubmissionDrama
        fields = [
            'title', 'description', 'duration_minutes', 'duration_seconds',
            'contact_name', 'contact_phone', 'contact_address', 'performer_count',
            'video_file', 'has_read_terms', 
            'performance_form_id', 'group_id'
        ]
    
    def validate_performance_form_id(self, value):
        """验证演出类型是否存在"""
        if not DramaPerformanceType.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("演出类型不存在或不可用")
        return value
    
    def validate_group_id(self, value):
        """验证组别是否存在"""
        if not GroupCategory.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("组别不存在或不可用")
        return value
    
    def create(self, validated_data):
        # 提取外键ID
        performance_form_id = validated_data.pop('performance_form_id')
        group_id = validated_data.pop('group_id')
        user_id = self.context['request'].user.id
        
        # 创建实例
        submission = SubmissionDrama.objects.create(
            user_id=user_id,
            performance_form_id=performance_form_id,
            group_id=group_id,
            **validated_data
        )
        return submission

class SubmissionDramaListSerializer(serializers.ModelSerializer):
    performance_form_name = serializers.CharField(source='performance_form.name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    
    class Meta:
        model = SubmissionDrama
        fields = [
            'id', 'title', 'description', 'duration_minutes', 'duration_seconds',
            'contact_name', 'contact_phone', 'contact_address', 'performer_count',
            'video_file', 'status', 'rejection_reason', 'has_read_terms',
            'created_at', 'updated_at', 'user_id', 'performance_form_id', 'group_id',
            'performance_form_name', 'group_name'
        ]


#参赛人员
class ParticipantTeacherDramaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantTeacherDrama
        fields = [
            'id', 'role', 'name', 'id_card', 'ethnicity', 'age', 
            'gender', 'school', 'contact', 'submission_id'
        ]

class ParticipantStudentDramaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantStudentDrama
        fields = [
            'id', 'role', 'name', 'id_card', 'ethnicity', 'age', 
            'gender', 'grade', 'student_id', 'contact', 'school', 'submission_id'
        ]
