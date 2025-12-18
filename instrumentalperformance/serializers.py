# -*- coding: utf-8 -*-
"""
instrumental 模块的序列化器定义。
负责将模型实例转换为 JSON 格式，并处理数据的验证和反序列化。
"""
from rest_framework import serializers
from competition_configs.models import InstrumentalPerformanceType, GroupCategory  # 从 competition_configs 导入
from .models import UserInstrumentalperformance, InstrumentalPerformance
from submissions.models import SubmissionInstrumental,ParticipantTeacherInstrumental,ParticipantStudentInstrumental


class InstrumentalPerformanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = InstrumentalPerformance
        fields = ['id', 'name', 'code', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class InstrumentalPerformanceCategorySerializer(serializers.ModelSerializer):
    """
    简化的 InstrumentalPerformanceType 序列化器，只包含核心字段。
    """
    class Meta:
        model = InstrumentalPerformanceType
        fields = ['id', 'name', 'code', 'is_active']


class InstrumentalPerformanceCategoryCreateSerializer(serializers.ModelSerializer):
    """
    InstrumentalPerformanceType 创建序列化器。
    """
    class Meta:
        model = InstrumentalPerformanceType        
        fields = ['code', 'name', 'is_active']

    def validate(self, data):
        code = data['code']
        if InstrumentalPerformanceType.objects.filter(code=code, is_active=True).exists():
            raise serializers.ValidationError(f"已存在代码为 '{code}' 的表演形式")
        return data


class UserInstrumentalperformanceSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserInstrumentalperformance
        fields = [
            'id', 'username', 'email', 'instrumentalperformance_type',
            'title', 'description', 'created_at', 'updated_at'
        ]


# 报名主表
class SubmissionInstrumentalCreateSerializer(serializers.ModelSerializer):
    # 使用简单的IntegerField来处理外键ID
    performance_form_id = serializers.IntegerField(write_only=True)
    group_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = SubmissionInstrumental
        fields = [
            'title', 'description', 'duration_minutes', 'duration_seconds',
            'contact_name', 'contact_phone', 'contact_address', 'performer_count',
            'video_file', 'conductor_type','has_read_terms',
            'performance_form_id', 'group_id'
        ]
    
    def validate_performance_form_id(self, value):
        """验证表演形式是否存在"""
        if not InstrumentalPerformanceType.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("表演形式不存在或不可用")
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
        submission = SubmissionInstrumental.objects.create(
            user_id=user_id,
            performance_form_id=performance_form_id,
            group_id=group_id,
            **validated_data
        )
        return submission

class SubmissionInstrumentalListSerializer(serializers.ModelSerializer):
    performance_form_name = serializers.CharField(source='performance_form.name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    
    class Meta:
        model = SubmissionInstrumental
        fields = [
            'id', 'title', 'description', 'duration_minutes', 'duration_seconds',
            'contact_name', 'contact_phone', 'contact_address', 'performer_count',
            'video_file', 'conductor_type','status', 'rejection_reason', 'has_read_terms',
            'created_at', 'updated_at', 'user_id', 'performance_form_id', 'group_id',
            'performance_form_name', 'group_name'
        ]


#参赛人员
class ParticipantTeacherInstrumentalSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantTeacherInstrumental
        fields = [
            'id', 'name', 'id_card', 'ethnicity', 'age', 
            'gender', 'school', 'contact', 'submission_id'
        ]

class ParticipantStudentInstrumentalSerializer(serializers.ModelSerializer):    
    class Meta:
        model = ParticipantStudentInstrumental      
        fields = [
            'id', 'name', 'id_card', 'ethnicity', 'age', 
            'gender', 'grade', 'student_id', 'contact', 'school', 'submission_id'
        ]