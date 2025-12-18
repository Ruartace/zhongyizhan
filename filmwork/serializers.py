# -*- coding: utf-8 -*-
"""
film 模块的序列化器定义。
负责将模型实例转换为 JSON 格式，并处理数据的验证和反序列化。
"""
from rest_framework import serializers
from competition_configs.models import FilmWorkType, GroupCategory  # 从 competition_configs 导入
from .models import UserFilmwork, FilmWork
from submissions.models import SubmissionFilm,ParticipantAuthorFilm


class FilmWorkSerializer(serializers.ModelSerializer):
    class Meta:
        model = FilmWork
        fields = ['id', 'name', 'code', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class FilmWorkCategorySerializer(serializers.ModelSerializer):
    """
    简化的 FilmWorkType 序列化器，只包含核心字段。
    """
    class Meta:
        model = FilmWorkType
        fields = ['id', 'name', 'code', 'is_active']


class FilmWorkCategoryCreateSerializer(serializers.ModelSerializer):
    """
    FilmWorkType 创建序列化器。
    """
    class Meta:
        model = FilmWorkType        
        fields = ['code', 'name', 'is_active']

    def validate(self, data):
        code = data['code']
        if FilmWorkType.objects.filter(code=code, is_active=True).exists():
            raise serializers.ValidationError(f"已存在代码为 '{code}' 的表演形式")
        return data


class UserFilmworkSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserFilmwork
        fields = [
            'id', 'username', 'email', 'filmwork_type',
            'title', 'description', 'created_at', 'updated_at'
        ]




# 报名主表
class SubmissionFilmCreateSerializer(serializers.ModelSerializer):
    # 使用简单的IntegerField来处理外键ID
    work_type_id = serializers.IntegerField(write_only=True)
    group_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = SubmissionFilm
        fields = [
            'title', 'description', 'creation_time','instructor_name',
            'contact_name', 'contact_phone', 'contact_address', 
            'video_file', 'has_read_terms', 
            'work_type_id', 'group_id'
        ]
    
    def validate_work_type_id(self, value):
        """验证作品形式是否存在"""
        if not FilmWorkType.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("作品形式不存在或不可用")
        return value
    
    def validate_group_id(self, value):
        """验证组别是否存在"""
        if not GroupCategory.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("组别不存在或不可用")
        return value
    
    def create(self, validated_data):
        # 提取外键ID
        work_type_id = validated_data.pop('work_type_id')
        group_id = validated_data.pop('group_id')
        user_id = self.context['request'].user.id
        
        # 创建实例
        submission = SubmissionFilm.objects.create(
            user_id=user_id,
            work_type_id=work_type_id,
            group_id=group_id,
            **validated_data
        )
        return submission

class SubmissionFilmListSerializer(serializers.ModelSerializer):
    work_type_name = serializers.CharField(source='work_type.name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    
    class Meta:
        model = SubmissionFilm
        fields = [
            'id', 'title', 'description', 'creation_time','instructor_name',
            'contact_name', 'contact_phone', 'contact_address', 
            'video_file', 'status', 'rejection_reason', 'has_read_terms',
            'created_at', 'updated_at', 'user_id', 'work_type_id', 'group_id',
            'work_type_name', 'group_name'  
        ]


#参赛人员
class ParticipantAuthorFilmSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantAuthorFilm
        fields = [
            'id', 'name', 'id_card', 
            'gender', 'contact', 'submission_id'
        ]
