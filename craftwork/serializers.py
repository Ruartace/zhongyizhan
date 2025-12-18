# craftwork/serializers.py
from rest_framework import serializers
from competition_configs.models import CraftWorkCategory, CraftWorkType, GroupCategory
from .models import UserCraftwork, GroupOption
from submissions.models import SubmissionCraft, ParticipantAuthorCraft

class CraftWorkTypeSerializer(serializers.ModelSerializer):
    """作品类型序列化器"""
    class Meta:
        model = CraftWorkType
        fields = ['id', 'code', 'name', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class CraftWorkTypeCreateSerializer(serializers.ModelSerializer):
    """作品类型创建序列化器"""
    class Meta:
        model = CraftWorkType
        fields = ['code', 'name', 'is_active']

    def validate(self, data):
        code = data.get('code')
        instance = self.instance  # 在更新时会有实例
        
        # 如果是创建操作
        if instance is None:
            if CraftWorkType.objects.filter(code=code, is_active=True).exists():
                raise serializers.ValidationError(f"已存在代码为 '{code}' 的作品类型")
        # 如果是更新操作
        else:
            if CraftWorkType.objects.filter(code=code, is_active=True).exclude(id=instance.id).exists():
                raise serializers.ValidationError(f"已存在代码为 '{code}' 的作品类型")
        
        return data

class CraftWorkCategorySerializer(serializers.ModelSerializer):
    """作品分类序列化器"""
    class Meta:
        model = CraftWorkCategory
        fields = ['id', 'code', 'name', 'is_active']
        read_only_fields = ['created_at', 'updated_at']


class CraftWorkCategoryCreateSerializer(serializers.ModelSerializer):
    """作品分类创建序列化器"""
    class Meta:
        model = CraftWorkCategory
        fields = ['code', 'name', 'is_active']

    def validate(self, data):
        code = data.get('code')
        instance = self.instance  # 在更新时会有实例
        
        # 如果是创建操作
        if instance is None:
            if CraftWorkCategory.objects.filter(code=code, is_active=True).exists():
                raise serializers.ValidationError(f"已存在代码为 '{code}' 的作品分类")
        # 如果是更新操作
        else:
            if CraftWorkCategory.objects.filter(code=code, is_active=True).exclude(id=instance.id).exists():
                raise serializers.ValidationError(f"已存在代码为 '{code}' 的作品分类")
        
        return data


class UserCraftworkSerializer(serializers.ModelSerializer):
    """用户作品序列化器"""
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)
    craftwork_type_name = serializers.CharField(source='craftwork_type.name', read_only=True)
    craftwork_category_name = serializers.CharField(source='craftwork_category.name', read_only=True)

    class Meta:
        model = UserCraftwork
        fields = [
            'id', 'username', 'email', 'craftwork_type', 'craftwork_type_name',
            'craftwork_category', 'craftwork_category_name', 'title', 'description',
            'created_at', 'updated_at'
        ]


class UserCraftworkCreateSerializer(serializers.ModelSerializer):
    """用户作品创建序列化器"""
    class Meta:
        model = UserCraftwork
        fields = ['craftwork_type', 'craftwork_category', 'title', 'description']


class GroupOptionSerializer(serializers.ModelSerializer):
    """组别选项序列化器"""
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





#报名主表
class SubmissionCraftworkCreateSerializer(serializers.ModelSerializer):
    # 使用简单的IntegerField来处理外键ID
    work_category_id = serializers.IntegerField(write_only=True)
    work_type_id = serializers.IntegerField(write_only=True)
    group_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = SubmissionCraft
        fields = [
            'title', 'contact_name', 'contact_phone', 'contact_address',
            'width_cm', 'height_cm', 'creation_time', 'description',
            'artwork_file', 'instructor_name', 'status', 'rejection_reason',
            'has_read_terms', 'created_at', 'updated_at', 'work_type_id', 'work_category_id', 'group_id', 'user_id'
        ]
    
    def validate_work_type_id(self, value):
        """验证作品类型是否存在"""
        if not CraftWorkType.objects.filter(id=value, is_active=True).exists():   
            raise serializers.ValidationError("作品类型不存在或不可用")
        return value
    
    def validate_work_category_id(self, value):
        """验证作品分类是否存在"""
        if not CraftWorkCategory.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("作品分类不存在或不可用")
        return value
    
    def validate_group_id(self, value):
        """验证组别是否存在"""
        if not GroupCategory.objects.filter(id=value, is_active=True).exists():
            raise serializers.ValidationError("组别不存在或不可用")
        return value
    
    def create(self, validated_data):
        # 提取外键ID
        work_type_id = validated_data.pop('work_type_id')
        work_category_id = validated_data.pop('work_category_id')
        group_id = validated_data.pop('group_id')
        user_id = self.context['request'].user.id
        
        # 创建实例
        submission = SubmissionCraftwork.objects.create(
            user_id=user_id,
            work_type_id=work_type_id,
            work_category_id=work_category_id,
            group_id=group_id,
            **validated_data
        )
        return submission

class SubmissionCraftworkListSerializer(serializers.ModelSerializer):
    work_type_name = serializers.CharField(source='work_type.name', read_only=True)
    work_category_name = serializers.CharField(source='work_category.name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    
    class Meta:
        model = SubmissionCraft
        fields = [
            'id', 'title', 'contact_name', 'contact_phone', 'contact_address',
            'width_cm', 'height_cm', 'creation_time', 'description',
            'artwork_file', 'instructor_name', 'status', 'rejection_reason',
            'has_read_terms', 'created_at', 'updated_at', 'work_type_id', 'work_category_id', 'group_id',
            'work_type_name', 'work_category_name', 'group_name'
        ]


#参赛人员
class ParticipantAuthorCraftSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParticipantAuthorCraft
        fields = [
            'id', 'name', 'id_card', 'student_id',
            'gender', 'contact', 'submission_id'
        ]
