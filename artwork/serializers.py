# -*- coding: utf-8 -*-
"""
art 模块的序列化器定义。
负责将模型实例转换为 JSON 格式，并处理数据的验证和反序列化。
"""
from rest_framework import serializers
from competition_configs.models import ArtworkType,GroupCategory  # 从 competition_configs 导入
from .models import UserArtwork, ArtWork
from submissions.models import ParticipantPainting, SubmissionPainting


class ArtWorkSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArtWork
        fields = ['id', 'name', 'code', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class ArtWorkCategorySerializer(serializers.ModelSerializer):
    """
    简化的 ArtworkType 序列化器，只包含核心字段。
    """
    class Meta:
        model = ArtworkType
        fields = ['id', 'name', 'code', 'is_active']


class ArtWorkCategoryCreateSerializer(serializers.ModelSerializer):
    """
    ArtworkType 创建序列化器。
    """
    class Meta:
        model = ArtworkType        
        fields = ['code', 'name', 'is_active']

    def validate(self, data):
        code = data['code']
        if ArtworkType.objects.filter(code=code, is_active=True).exists():
            raise serializers.ValidationError(f"已存在代码为 '{code}' 的表演形式")
        return data


class UserArtworkSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserArtwork
        fields = [
            'id', 'username', 'email', 'artwork_type',
            'title', 'description', 'created_at', 'updated_at'
        ]



#报名主表
class SubmissionArtworkCreateSerializer(serializers.ModelSerializer):
    # 使用简单的IntegerField来处理外键ID
    artwork_type_id = serializers.IntegerField(write_only=True)
    group_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = SubmissionPainting
        fields = [
            'title', 'contact_name', 'contact_phone', 'contact_address',
            'width_cm', 'height_cm', 'creation_time', 'description',
            'artwork_file', 'instructor_name', 'status', 'rejection_reason',
            'has_read_terms', 'created_at', 'updated_at', 'artwork_type_id', 'group_id', 'user_id'
        ]
    
    def validate_artwork_type_id(self, value):
        """验证作品类型是否存在"""
        if not ArtworkType.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("作品类型不存在或不可用")
        return value
    
    def validate_group_id(self, value):
        """验证组别是否存在"""
        if not GroupCategory.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("组别不存在或不可用")
        return value
    
    def create(self, validated_data):
        # 提取外键ID
        artwork_type_id = validated_data.pop('artwork_type_id')
        group_id = validated_data.pop('group_id')
        user_id = self.context['request'].user.id
        
        # 创建实例
        submission = SubmissionPainting.objects.create(
            user_id=user_id,
            artwork_type_id=artwork_type_id,
            group_id=group_id,
            **validated_data
        )
        return submission

class SubmissionArtworkListSerializer(serializers.ModelSerializer):
    artwork_type_name = serializers.CharField(source='artwork_type.name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    
    class Meta:
        model = SubmissionPainting
        fields = [
            'id', 'title', 'contact_name', 'contact_phone', 'contact_address',
            'width_cm', 'height_cm', 'creation_time', 'description',
            'artwork_file', 'instructor_name', 'status', 'rejection_reason',
            'has_read_terms', 'created_at', 'updated_at', 'artwork_type_id', 'user_id', 'group_id',
            'artwork_type_name', 'group_name'
        ]


#参赛人员
class ParticipantArtworkSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantPainting
        fields = [
            'id', 'name', 'id_card', 'ethnicity',
            'gender', 'contact', 'submission_id'
        ]
