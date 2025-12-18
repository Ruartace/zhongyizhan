# -*- coding: utf-8 -*-
"""
workshop 模块的序列化器定义。
负责将模型实例转换为 JSON 格式，并处理数据的验证和反序列化。
"""
from rest_framework import serializers
from competition_configs.models import WorkshopCategory  # 从 competition_configs 导入
from .models import UserWorkshop, GroupCategory, WorkshopType
from submissions.models import ParticipantTeacher,ParticipantStudent, SubmissionWorkshop


class WorkshopTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkshopType
        fields = ['id', 'code', 'name', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class WorkshopCategorySerializer(serializers.ModelSerializer):
    """
    简化的 WorkshopCategory 序列化器，只包含核心字段。
    """
    class Meta:
        model = WorkshopCategory
        fields = ['id', 'code', 'name', 'is_active']


class WorkshopCategoryCreateSerializer(serializers.ModelSerializer):
    """
    WorkshopCategory 创建序列化器。
    """
    class Meta:
        model = WorkshopCategory
        fields = ['code', 'name', 'is_active']

    def validate(self, data):
        code = data['code']
        if WorkshopCategory.objects.filter(code=code, is_active=True).exists():
            raise serializers.ValidationError(f"已存在代码为 '{code}' 的分类")
        return data


class UserWorkshopSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserWorkshop
        fields = [
            'id', 'username', 'email', 'workshop_type',
            'title', 'description', 'created_at', 'updated_at'
        ]




#报名主表
class SubmissionWorkshopCreateSerializer(serializers.ModelSerializer):
    # 使用简单的IntegerField来处理外键ID
    category_id = serializers.IntegerField(write_only=True)
    group_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = SubmissionWorkshop
        fields = [
            'project_name', 'contact_name', 'contact_phone', 'contact_position',
            'contact_address', 'contact_unit', 'email', 'project_intro',
            'design_idea', 'exhibition_plan', 'video_file', 'has_design_image',
            'design_image_sent', 'status', 'rejection_reason',
            'has_read_terms', 'created_at', 'updated_at', 'category_id', 'user_id'
        ]
    
    def validate_category_id(self, value):
        """验证作品类型是否存在"""
        if not WorkshopCategory.objects.filter(id=value, is_active=True).exists():   
            raise serializers.ValidationError("作品类型不存在或不可用")
        return value
    
    def validate_group_id(self, value):
        """验证组别是否存在"""
        if not GroupCategory.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("组别不存在或不可用")
        return value
    
    def create(self, validated_data):
        # 提取外键ID
        category_id = validated_data.pop('category_id')
        group_id = validated_data.pop('group_id')
        user_id = self.context['request'].user.id
        
        # 创建实例
        submission = SubmissionWorkshop.objects.create(
            user_id=user_id,
            category_id=category_id,
            group_id=group_id,
            **validated_data
        )
        return submission

class SubmissionWorkshopListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    
    class Meta:
        model = SubmissionWorkshop
        fields = [
            'id', 'project_name', 'contact_name', 'contact_phone', 'contact_position',
            'contact_address', 'contact_unit', 'email', 'project_intro',
            'design_idea', 'exhibition_plan', 'video_file', 'has_design_image',
            'design_image_sent', 'status', 'rejection_reason',
            'has_read_terms', 'created_at', 'updated_at', 'category_id', 'user_id',
            'category_name'
        ]


#参赛人员
class ParticipantTeacherWorkshopSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantTeacher
        fields = [
            'id', 'name', 'id_card', 'ethnicity', 'age', 
            'gender', 'school', 'batch','contact', 'submission_id'
        ]

class ParticipantStudentWorkshopSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantStudent
        fields = [
            'id', 'name', 'id_card', 'ethnicity', 'age', 
            'gender', 'grade', 'student_id', 'contact', 'school','batch', 'submission_id'
        ]