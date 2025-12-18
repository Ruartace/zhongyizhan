from django.http import JsonResponse
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework import filters
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.contrib.auth.decorators import user_passes_test
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.db import connection 
import json
from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from .serializers import ParticipantsVocalSerializer,VocalPerformanceFormCreateSerializer,VocalPerformanceCreateSerializer
from django.core.paginator import Paginator, EmptyPage

from competition_configs.models import VocalPerformanceForm  # 从 competition_configs 导入      
from submissions.models import SubmissionVocal, ParticipantVocal
from .models import GroupCategory, GroupOption
from .serializers import (
    GroupCategorySerializer, GroupOptionSerializer, GroupOptionCreateSerializer,
    VocalPerformanceFormSerializer, VocalPerformanceCategorySerializer, VocalPerformanceCategoryCreateSerializer
)

def is_admin(user):
    return user.is_authenticated and user.is_staff


class VocalPerformanceFormViewSet(viewsets.ModelViewSet):
    queryset = VocalPerformanceForm.objects.filter(is_active=True)
    serializer_class = VocalPerformanceFormSerializer
    permission_classes = [IsAdminUser]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'success': True,
            'message': '作品类型删除成功'
        }, status=status.HTTP_200_OK)


class VocalPerformanceCategoryViewSet(viewsets.ModelViewSet):
    """
    作品分类视图集 - 使用 competition_configs 的模型
    """
    queryset = VocalPerformanceForm.objects.filter(is_active=True)  
    permission_classes = [IsAdminUser]

    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return VocalPerformanceCategoryCreateSerializer
        return VocalPerformanceCategorySerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'success': True,
            'message': '作品分类删除成功'
        }, status=status.HTTP_200_OK)


# JSON API 视图 
@csrf_exempt
@login_required
@user_passes_test(is_admin)
def add_vocalperformance_category(request):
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
            
            if not all([code, name]):
                return JsonResponse({
                    'success': False,
                    'message': '缺少必要参数: code, name'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # 检查是否已存在相同 code 的激活分类
            if VocalPerformanceForm.objects.filter(code=code, is_active=True).exists():
                return JsonResponse({
                    'success': False,
                    'message': '该作品分类代码已存在'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # 方法1：使用原始SQL避免order字段问题
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO vocal_performance_forms (code, name, is_active, created_at, updated_at) VALUES (%s, %s, %s, NOW(), NOW())",
                    [code, name, is_active]
                )
                category_id = cursor.lastrowid
                
                # 获取创建的对象
                cursor.execute(
                    "SELECT id, code, name, is_active, created_at, updated_at FROM vocal_performance_forms WHERE id = %s",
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
                    'created_at': row[4],
                    'updated_at': row[5]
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
@login_required
@user_passes_test(is_admin)
def delete_vocalperformance_category(request):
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
                    "SELECT id FROM vocal_performance_forms WHERE id = %s AND is_active = %s",
                    [category_id, True]
                )
                if not cursor.fetchone():
                    return JsonResponse({
                        'success': False,
                        'message': '分类不存在'
                    }, status=status.HTTP_404_NOT_FOUND)
                
                # 执行软删除
                cursor.execute(
                    "UPDATE vocal_performance_forms SET is_active = %s WHERE id = %s",
                    [False, category_id]
                )
                
                # 检查是否删除成功
                cursor.execute(
                    "SELECT id FROM vocal_performance_forms WHERE id = %s AND is_active = %s",  
                    [category_id, False]
                )
                if cursor.fetchone():
                    return JsonResponse({
                        'success': True,
                        'message': '作品分类删除成功'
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
@login_required
@user_passes_test(is_admin)
def update_vocalperformance_category(request):
    """更新作品分类 - 简化版（不使用updated_at）"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            category_id = data.get('id')
            code = data.get('code')
            name = data.get('name')
            is_active = data.get('is_active')
            
            if not category_id:
                return JsonResponse({
                    'success': False,
                    'message': '缺少分类ID'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # 使用原始SQL更新
            with connection.cursor() as cursor:
                # 检查分类是否存在
                cursor.execute(
                    "SELECT id, code FROM vocal_performance_forms WHERE id = %s",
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
                    cursor.execute(
                        "SELECT id FROM vocal_performance_forms WHERE code = %s AND id != %s AND is_active = %s",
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
                
                # 总是更新 updated_at 字段
                update_fields.append("updated_at = NOW()")

                # 只有有字段要更新时才执行
                if update_fields:
                    params.append(category_id)
                    
                    sql = f"UPDATE vocal_performance_forms SET {', '.join(update_fields)} WHERE id = %s"
                    cursor.execute(sql, params)
                else:
                    return JsonResponse({
                        'success': False,
                        'message': '没有提供要更新的字段'
                    }, status=status.HTTP_400_BAD_REQUEST)
                
                # 获取更新后的数据
                cursor.execute(
                    "SELECT id, code, name, is_active, created_at, updated_at FROM vocal_performance_forms WHERE id = %s",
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
                    'created_at': row[4],
                    'updated_at': row[5]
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
@login_required
@user_passes_test(is_admin)
def get_vocalperformance_categories(request):
    """获取作品分类 (使用原始SQL)"""
    category_id = request.GET.get('id')
    
    # 使用原始SQL查询
    with connection.cursor() as cursor:
        if category_id:
            cursor.execute(
                "SELECT id, code, name, is_active, created_at, updated_at FROM vocal_performance_forms WHERE id = %s AND is_active = %s",
                [category_id, True]
            )
        else:
            cursor.execute(
                "SELECT id, code, name, is_active, created_at, updated_at FROM vocal_performance_forms WHERE is_active = %s ORDER BY name",
                [True]
            )
        
        rows = cursor.fetchall()
    
    categories_data = []
    for row in rows:
        categories_data.append({
            'id': row[0],
            'code': row[1],
            'name': row[2],
            'is_active': row[3],
            'created_at': row[4],
            'updated_at': row[5]
        })
    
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
        }, status=status.HTTP_200_OK)









#报名主表
def json_response(data, status=200):
    """统一的JSON响应格式"""
    return JsonResponse(data, status=status, content_type='application/json')


@csrf_exempt
@login_required
@require_http_methods(["GET", "POST"])
def vocal_performance_list(request):
    """声乐报名列表和创建"""
    
    if request.method == 'GET':
        try:
            # 获取当前用户的报名记录
            performances = SubmissionVocal.objects.filter(user=request.user)
            serializer = VocalPerformanceFormCreateSerializer(performances, many=True)
            return json_response({
                'code': 200,
                'message': 'success',
                'data': serializer.data
            })
        except Exception as e:
            return json_response({
                'code': 500,
                'message': f'服务器错误: {str(e)}'
            }, status=500)
    
    elif request.method == 'POST':
        try:
            # 解析json数据
            if request.content_type != 'application/json':
                return json_response({
                    'code': 400,
                    'message': 'Content-Type必须为application/json'
                }, status=400)
        
            data = json.loads(request.body)

            serializer = VocalPerformanceCreateSerializer(
                data=data, 
                context={'request': request}
            )

            if serializer.is_valid():
                # 保存时关联当前用户
                performance = serializer.save(user=request.user)
                
                # 序列化返回数据
                response_serializer = VocalPerformanceFormCreateSerializer(performance)
                return json_response({
                    'code': 200,
                    'message': '创建成功',
                    'data': response_serializer.data
                })
            else:
                # 数据验证失败
                return json_response({
                    'code': 400,
                    'message': '数据验证失败',
                    'errors': serializer.errors
                }, status=400)
                
        except json.JSONDecodeError:
            return json_response({
                'code': 400,
                'message': 'JSON格式错误'
            }, status=400)
        except Exception as e:
            return json_response({
                'code': 500,
                'message': f'服务器错误: {str(e)}'
            }, status=500)

@csrf_exempt
@login_required
@require_http_methods(["GET", "PUT", "DELETE"])
def vocal_performance_detail(request, pk):
    """声乐报名详情、更新和删除"""
    
    performance = get_object_or_404(SubmissionVocal, pk=pk, user=request.user)

    try:
        form = SubmissionVocal.objects.get(pk=pk, user_id=request.user.id)
    except SubmissionVocal.DoesNotExist:
        return json_response({
            'code': 404,
            'message': '报名表不存在'
        }, status=404)
    
    if request.method == 'GET':
        try:
            serializer = VocalPerformanceFormCreateSerializer(performance)
            return json_response({
                'code': 200,
                'message': 'success',
                'data': serializer.data
            })
        except Exception as e:
            return json_response({
                'code': 500,
                'message': f'服务器错误: {str(e)}'
            }, status=500)
    
    elif request.method == 'PUT':
        try:
            # 检查Content-Type
            if request.content_type != 'application/json':
                return json_response({
                    'code': 400,
                    'message': 'Content-Type必须为application/json'
                }, status=400)
            
            data = json.loads(request.body)
            
            # 如果是草稿状态，可以更新所有字段；如果是已提交状态，只能更新部分字段
            if performance.status != 'draft':
                # 限制已提交表单只能更新特定字段
                allowed_fields = ['contact_phone', 'contact_address']
                for field in data.keys():
                    if field not in allowed_fields and field not in ['user', 'id']:
                        return json_response({
                            'code': 400,
                            'message': f'已提交的表单只能更新{", ".join(allowed_fields)}字段'
                        }, status=400)
            
            # 移除context参数，直接在数据中处理
            serializer = VocalPerformanceCreateSerializer(performance, data=data, partial=True)
            if serializer.is_valid():
                updated_performance = serializer.save()
                response_serializer = VocalPerformanceFormCreateSerializer(updated_performance)
                return json_response({
                    'code': 200,
                    'message': '更新成功',
                    'data': response_serializer.data
                })
            else:
                return json_response({
                    'code': 400,
                    'message': '数据验证失败',
                    'errors': serializer.errors
                }, status=400)
                
        except json.JSONDecodeError:
            return json_response({
                'code': 400,
                'message': 'JSON格式错误'
            }, status=400)
        except Exception as e:
            return json_response({
                'code': 500,
                'message': f'服务器错误: {str(e)}'
            }, status=500)
    
    elif request.method == 'DELETE':
        try:
            # 只能删除草稿状态的报名表
            if form.status != 'draft':
                return json_response({
                    'code': 400,
                    'message': '只能删除草稿状态的报名表'
                }, status=400)
                
            form.delete()
            return json_response({
                'code': 200,
                'message': '删除成功'
            })
        except Exception as e:
            return json_response({
                'code': 500,
                'message': f'服务器错误: {str(e)}'
            }, status=500)


@require_http_methods(["GET"])
def group_categories_list(request):
    groups = GroupCategory.objects.all()
    serializer = GroupCategorySerializer(groups, many=True)
    return JsonResponse({
        'code': 200,
        'message': '成功',
        'data': serializer.data
    })


@csrf_exempt
@login_required
@require_http_methods(["POST"])
def submit_performance(request, pk):
    """提交报名表（从草稿状态提交）"""

    performance = get_object_or_404(SubmissionVocal, pk=pk, user=request.user)
    
    try:
        performance = SubmissionVocal.objects.get(pk=pk, user=request.user)
    except SubmissionVocal.DoesNotExist:
        return json_response({
            'code': 404,
            'message': '报名表不存在'
        }, status=404)
    
    if performance.status != 'draft':
        return json_response({
            'code': 400,
            'message': '只能提交草稿状态的报名表'
        }, status=400)
    
    # 验证必要字段
    required_fields = {
        'title': '演出标题',
        'contact_name': '联系人姓名', 
        'contact_phone': '联系电话',
        'contact_address': '联系地址'
    }
    
    missing_fields = []
    for field, field_name in required_fields.items():
        if not getattr(performance, field):
            missing_fields.append(field_name)
    
    if missing_fields:
        return json_response({
            'code': 400,
            'message': f'请完善以下字段: {", ".join(missing_fields)}'
        }, status=400)
    
    if not performance.has_read_terms:
        return json_response({
            'code': 400,
            'message': '请阅读并同意相关条款'
        }, status=400)
    
    try:
        # 更新状态
        performance.status = 'submitted'
        performance.save()
        
        serializer = VocalPerformanceFormCreateSerializer(performance)
        return json_response({
            'code': 200,
            'message': '提交成功',
            'data': serializer.data
        })
    except Exception as e:
        return json_response({
            'code': 500,
            'message': f'服务器错误: {str(e)}'
        }, status=500)


@api_view(['GET'])
def performance_types(request):
    """
    获取所有可用的演出类型
    """
    types = VocalPerformanceForm.objects.filter(is_active=True).order_by('order')
    serializer = VocalPerformanceFormSerializer(types, many=True)
    return Response({
        'code': 200,
        'message': '成功',
        'data': serializer.data
    })


@api_view(['GET'])
@login_required
def get_all_vocal_performances_with_participants(request):
    """
    获取所有报名信息（包含参赛人员）
    查询参数：
    - page: 页码（默认1）
    - page_size: 每页数量（默认10）
    - status: 按状态过滤
    - user_id: 按用户ID过滤（管理员用）
    """
    try:
        # 获取查询参数
        page = int(request.GET.get('page', 1))
        page_size = int(request.GET.get('page_size', 10))
        status_filter = request.GET.get('status')
        user_id = request.GET.get('user_id')
        
        # 构建查询集
        if request.user.is_staff and user_id:
            # 管理员可以查看指定用户的报名
            performances = SubmissionVocal.objects.filter(user_id=user_id)
        elif request.user.is_staff:
            # 管理员可以查看所有报名
            performances = SubmissionVocal.objects.all()
        else:
            # 普通用户只能查看自己的报名
            performances = SubmissionVocal.objects.filter(user=request.user)
        
        # 应用状态过滤
        if status_filter:
            performances = performances.filter(status=status_filter)
        
        # 按创建时间倒序排列
        performances = performances.order_by('-created_at')
        
        # 分页
        paginator = Paginator(performances, page_size)
        
        try:
            current_page = paginator.page(page)
        except EmptyPage:
            current_page = paginator.page(paginator.num_pages)
        
        # 序列化数据
        serializer = VocalPerformanceFormCreateSerializer(current_page, many=True)
        
        # 返回响应
        return Response({
            'code': 200,
            'message': '获取成功',
            'data': serializer.data,
            'pagination': {
                'current_page': current_page.number,
                'total_pages': paginator.num_pages,
                'total_count': paginator.count,
                'page_size': page_size,
                'has_previous': current_page.has_previous(),
                'has_next': current_page.has_next(),
            }
        })
        
    except Exception as e:
        return Response({
            'code': 500,
            'message': f'服务器错误: {str(e)}',
            'data': []
        }, status=500)





#添加人员
@api_view(['POST'])
@login_required
def create_participant(request):
    """
    创建参赛者（学生、指导老师、指挥、伴奏）
    Body-JSON 格式示例：
    {
        "role": "student",
        "name": "张三",
        "id_card": "11010120000101001X",
        "ethnicity": "汉族",
        "age": 18,
        "gender": "male",
        "grade": "高三",
        "student_id": "2024001",
        "contact": "13800138000",
        "submission_id": 1
    }
    """
    try:
        # 如果请求数据是字符串格式，转换为字典
        if isinstance(request.data, str):
            data = json.loads(request.data)
        else:
            data = request.data
        
        serializer = ParticipantsVocalSerializer(data=data)
        
        if serializer.is_valid():
            participant = serializer.save()
            return Response({
                "code": 200,
                "message": "添加成功",
                "data": {
                    "id": participant.id,
                    "name": participant.name,
                    "role": participant.role,
                    "role_display": participant.get_role_display()
                }
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "code": 400,
            "message": "数据验证失败",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
            
    except json.JSONDecodeError:
        return Response({
            'code': 400,
            'message': 'JSON格式错误'
        }, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({
            'code': 500,
            'message': f'服务器错误: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@login_required
def get_all_participants(request):
    """
    获取所有参赛者数据（支持分页和过滤）
    查询参数：
    - page: 页码（默认1）
    - page_size: 每页数量（默认10）
    - role: 按角色过滤
    - submission_id: 按提交ID过滤
    """
    try:
        # 获取查询参数
        page = int(request.GET.get('page', 1))
        page_size = int(request.GET.get('page_size', 10))
        role = request.GET.get('role')
        submission_id = request.GET.get('submission_id')
        
        # 构建查询集
        participants = ParticipantVocal.objects.all().order_by('-id')
        
        # 应用过滤
        if role:
            participants = participants.filter(role=role)
        if submission_id:
            participants = participants.filter(submission_id=submission_id)
        
        # 分页
        paginator = Paginator(participants, page_size)
        
        try:
            current_page = paginator.page(page)
        except EmptyPage:
            current_page = paginator.page(paginator.num_pages)
        
        # 序列化数据
        serializer = ParticipantsVocalSerializer(current_page, many=True)
        
        # 返回响应
        return Response({
            'code': 200,
            'message': '获取成功',
            'data': serializer.data,
            'pagination': {
                'current_page': current_page.number,
                'total_pages': paginator.num_pages,
                'total_count': paginator.count,
                'page_size': page_size,
                'has_previous': current_page.has_previous(),
                'has_next': current_page.has_next(),
            }
        })
        
    except Exception as e:
        return Response({
            'code': 500,
            'message': f'服务器错误: {str(e)}',
            'data': []
        }, status=500)

                     
@login_required
@api_view(['GET'])
def get_submission_id_participants(request, submission_id):
    """
    根据 submission_id 获取所有相关人员
    """
    try:
        # 验证 submission 是否存在
        submission = get_object_or_404(SubmissionVocal, id=submission_id)
        
        # 获取该 submission 的所有参与者
        participants = ParticipantVocal.objects.filter(submission_id=submission_id)
        
        serializer = ParticipantsVocalSerializer(participants, many=True)
        
        return Response({
            "code": 200,
            "message": "获取成功",
            "data": {
                "submission_id": submission_id,
                "total_count": participants.count(),
                "participants": serializer.data
            }
        })
        
    except SubmissionVocal.DoesNotExist:
        return Response({
            "code": 404,
            "message": "指定的submission不存在"
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            "code": 500,
            "message": f"服务器错误: {str(e)}"
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@login_required
@api_view(['DELETE'])
def delete_participants(request, id=None):
    """
    删除参赛人员
    支持两种方式：
    1. 单个删除: DELETE /api/participants/1/
    2. 批量删除: DELETE /api/participants/ + Body-JSON
    """
    try:
        # 方式1：通过URL参数删除单个
        if id is not None:
            participant = get_object_or_404(ParticipantVocal, id=id)
            participant_name = participant.name
            participant_role = participant.get_role_display()
            
            participant.delete()
            
            return Response({
                'code': 200,
                'message': f'成功删除 {participant_name}({participant_role})',
                'deleted_count': 1,
                'deleted_info': {
                    'id': id,
                    'name': participant_name,
                    'role': participant_role
                }
            })
        
        # 方式2：通过请求体批量删除
        ids = request.data.get('ids', [])
        
        if not ids:
            return Response({
                'code': 400,
                'message': '请提供要删除的ID列表',
                'deleted_count': 0
            }, status=status.HTTP_400_BAD_REQUEST)
        
        if not isinstance(ids, list):
            return Response({
                'code': 400,
                'message': 'ids 必须是数组格式',
                'deleted_count': 0
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # 验证和过滤ID
        valid_ids = []
        invalid_ids = []
        
        for id_value in ids:
            if isinstance(id_value, int) and id_value > 0:
                valid_ids.append(id_value)
            else:
                invalid_ids.append(id_value)
        
        if not valid_ids:
            return Response({
                'code': 400,
                'message': '请提供有效的ID列表',
                'deleted_count': 0,
                'invalid_ids': invalid_ids
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # 查询要删除的记录
        participants_to_delete = ParticipantVocal.objects.filter(id__in=valid_ids)
        existing_ids = set(participants_to_delete.values_list('id', flat=True))
        non_existent_ids = set(valid_ids) - existing_ids
        
        # 获取删除前的信息（用于响应）
        deleted_info = list(participants_to_delete.values('id', 'name', 'role'))
        
        # 执行删除
        with transaction.atomic():
            deleted_count, _ = participants_to_delete.delete()
        
        # 构建响应
        response_data = {
            'code': 200,
            'message': f'成功删除 {deleted_count} 条记录',
            'deleted_count': deleted_count,
            'deleted_info': deleted_info
        }
        
        if non_existent_ids:
            response_data['warning'] = f'以下ID不存在: {sorted(non_existent_ids)}'
            response_data['non_existent_ids'] = sorted(non_existent_ids)
        
        if invalid_ids:
            response_data['warning'] = f'以下ID格式无效: {invalid_ids}'
            response_data['invalid_ids'] = invalid_ids
        
        return Response(response_data)
        
    except ParticipantVocal.DoesNotExist:
        return Response({
            'code': 404,
            'message': '指定的记录不存在',
            'deleted_count': 0
        }, status=status.HTTP_404_NOT_FOUND)
        
    except Exception as e:
        return Response({
            'code': 500,
            'message': f'服务器错误: {str(e)}',
            'deleted_count': 0
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)