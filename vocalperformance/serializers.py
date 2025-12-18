# -*- coding: utf-8 -*-
"""
vocal 模块的序列化器定义。
负责将模型实例转换为 JSON 格式，并处理数据的验证和反序列化。
"""
from rest_framework import serializers
from competition_configs.models import VocalPerformanceForm
from submissions.models import SubmissionVocal,ParticipantVocal
from .models import UserVocalperformance, GroupCategory, GroupOption
from django.core.exceptions import ValidationError


class VocalPerformanceFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = VocalPerformanceForm
        fields = ['id', 'name', 'code', 'description', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class VocalPerformanceCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = VocalPerformanceForm
        fields = ['id', 'name', 'code', 'description', 'is_active']


class VocalPerformanceCategoryCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = VocalPerformanceForm
        fields = ['name', 'code', 'description', 'is_active']

    def validate(self, data):
        code = data['code']
        if VocalPerformanceForm.objects.filter(code=code, is_active=True).exists():
            raise serializers.ValidationError(f"已存在代码为 '{code}' 的表演形式")
        return data


class UserVocalperformanceSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserVocalperformance
        fields = [
            'id', 'username', 'email', 'vocalperformance_type',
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








#报名主表
class VocalPerformanceFormCreateSerializer(serializers.ModelSerializer):
    performance_form_name = serializers.CharField(source='performance_form.name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    user_name = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = SubmissionVocal
        fields = [
            'id', 'title', 'description', 'duration_minutes', 'duration_seconds',
            'contact_name', 'contact_phone', 'contact_address', 'performer_count',
            'video_file', 'score_file', 'status', 'rejection_reason', 'has_read_terms',
            'user', 'performance_form', 'group',  'created_at', 'updated_at',
            'performance_form_name', 'group_name', 'user_name'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'user']

    def validate_has_read_terms(self, value):
        if not value:
            raise serializers.ValidationError("必须阅读并同意条款")
        return value

    def validate_performer_count(self, value):
        if value < 1:
            raise serializers.ValidationError("表演人数必须大于0")
        return value

class VocalPerformanceCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubmissionVocal
        fields = [
            'title', 'description', 'duration_minutes', 'duration_seconds',
            'contact_name', 'contact_phone', 'contact_address', 'performer_count',
            'video_file', 'score_file', 'has_read_terms', 'performance_form', 'group'
        ]

    def create(self, validated_data):
        user = validated_data.pop('user', None)
        if user:
            return SubmissionVocal.objects.create(user=user, **validated_data)
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        return super().update(instance, validated_data)



#添加人员信息
class ParticipantsVocalSerializer(serializers.ModelSerializer):
    submission_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = ParticipantVocal
        fields = [
            'id', 'role', 'name', 'id_card', 'ethnicity', 
            'age', 'gender', 'grade', 'student_id', 'contact', 'submission_id'
        ]
    
    def validate(self, data):
        # 根据角色验证必填字段
        role = data.get('role')
        
        if role == 'student':
            if not data.get('name'):
                raise serializers.ValidationError("学生必须填写姓名")
            if not data.get('id_card'):
                raise serializers.ValidationError("学生必须填写身份证号")
            if not data.get('ethnicity'):
                raise serializers.ValidationError("学生必须填写民族")
            if not data.get('age'):
                raise serializers.ValidationError("学生必须填写年龄")
            if not data.get('gender'):
                raise serializers.ValidationError("学生必须填写性别")
            if not data.get('grade'):
                raise serializers.ValidationError("学生必须填写年级")
            if not data.get('student_id'):
                raise serializers.ValidationError("学生必须填写学号")
        
        return data

    def create(self, validated_data):
        submission_id = validated_data.pop('submission_id')
        try:
            submission = SubmissionVocal.objects.get(id=submission_id)
        except SubmissionVocal.DoesNotExist:
            raise serializers.ValidationError({"submission_id": "指定的submission不存在"})
        
        return ParticipantVocal.objects.create(submission=submission, **validated_data)