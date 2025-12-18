from django.http import JsonResponse
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework import filters
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.contrib.auth.decorators import user_passes_test
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Count
from django.db import connection 
import json

from competition_configs.models import AchievementCategory  # 从 competition_configs 导入
from .models import GroupCategory, GroupOption, AchievementType, UserAchievement
from .serializers import (
    GroupCategorySerializer, GroupOptionSerializer, GroupOptionCreateSerializer,
    AchievementTypeSerializer, AchievementCategorySerializer, AchievementCategoryCreateSerializer
)

def is_admin(user):
    return user.is_authenticated and user.is_staff


class AchievementTypeViewSet(viewsets.ModelViewSet):
    queryset = AchievementType.objects.filter(is_active=True)
    serializer_class = AchievementTypeSerializer
    permission_classes = [IsAdminUser]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'success': True,
            'message': '作品类型删除成功'
        }, status=status.HTTP_200_OK)


class AchievementCategoryViewSet(viewsets.ModelViewSet):
    """
    作品分类视图集 - 使用 competition_configs 的模型
    """
    queryset = AchievementCategory.objects.filter(is_active=True, parent__isnull=True) # 默认只显示顶级分类
    permission_classes = [IsAdminUser]

    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return AchievementCategoryCreateSerializer
        return AchievementCategorySerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        parent_id = self.request.query_params.get('parent_id')
        if parent_id == 'null':
            queryset = queryset.filter(parent__isnull=True)
        elif parent_id:
            queryset = queryset.filter(parent_id=parent_id)
        return queryset

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()

        # 软删除所有子类别
        # 递归查找并软删除所有子类别
        def soft_delete_children(category):
            children = AchievementCategory.objects.filter(parent=category)
            for child in children:
                child.is_active = False
                child.save()
                soft_delete_children(child) # 递归调用

        soft_delete_children(instance)
        return Response({
            'success': True,
            'message': '作品分类及其所有子分类删除成功'
        }, status=status.HTTP_200_OK)


# JSON API 视图
@csrf_exempt
@user_passes_test(is_admin)
def add_achievement_category(request):
    """创建作品分类 (JSON API)"""
    print(f"请求方法: {request.method}")

    if request.method == 'POST':
        try:
            print(f"请求体: {request.body}")

            content_type = request.headers.get('Content-Type', '')
            if 'application/json' not in content_type:
                return JsonResponse({
                    'success': False,
                    'message': 'Content-Type 必须是 application/json'
                }, status=status.HTTP_400_BAD_REQUEST)

            data = json.loads(request.body)
            print(f"解析后的数据: {data}")

            code = data.get('code')
            name = data.get('name')
            is_active = data.get('is_active', True)
            parent_id = data.get('parent_id')
            parent_name = data.get('parent_name')

            if not all([code, name]):
                return JsonResponse({
                    'success': False,
                    'message': '缺少必要参数: code, name'
                }, status=status.HTTP_400_BAD_REQUEST)

            # 检查是否已存在相同 code 的激活分类
            if parent_id:
                if AchievementCategory.objects.filter(code=code, parent_id=parent_id, is_active=True).exists():
                    return JsonResponse({
                        'success': False,
                        'message': '该父类别下已存在相同代码的作品分类'
                    }, status=status.HTTP_400_BAD_REQUEST)
            else:
                if AchievementCategory.objects.filter(code=code, parent__isnull=True, is_active=True).exists():
                    return JsonResponse({
                        'success': False,
                        'message': '已存在相同代码的顶级作品分类'
                    }, status=status.HTTP_400_BAD_REQUEST)

            # 方法1：使用原始SQL避免order字段问题
            from django.db import connection
            with connection.cursor() as cursor:
                if parent_id:
                    cursor.execute(
                        "INSERT INTO achievement_categories (code, name, is_active, parent_id, parent_name) VALUES (%s, %s, %s, %s, %s)",
                        [code, name, is_active, parent_id, parent_name]
                    )
                else:
                    cursor.execute(
                        "INSERT INTO achievement_categories (code, name, is_active) VALUES (%s, %s, %s)",
                        [code, name, is_active]
                    )
                category_id = cursor.lastrowid

                # 获取创建的对象
                cursor.execute(
                    "SELECT id, code, name, is_active, parent_id, parent_name FROM achievement_categories WHERE id = %s",
                    [category_id]
                )
                row = cursor.fetchone()

            return JsonResponse({
                'success': True,
                'message': '作品分类添加成功',
                'data': {
                    'id': row[0],
                    'code': row[1],
                    'name': row[2],
                    'is_active': row[3],
                    'parent_id': row[4],
                    'parent_name': row[5] if row[5] else None
                }
            }, status=status.HTTP_200_OK)

        except json.JSONDecodeError as e:
            print(f"JSON 解析错误: {e}")
            return JsonResponse({
                'success': False,
                'message': f'JSON格式错误: {str(e)}'
            }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print(f"服务器错误: {e}")
            return JsonResponse({
                'success': False,
                'message': f'服务器错误: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return JsonResponse({
        'success': False,
        'message': '只支持POST请求'
    }, status=status.HTTP_405_METHOD_NOT_ALLOWED)


@csrf_exempt
@user_passes_test(is_admin)
def delete_achievement_category(request):
    """删除作品分类 (使用原始SQL)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_id = data.get('id')

            if not category_id:
                return JsonResponse({
                    'success': False,
                    'message': '缺少分类ID'
                }, status=status.HTTP_400_BAD_REQUEST)

            # 使用原始SQL进行软删除
            with connection.cursor() as cursor:
                # 检查分类是否存在
                cursor.execute(
                    "SELECT id FROM achievement_categories WHERE id = %s AND is_active = %s",
                    [category_id, True]
                )
                if not cursor.fetchone():
                    return JsonResponse({
                        'success': False,
                        'message': '分类不存在'
                    }, status=status.HTTP_404_NOT_FOUND)

                # 执行软删除：递归更新父分类及其所有子分类的is_active状态（父分类为初始传入的category_id）
                cursor.execute(
                    """
                    WITH RECURSIVE CategoryHierarchy AS (
                        SELECT id
                        FROM achievement_categories
                        WHERE id = %s  -- 包含目标父分类
                        UNION ALL
                        SELECT c.id
                        FROM achievement_categories c
                        INNER JOIN CategoryHierarchy ch ON c.parent_id = ch.id
                    )
                    UPDATE achievement_categories
                    SET is_active = %s
                    WHERE id IN (SELECT id FROM CategoryHierarchy)
                    """,
                    [category_id, False]
                )

                # 统计已软删除的分类总数（父分类+子分类）
                cursor.execute(
                    """
                    WITH RECURSIVE CategoryHierarchy AS (
                        SELECT id
                        FROM achievement_categories
                        WHERE id = %s
                        UNION ALL
                        SELECT c.id
                        FROM achievement_categories c
                        INNER JOIN CategoryHierarchy ch ON c.parent_id = ch.id
                    )
                    SELECT COUNT(id) FROM CategoryHierarchy
                    """,
                    [category_id]
                )
                deleted_count = cursor.fetchone()[0]

                # 单独验证父分类是否已软删除
                cursor.execute(
                    "SELECT id FROM achievement_categories WHERE id = %s AND is_active = %s",
                    [category_id, False]
                )
                if cursor.fetchone():
                    return JsonResponse({
                        'success': True,
                        'message': f'父分类及其子分类删除成功，共删除{deleted_count}个分类',
                        'deleted_parent_id': category_id,
                        'deleted_total': deleted_count
                    }, status=status.HTTP_200_OK)
                else:
                    return JsonResponse({
                        'success': False,
                        'message': '删除失败'
                    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': f'服务器错误: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return JsonResponse({
        'success': False,
        'message': '只支持POST请求'
    }, status=status.HTTP_405_METHOD_NOT_ALLOWED)


@csrf_exempt
@user_passes_test(is_admin)
def update_achievement_category(request):
    """更新作品分类 - 简化版（不使用updated_at）"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_id = data.get('id')
            code = data.get('code')
            name = data.get('name')
            is_active = data.get('is_active')
            parent_id = data.get('parent_id')
            parent_name = data.get('parent_name')

            if not category_id:
                return JsonResponse({
                    'success': False,
                    'message': '缺少分类ID'
                }, status=status.HTTP_400_BAD_REQUEST)

            # 使用原始SQL更新
            with connection.cursor() as cursor:
                # 检查分类是否存在
                cursor.execute(
                    "SELECT id, code, parent_id, parent_name FROM achievement_categories WHERE id = %s",
                    [category_id]
                )
                existing_category = cursor.fetchone()
                if not existing_category:
                    return JsonResponse({
                        'success': False,
                        'message': '分类不存在'
                    }, status=status.HTTP_404_NOT_FOUND)

                # 检查代码是否重复（排除自己）
                if code and code != existing_category[1]:
                    if parent_id:
                        cursor.execute(
                            "SELECT id FROM achievement_categories WHERE code = %s AND parent_id = %s AND parent_name = %s AND id != %s AND is_active = %s",
                            [code, parent_id, parent_name, category_id, True]
                        )
                    else:
                        cursor.execute(
                            "SELECT id FROM achievement_categories WHERE code = %s AND parent_id IS NULL AND id != %s AND is_active = %s",
                            [code, category_id, True]
                        )
                    if cursor.fetchone():
                        return JsonResponse({
                            'success': False,
                            'message': '该作品分类代码已存在'
                        }, status=status.HTTP_400_BAD_REQUEST)

                # 构建更新语句
                update_fields = []
                params = []

                if code is not None:
                    update_fields.append("code = %s")
                    params.append(code)
                if name is not None:
                    update_fields.append("name = %s")
                    params.append(name)
                if is_active is not None:
                    update_fields.append("is_active = %s")
                    params.append(is_active)
                if parent_id is not None:
                    update_fields.append("parent_id = %s")
                    params.append(parent_id)
                if parent_name is not None:
                    update_fields.append("parent_name = %s")
                    params.append(parent_name)

                # 只有有字段要更新时才执行
                if update_fields:
                    params.append(category_id)

                    sql = f"UPDATE achievement_categories SET {', '.join(update_fields)} WHERE id = %s"
                    cursor.execute(sql, params)
                else:
                    return JsonResponse({
                        'success': False,
                        'message': '没有提供要更新的字段'
                    }, status=status.HTTP_400_BAD_REQUEST)

                # 获取更新后的数据
                cursor.execute(
                    "SELECT id, code, name, is_active, parent_id, parent_name FROM achievement_categories WHERE id = %s",
                    [category_id]
                )
                row = cursor.fetchone()

            return JsonResponse({
                'success': True,
                'message': '作品分类更新成功',
                'data': {
                    'id': row[0],
                    'code': row[1],
                    'name': row[2],
                    'is_active': row[3],
                    'parent_id': row[4],
                    'parent_name': row[5]
                }
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': f'服务器错误: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return JsonResponse({
        'success': False,
        'message': '只支持POST请求'
    }, status=status.HTTP_405_METHOD_NOT_ALLOWED)

@csrf_exempt
@user_passes_test(is_admin)
def get_achievement_categories(request):
    """获取作品分类 (使用原始SQL)"""
    category_id = request.GET.get('id')
    parent_id = request.GET.get('parent_id')

    print(f"请求参数 - category_id: {category_id}, parent_id: {parent_id}")

    # 使用原始SQL查询
    with connection.cursor() as cursor:
        # 首先检查表中有任何数据吗
        cursor.execute("SELECT COUNT(*) FROM achievement_categories")
        total_count = cursor.fetchone()[0]
        print(f"表中总记录数: {total_count}")

        sql = "SELECT id, code, name, is_active, parent_id, parent_name FROM achievement_categories WHERE is_active = %s"
        params = [True]

        if category_id:
            sql += " AND id = %s"
            params.append(category_id)
        elif parent_id == 'null':
            sql += " AND parent_id IS NULL"
        elif parent_id:
            sql += " AND parent_id = %s"
            params.append(parent_id)
        # 移除 else 分支，不默认添加 parent_id IS NULL 条件

        sql += " ORDER BY id"

        print(f"执行的SQL: {sql}")
        print(f"参数: {params}")
        
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        print(f"查询返回行数: {len(rows)}")

    categories_data = []
    for row in rows:
        categories_data.append({
            'id': row[0],
            'code': row[1],
            'name': row[2],
            'is_active': row[3],
            'parent_id': row[4],
            'parent_name': row[5]
        })

    print(f"返回的数据: {categories_data}")

    return JsonResponse({
        'success': True,
        'data': categories_data
    }, status=status.HTTP_200_OK)


class GroupCategoryViewSet(viewsets.ModelViewSet):
    """
    组别分类视图集，提供对 GroupCategory 模型的 CRUD 操作。
    """
    queryset = GroupCategory.objects.filter(is_active=True)
    serializer_class = GroupCategorySerializer

    @action(detail=False, methods=['get'], url_path='group-categories')
    def get_group_categories(self, request):
        """
        获取所有激活的组别分类及其选项。
        """
        group_categories = GroupCategory.objects.filter(is_active=True).order_by('name')
        group_options_data = {}
        for category in group_categories:
            options = GroupOption.objects.filter(category=category, is_active=True).order_by('value')
            group_options_data[category.code] = [
                {
                    'value': option.value,
                    'display_name': option.display_name,
                    'max_members': option.max_members,
                    'current_members': option.current_member_count()
                } for option in options
            ]
        return Response(group_options_data)

    def destroy(self, request, *args, **kwargs):
        """
        软删除分类，将 is_active 字段设置为 False。

        Args:
            instance (GroupCategory): 待删除的分类实例
        """
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'success': True,
            'message': '分类删除成功'
        }, status=status.HTTP_200_OK)


class GroupOptionViewSet(viewsets.ModelViewSet):
    """
    组别选项视图集
    提供组别选项的查询、创建、更新、删除与批量创建功能。
    """
    queryset = GroupOption.objects.filter(is_active=True)
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['display_name', 'value', 'category__name']
    ordering_fields = ['created_at', 'display_name']

    def get_serializer_class(self):
        """
        根据动作返回不同序列化器

        Returns:
            serializers.Serializer: 创建/更新时返回创建序列化器，其余返回标准序列化器
        """
        if self.action in ['create', 'update']:
            return GroupOptionCreateSerializer
        return GroupOptionSerializer

    def get_permissions(self):
        """
        根据动作动态设置权限：
        - 管理动作（创建、更新、删除、批量创建）需管理员权限
        - 查询动作需认证用户权限

        Returns:
            list: 权限类实例列表
        """
        if self.action in ['create', 'update', 'destroy', 'bulk_create']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def get_queryset(self):
        """
        构建查询集，支持按分类ID与分类代码筛选，并优化关联查询

        Returns:
            QuerySet[GroupOption]: 已过滤的查询集
        """
        queryset = GroupOption.objects.filter(is_active=True)

        # 按分类筛选
        category_id = self.request.query_params.get('category_id')
        if category_id:
            queryset = queryset.filter(category_id=category_id)

        # 按分类代码筛选
        category_code = self.request.query_params.get('category_code')
        if category_code:
            queryset = queryset.filter(category__code=category_code)

        return queryset.select_related('category').prefetch_related('members')

    def destroy(self, request, *args, **kwargs):
        """
        软删除组别，将 is_active 置为 False

        Returns:
            Response: 删除结果
        """
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'success': True,
            'message': '组别删除成功'
        }, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'])
    def for_dropdown(self, request):
        """
        获取下拉框数据，支持按分类ID或分类代码筛选

        Args:
            request (Request): HTTP请求对象

        Returns:
            Response: 组别选项列表
        """
        category_id = self.request.query_params.get('category_id')
        category_code = self.request.query_params.get('category_code')

        queryset = self.get_queryset()

        if category_id:
            queryset = queryset.filter(category_id=category_id)
        if category_code:
            queryset = queryset.filter(category__code=category_code)

        serializer = GroupOptionSerializer(queryset, many=True)
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'])
    def bulk_create(self, request):
        """
        批量创建组别

        Args:
            request (Request): 请求体包含 groups 列表，每个元素为创建所需字段

        Returns:
            Response: 批量创建结果（成功与失败详情）
        """
        groups_data = request.data.get('groups', [])
        created_groups = []
        errors = []

        for index, group_data in enumerate(groups_data):
            serializer = GroupOptionCreateSerializer(data=group_data)
            if serializer.is_valid():
                group = serializer.save()
                created_groups.append(GroupOptionSerializer(group).data)
            else:
                errors.append({
                    'index': index,
                    'errors': serializer.errors,
                    'data': group_data
                })

        if errors:
            return Response({
                'success': False,
                'message': f'成功创建 {len(created_groups)} 个组别，{len(errors)} 个失败',
                'created_groups': created_groups,
                'errors': errors
            }, status=status.HTTP_207_MULTI_STATUS)

        return Response({
            'success': True,
            'message': f'成功创建 {len(created_groups)} 个组别',
            'data': created_groups
        }, status=status.HTTP_201_CREATED)


