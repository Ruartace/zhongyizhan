# -*- coding: utf-8 -*-
"""
recitation 模块的序列化器定义。
负责将模型实例转换为 JSON 格式，并处理数据的验证和反序列化。
"""
from rest_framework import serializers
from competition_configs.models import RecitationPerformanceType,GroupCategory  # 从 competition_configs 导入
from .models import UserRecitationperformance,  RecitationPerformance
from submissions.models import SubmissionRecitation,ParticipantTeacherRecitation,ParticipantStudentRecitation


class RecitationPerformanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecitationPerformance
        fields = ['id', 'name', 'code', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class RecitationPerformanceCategorySerializer(serializers.ModelSerializer):
    """
    简化的 RecitationPerformanceType 序列化器，只包含核心字段。
    """
    class Meta:
        model = RecitationPerformanceType
        fields = ['id', 'name', 'code', 'is_active']


class RecitationPerformanceCategoryCreateSerializer(serializers.ModelSerializer):
    """
    RecitationPerformanceType 创建序列化器。
    """
    class Meta:
        model = RecitationPerformanceType        
        fields = ['code', 'name', 'is_active']

    def validate(self, data):
        code = data['code']
        if RecitationPerformanceType.objects.filter(code=code, is_active=True).exists():
            raise serializers.ValidationError(f"已存在代码为 '{code}' 的表演形式")
        return data


class UserRecitationperformanceSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserRecitationperformance
        fields = [
            'id', 'username', 'email', 'recitationperformance_type',
            'title', 'description', 'created_at', 'updated_at'
        ]



# 报名主表
class SubmissionRecitationCreateSerializer(serializers.ModelSerializer):
    # 使用简单的IntegerField来处理外键ID
    performance_form_id = serializers.IntegerField(write_only=True)
    group_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = RecitationPerformance
        fields = [
            'title', 'description', 'duration_minutes', 'duration_seconds',
            'contact_name', 'contact_phone', 'contact_address', 'performer_count',
            'video_file','recitation_text_file', 'has_read_terms', 
            'performance_form_id', 'group_id'
        ]
    
    def validate_performance_form_id(self, value):
        """验证演出类型是否存在"""
        if not RecitationPerformanceType.objects.filter(id=value, is_active=True).exists():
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
        submission = SubmissionRecitation.objects.create(
            user_id=user_id,
            performance_form_id=performance_form_id,
            group_id=group_id,
            **validated_data
        )
        return submission

class SubmissionRecitationListSerializer(serializers.ModelSerializer):
    performance_form_name = serializers.CharField(source='performance_form.name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    
    class Meta:
        model = SubmissionRecitation
        fields = [
            'id', 'title', 'description', 'duration_minutes', 'duration_seconds',
            'contact_name', 'contact_phone', 'contact_address', 'performer_count',
            'video_file', 'recitation_text_file', 'status', 'rejection_reason', 'has_read_terms',
            'created_at', 'updated_at', 'user_id', 'performance_form_id', 'group_id',
            'performance_form_name', 'group_name'
        ]


#参赛人员
class ParticipantTeacherRecitationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantTeacherRecitation    
        fields = [
            'id', 'role', 'name', 'id_card', 'ethnicity', 'age', 
            'gender', 'school', 'contact', 'submission_id'
        ]

class ParticipantStudentRecitationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantStudentRecitation    
        fields = [
            'id', 'role', 'name', 'id_card', 'ethnicity', 'age', 
            'gender', 'grade', 'student_id', 'contact', 'school', 'submission_id'
        ]
