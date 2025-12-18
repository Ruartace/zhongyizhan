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
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.core.exceptions import ObjectDoesNotExist
from rest_framework.decorators import api_view      
from .serializers import (
    SubmissionCalligraphyCreateSerializer, SubmissionCalligraphyListSerializer, ParticipantCalligraphySerializer
)

from competition_configs.models import CalligraphyType, GroupCategory  # 从 competition_configs 导入          
from .models import  Calligraphy
from .serializers import (
    CalligraphySerializer, CalligraphyTypeSerializer, CalligraphyTypeCreateSerializer
)

def is_admin(user):
    return user.is_authenticated and user.is_staff


class CalligraphyViewSet(viewsets.ModelViewSet):
    queryset = Calligraphy.objects.filter(is_active=True)
    serializer_class = CalligraphySerializer
    permission_classes = [IsAdminUser]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'success': True,
            'message': '作品类型删除成功'
        }, status=status.HTTP_200_OK)


class CalligraphyTypeViewSet(viewsets.ModelViewSet):
    """
    作品分类视图集 - 使用 competition_configs 的模型
    """
    queryset = CalligraphyType.objects.filter(is_active=True)  
    permission_classes = [IsAdminUser]

    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return CalligraphyTypeCreateSerializer
        return CalligraphyTypeSerializer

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
def add_calligraphy_category(request):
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
            if CalligraphyType.objects.filter(code=code, is_active=True).exists():
                return JsonResponse({
                    'success': False,
                    'message': '该作品分类代码已存在'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # 方法1：使用原始SQL避免order字段问题
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO calligraphy_types (code, name, is_active) VALUES (%s, %s, %s)",
                    [code, name, is_active]
                )
                category_id = cursor.lastrowid
                
                # 获取创建的对象
                cursor.execute(
                    "SELECT id, code, name, is_active FROM calligraphy_types WHERE id = %s",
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
                    'is_active': row[3]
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
def delete_calligraphy_category(request):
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
                    "SELECT id FROM calligraphy_types WHERE id = %s AND is_active = %s",
                    [category_id, True]
                )
                if not cursor.fetchone():
                    return JsonResponse({
                        'success': False,
                        'message': '分类不存在'
                    }, status=status.HTTP_404_NOT_FOUND)
                
                # 执行软删除
                cursor.execute(
                    "UPDATE calligraphy_types SET is_active = %s WHERE id = %s",
                    [False, category_id]
                )
                
                # 检查是否删除成功
                cursor.execute(
                    "SELECT id FROM calligraphy_types WHERE id = %s AND is_active = %s",  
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
def update_calligraphy_category(request):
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
                    "SELECT id, code FROM calligraphy_types WHERE id = %s",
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
                        "SELECT id FROM calligraphy_types WHERE code = %s AND id != %s AND is_active = %s",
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
                
                # 只有有字段要更新时才执行
                if update_fields:
                    params.append(category_id)
                    
                    sql = f"UPDATE calligraphy_types SET {', '.join(update_fields)} WHERE id = %s"
                    cursor.execute(sql, params)
                else:
                    return JsonResponse({
                        'success': False,
                        'message': '没有提供要更新的字段'
                    }, status=status.HTTP_400_BAD_REQUEST)
                
                # 获取更新后的数据
                cursor.execute(
                    "SELECT id, code, name, is_active FROM calligraphy_types WHERE id = %s",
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
                    'is_active': row[3]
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
def get_calligraphy_categories(request):
    """获取作品分类 (使用原始SQL)"""
    category_id = request.GET.get('id')
    
    # 使用原始SQL查询
    with connection.cursor() as cursor:
        if category_id:
            cursor.execute(
                "SELECT id, code, name, is_active FROM calligraphy_types WHERE id = %s AND is_active = %s",
                [category_id, True]
            )
        else:
            cursor.execute(
                "SELECT id, code, name, is_active FROM calligraphy_types WHERE is_active = %s ORDER BY name",
                [True]
            )
        
        rows = cursor.fetchall()
    
    categories_data = []
    for row in rows:
        categories_data.append({
            'id': row[0],
            'code': row[1],
            'name': row[2],
            'is_active': row[3]
        })
    
    return JsonResponse({
        'success': True,
        'data': categories_data
    }, status=status.HTTP_200_OK)





#报名主表
@csrf_exempt
@require_http_methods(["POST"])
@login_required
def submission_calligraphy_create_safe(request):
    """
    安全创建报名（完全使用原始SQL，避免ORM问题）- 书法
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_id = request.user.id
            
            print("接收到的报名数据:", data)  # 调试信息
            
            # 必需字段验证
            required_fields = ['calligraphy_type_id', 'group_id', 'has_read_terms']
            for field in required_fields:
                if field not in data:
                    return JsonResponse({
                        'code': 400,
                        'message': f'缺少必要字段: {field}',
                        'data': None
                    })
            
            # 验证书法类型是否存在且激活
            calligraphy_type_id = data['calligraphy_type_id']
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, name FROM calligraphy_types WHERE id = %s AND is_active = %s",
                    [calligraphy_type_id, True]
                )
                calligraphy_type = cursor.fetchone()
                if not calligraphy_type:
                    return JsonResponse({
                        'code': 400,
                        'message': '作品类型不存在或不可用',
                        'data': None
                    })
            
            # 验证组别是否存在且激活
            group_id = data['group_id']
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, name FROM group_categories WHERE id = %s AND is_active = %s",
                    [group_id, True]
                )
                group_category = cursor.fetchone()
                if not group_category:
                    return JsonResponse({
                        'code': 400,
                        'message': '组别不存在或不可用',
                        'data': None
                    })
            
            # 获取当前时间
            from django.utils import timezone
            current_time = timezone.now()
            
            # 构建插入语句和参数 - 包含所有可能字段
            fields = ['user_id', 'calligraphy_type_id', 'group_id', 'status', 'created_at', 'updated_at']
            values = [user_id, calligraphy_type_id, group_id, 'draft', current_time, current_time]
            
            # 处理各个字段
            field_mappings = {
                'title': 'title',
                'description': 'description', 
                'width_cm': 'width_cm',
                'height_cm': 'height_cm',
                'contact_name': 'contact_name',
                'contact_phone': 'contact_phone',
                'contact_address': 'contact_address',
                'calligraphy_file': 'calligraphy_file',
                'instructor_name': 'instructor_name',
                'has_read_terms': 'has_read_terms'
            }
            
            for data_field, db_field in field_mappings.items():
                if data_field in data:
                    fields.append(db_field)
                    values.append(data[data_field])
            
            # 特殊处理 creation_time 字段
            if 'creation_time' in data:
                creation_time = data['creation_time']
                try:
                    # 处理不同的日期格式
                    from datetime import datetime
                    if '/' in creation_time:
                        creation_dt = datetime.strptime(creation_time, '%Y/%m/%d')
                    elif '-' in creation_time:
                        creation_dt = datetime.strptime(creation_time, '%Y-%m-%d')
                    else:
                        # 默认使用当前时间
                        creation_dt = current_time
                    
                    fields.append('creation_time')
                    values.append(creation_dt)
                    print(f"处理后的创作时间: {creation_dt}")
                except ValueError as e:
                    print(f"日期格式解析错误: {e}, 使用当前时间")
                    fields.append('creation_time')
                    values.append(current_time)
            
            # 构建占位符
            placeholders = ['%s'] * len(fields)
            
            print(f"最终字段列表: {fields}")  # 调试信息
            print(f"最终参数值: {values}")   # 调试信息
            print(f"字段数量: {len(fields)}, 参数数量: {len(values)}")  # 调试信息
            
            # 执行插入
            with connection.cursor() as cursor:
                sql = f"""
                    INSERT INTO submissions_calligraphy 
                    ({', '.join(fields)}) 
                    VALUES ({', '.join(placeholders)})
                """
                print(f"执行的SQL: {sql}")  # 调试信息
                cursor.execute(sql, values)
                submission_id = cursor.lastrowid
                print(f"创建成功，报名ID: {submission_id}")
            
            # 获取创建的报名完整信息
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        sp.id, sp.title, sp.description, sp.creation_time, sp.width_cm, sp.height_cm,
                        sp.contact_name, sp.contact_phone, sp.contact_address, 
                        sp.artwork_file, sp.status, sp.has_read_terms, 
                        sp.created_at, sp.updated_at, sp.instructor_name,
                        sp.user_id, sp.calligraphy_type_id, sp.group_id,
                        ct.name as calligraphy_type_name, 
                        gc.name as group_name
                    FROM submissions_calligraphy sp
                    LEFT JOIN calligraphy_types ct ON sp.calligraphy_type_id = ct.id
                    LEFT JOIN group_categories gc ON sp.group_id = gc.id
                    WHERE sp.id = %s
                """, [submission_id])
                
                row = cursor.fetchone()
                if not row:
                    return JsonResponse({
                        'code': 500,
                        'message': '创建成功但无法获取报名数据',
                        'data': None
                    })
                
                # 构建返回数据
                submission_data = {
                    'id': row[0],
                    'title': row[1],
                    'description': row[2],
                    'creation_time': row[3].isoformat() if row[3] else None,
                    'width_cm': row[4],
                    'height_cm': row[5],
                    'contact_name': row[6],
                    'contact_phone': row[7],
                    'contact_address': row[8],
                    'artwork_file': row[9],   
                    'status': row[10],
                    'has_read_terms': bool(row[11]),
                    'created_at': row[12].isoformat() if row[12] else None,
                    'updated_at': row[13].isoformat() if row[13] else None,
                    'instructor_name': row[14],
                    'user_id': row[15],
                    'calligraphy_type_id': row[16],
                    'calligraphy_type_name': row[17],
                    'group_id': row[18],
                    'group_name': row[19]
                }
            
            return JsonResponse({
                'code': 201,
                'message': '创建成功',
                'data': submission_data
            })
                
        except json.JSONDecodeError as e:
            return JsonResponse({
                'code': 400,
                'message': f'JSON格式错误: {str(e)}',
                'data': None
            })
        except Exception as e:
            import traceback
            error_detail = traceback.format_exc()
            print(f"报名创建错误: {error_detail}")  # 记录详细错误
            return JsonResponse({
                'code': 500,
                'message': f'服务器错误: {str(e)}',
                'data': None
            })



@csrf_exempt
@login_required
@require_http_methods(["GET", "POST"])
def submission_calligraphy_list(request):
    """获取报名列表或创建新报名"""
    if request.method == 'GET':
        try:
            user_id = request.GET.get('user_id')
            status = request.GET.get('status')
            
            # 使用原始SQL查询报名列表，避免ORM问题
            with connection.cursor() as cursor:
                base_sql = """
                    SELECT 
                        sd.id, sd.title, sd.description, sd.creation_time, sd.width_cm, sd.height_cm,
                        sd.contact_name, sd.contact_phone, sd.contact_address, 
                        sd.artwork_file, sd.status, sd.has_read_terms, 
                        sd.created_at, sd.updated_at,
                        sd.user_id, sd.calligraphy_type_id, sd.group_id,
                        ct.name as calligraphy_type_name, 
                        gc.name as group_name
                    FROM submissions_calligraphy sd
                    LEFT JOIN calligraphy_types ct ON sd.calligraphy_type_id = ct.id
                    LEFT JOIN group_categories gc ON sd.group_id = gc.id
                    WHERE 1=1
                """
                params = []
                
                if user_id:
                    base_sql += " AND sd.user_id = %s"
                    params.append(user_id)
                
                if status:
                    base_sql += " AND sd.status = %s"
                    params.append(status)
                
                base_sql += " ORDER BY sd.created_at DESC"
                
                cursor.execute(base_sql, params)
                rows = cursor.fetchall()
            
            # 构建返回数据
            submissions_data = []
            for row in rows:
                submission_data = {
                    'id': row[0],
                    'title': row[1],
                    'description': row[2],
                    'creation_time': row[3].isoformat() if row[3] else None,
                    'width_cm': row[4],
                    'height_cm': row[5],
                    'contact_name': row[6],
                    'contact_phone': row[7],
                    'contact_address': row[8],
                    'calligraphy_file': row[9],   
                    'status': row[10],
                    'has_read_terms': row[11],
                    'created_at': row[12].isoformat() if row[12] else None,
                    'updated_at': row[13].isoformat() if row[13] else None,
                    'user_id': row[14],
                    'calligraphy_type_id': row[15],
                    'group_id': row[16],
                    'calligraphy_type_name': row[17],
                    'group_name': row[18]
                }
                submissions_data.append(submission_data)
            
            return JsonResponse({
                'code': 200,
                'message': '成功',
                'data': submissions_data
            })
            
        except Exception as e:
            import traceback
            error_detail = traceback.format_exc()
            print(f"获取报名列表错误: {error_detail}")
            return JsonResponse({
                'code': 500,
                'message': f'服务器错误: {str(e)}',
                'data': None
            })
    
    elif request.method == 'POST':
        # 直接调用安全创建函数
        return submission_calligraphy_create_safe(request)


def get_submission_detail(pk):
    """
    获取报名详情的辅助函数（包含老师和学生信息）- 修复版
    """
    with connection.cursor() as cursor:
        # 获取报名基本信息
        cursor.execute("""
            SELECT 
                sp.id, sp.title, sp.description, sp.creation_time, sp.width_cm, sp.height_cm,
                sp.contact_name, sp.contact_phone, sp.contact_address,
                sp.artwork_file, sp.status, sp.rejection_reason, sp.has_read_terms,
                sp.created_at, sp.updated_at, sp.user_id, sp.calligraphy_type_id, sp.group_id,
                ct.name as calligraphy_type_name, 
                gc.name as group_name,
                sp.instructor_name  -- 添加这个字段
            FROM submissions_calligraphy sp
            LEFT JOIN calligraphy_types ct ON sp.calligraphy_type_id = ct.id
            LEFT JOIN group_categories gc ON sp.group_id = gc.id
            WHERE sp.id = %s
        """, [pk])
        
        row = cursor.fetchone()
        if not row:
            return None
        
        # 构建报名基本信息 - 修正字段索引
        submission_data = {
            'id': row[0],
            'title': row[1],
            'description': row[2],
            'creation_time': row[3].isoformat() if row[3] else None,
            'width_cm': row[4],
            'height_cm': row[5],
            'contact_name': row[6],
            'contact_phone': row[7],
            'contact_address': row[8],
            'artwork_file': row[9],           
            'status': row[10],                
            'rejection_reason': row[11],      
            'has_read_terms': bool(row[12]),  
            'created_at': row[13].isoformat() if row[13] else None,  
            'updated_at': row[14].isoformat() if row[14] else None,  
            'user_id': row[15],               
            'calligraphy_type_id': row[16],       
            'group_id': row[17],              
            'calligraphy_type_name': row[18],    
            'group_name': row[19],            
            'instructor_name': row[20] if row[20] else "",  
            'students': []  
        }
    
    # 获取参赛学生信息 - 修正表名
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, name, id_card,  gender, student_id, contact, submission_id
            FROM participants_calligraphy  
            WHERE submission_id = %s
        """, [pk])
        
        students = cursor.fetchall()
        for student in students:
            student_data = {
                'id': student[0],
                'name': student[1],
                'id_card': student[2],
                'gender': student[3],
                'student_id': student[4],
                'contact': student[5],
                'submission_id': student[6]
            }
            submission_data['students'].append(student_data)
    
    return submission_data



@csrf_exempt
@login_required
@require_http_methods(["GET", "PUT", "DELETE"])
def submission_calligraphy_detail(request, pk):
    """获取、更新或删除特定报名（使用原始SQL）"""
    # 首先检查报名是否存在
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, status, has_read_terms 
            FROM submissions_calligraphy 
            WHERE id = %s
        """, [pk])
        submission_row = cursor.fetchone()
        
        if not submission_row:
            return JsonResponse({
                'code': 404,
                'message': '报名记录不存在',
                'data': None
            })
    
    submission_id, current_status, has_read_terms = submission_row
    
    if request.method == 'GET':
        try:
            submission_data = get_submission_detail(pk)
            if not submission_data:
                return JsonResponse({
                    'code': 404,
                    'message': '报名记录不存在',
                    'data': None
                })
            
            return JsonResponse({
                'code': 200,
                'message': '成功',
                'data': submission_data
            })
            
        except Exception as e:
            return JsonResponse({
                'code': 500,
                'message': f'服务器错误: {str(e)}',
                'data': None
            })
    
    elif request.method == 'PUT':
        try:
            # 添加详细的JSON解析错误处理
            print(f"PUT请求体: {request.body}")  # 调试信息
            
            if not request.body:
                return JsonResponse({
                    'code': 400,
                    'message': '请求体为空',
                    'data': None
                })
            
            try:
                data = json.loads(request.body)
                print(f"解析后的JSON数据: {data}")  # 调试信息
            except json.JSONDecodeError as e:
                print(f"JSON解析错误: {e}")  # 调试信息
                return JsonResponse({
                    'code': 400,
                    'message': f'JSON格式错误: {str(e)}',
                    'data': None
                })
            
            # 检查是否可以编辑（只有草稿状态可以编辑）
            if current_status != 'draft':
                return JsonResponse({
                    'code': 400,
                    'message': '当前状态不允许编辑',
                    'data': None
                })
            
            # 构建更新字段和参数
            update_fields = []
            params = []
            
            # 可更新字段列表
            allowed_fields = {
                'title': 'title',
                'description': 'description',
                'width_cm': 'width_cm',
                'height_cm': 'height_cm',
                'contact_name': 'contact_name',
                'contact_phone': 'contact_phone',
                'contact_address': 'contact_address',
                'has_read_terms': 'has_read_terms',
                'calligraphy_type_id': 'calligraphy_type_id',
                'group_id': 'group_id'
            }
            
            # 验证并添加更新字段
            for field, db_field in allowed_fields.items():
                if field in data:
                    print(f"处理字段: {field}, 值: {data[field]}")  # 调试信息
                    
                    # 如果是外键字段，需要验证存在性
                    if field == 'calligraphy_type_id':
                        with connection.cursor() as cursor:
                            cursor.execute(
                                "SELECT id FROM calligraphy_types WHERE id = %s AND is_active = %s",
                                [data[field], True]
                            )
                            if not cursor.fetchone():
                                return JsonResponse({
                                    'code': 400,
                                    'message': '书法类型不存在或不可用',
                                    'data': None
                                })
                    
                    elif field == 'group_id':
                        with connection.cursor() as cursor:
                            cursor.execute(
                                "SELECT id FROM group_categories WHERE id = %s AND is_active = %s",
                                [data[field], True]
                            )
                            if not cursor.fetchone():
                                return JsonResponse({
                                    'code': 400,
                                    'message': '组别不存在或不可用',
                                    'data': None
                                })
                    
                    update_fields.append(f"{db_field} = %s")
                    params.append(data[field])
            
            # 如果没有要更新的字段
            if not update_fields:
                return JsonResponse({
                    'code': 400,
                    'message': '没有提供要更新的字段',
                    'data': None
                })
            
            # 添加更新时间
            from django.utils import timezone
            update_fields.append("updated_at = %s")
            params.append(timezone.now())
            
            # 添加WHERE条件
            params.append(pk)
            
            print(f"更新字段: {update_fields}")  # 调试信息
            print(f"更新参数: {params}")  # 调试信息
            
            # 执行更新
            with connection.cursor() as cursor:
                sql = f"UPDATE submissions_calligraphy SET {', '.join(update_fields)} WHERE id = %s"
                cursor.execute(sql, params)
            
            # 获取更新后的完整报名信息
            updated_submission = get_submission_detail(pk)
            if not updated_submission:
                return JsonResponse({
                    'code': 500,
                    'message': '更新成功但无法获取更新后的数据',
                    'data': None
                })
            
            return JsonResponse({
                'code': 200,
                'message': '更新成功',
                'data': updated_submission
            })
                
        except Exception as e:
            import traceback
            error_detail = traceback.format_exc()
            print(f"更新报名错误: {error_detail}")  # 调试信息
            return JsonResponse({
                'code': 500,
                'message': f'服务器错误: {str(e)}',
                'data': None
            })
    
    elif request.method == 'DELETE':
        # 检查是否可以删除（只有草稿状态可以删除）
        if current_status != 'draft':
            return JsonResponse({
                'code': 400,
                'message': '当前状态不允许删除',
                'data': None
            })
        
        # 执行删除
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM submissions_calligraphy WHERE id = %s", [pk])
        
        return JsonResponse({
            'code': 200,
            'message': '删除成功',
            'data': None
        })


@csrf_exempt
@login_required
@require_http_methods(["POST"])
def submit_calligraphy(request, pk):
    """提交报名（从草稿状态改为已提交）- 使用原始SQL"""
    # 首先检查报名是否存在
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, status, has_read_terms 
            FROM submissions_calligraphy 
            WHERE id = %s
        """, [pk])
        submission_row = cursor.fetchone()
        
        if not submission_row:
            return JsonResponse({
                'code': 404,
                'message': '报名记录不存在',
                'data': None
            })
    
    submission_id, current_status, has_read_terms = submission_row
    
    # 检查状态
    if current_status != 'draft':
        return JsonResponse({
            'code': 400,
            'message': '只有草稿状态的报名可以提交',
            'data': None
        })
    
    # 检查是否已阅读条款
    if not has_read_terms:
        return JsonResponse({
            'code': 400,
            'message': '必须阅读并同意相关条款后才能提交',
            'data': None
        })
    
    # 更新状态为已提交
    from django.utils import timezone
    with connection.cursor() as cursor:
        cursor.execute("""
            UPDATE submissions_calligraphy 
            SET status = %s, updated_at = %s 
            WHERE id = %s
        """, ['submitted', timezone.now(), pk])
    
    return JsonResponse({
        'code': 200,
        'message': '提交成功',
        'data': {
            'id': pk, 
            'status': 'submitted'
        }
    })



#参赛人员
@csrf_exempt
@login_required
@require_http_methods(["POST"])
def add_student_participant(request, submission_id):
    """添加参赛学生"""
    try:
        # 检查报名是否存在
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM submissions_calligraphy WHERE id = %s", [submission_id])
            if not cursor.fetchone():
                return JsonResponse({
                    'code': 404,
                    'message': '报名记录不存在',
                    'data': None
                })
        
        data = json.loads(request.body)
        
        # 验证必需字段
        required_fields = ['name', 'id_card']
        for field in required_fields:
            if field not in data:
                return JsonResponse({
                    'code': 400,
                    'message': f'缺少必要字段: {field}',
                    'data': None
                })
        
        # 构建插入语句
        fields = ['submission_id', 'name', 'id_card']
        values = [submission_id, data['name'], data['id_card']]
        
        # 可选字段
        optional_fields = {
            'gender': 'gender',
            'student_id': 'student_id',
            'contact': 'contact'
        }
        
        for field, db_field in optional_fields.items():
            if field in data:
                fields.append(db_field)
                values.append(data[field])
        
        # 执行插入
        with connection.cursor() as cursor:
            placeholders = ['%s'] * len(fields)
            sql = f"INSERT INTO participants_calligraphy ({', '.join(fields)}) VALUES ({', '.join(placeholders)})"
            cursor.execute(sql, values)
            participant_id = cursor.lastrowid
        
        # 获取刚插入的数据
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, name, id_card, gender,  student_id, contact, submission_id
                FROM participants_calligraphy WHERE id = %s
            """, [participant_id])
            row = cursor.fetchone()
        
        student_data = {
            'id': row[0],
            'name': row[1],
            'id_card': row[2],
            'gender': row[3],
            'student_id': row[4],
            'contact': row[5],
            'submission_id': row[6]
        }
        
        return JsonResponse({
            'code': 201,
            'message': '添加学生成功',
            'data': student_data
        })
        
    except json.JSONDecodeError:
        return JsonResponse({
            'code': 400,
            'message': 'JSON格式错误',
            'data': None
        })
    except Exception as e:
        return JsonResponse({
            'code': 500,
            'message': f'服务器错误: {str(e)}',
            'data': None
        })



@csrf_exempt
@login_required
@require_http_methods(["DELETE"])
def delete_student_participant(request, student_id):
    """删除单个学生参与人"""
    try:
        # 检查学生是否存在
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, submission_id FROM participants_calligraphy WHERE id = %s", [student_id])
            student_row = cursor.fetchone()
            
            if not student_row:
                return JsonResponse({
                    'code': 404,
                    'message': '学生记录不存在',
                    'data': None
                })
        
        # 执行删除
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM participants_calligraphy WHERE id = %s", [student_id])
        
        return JsonResponse({
            'code': 200,
            'message': '删除学生成功',
            'data': {'deleted_id': student_id}
        })
        
    except Exception as e:
        return JsonResponse({
            'code': 500,
            'message': f'服务器错误: {str(e)}',
            'data': None
        })


@csrf_exempt
@login_required
@require_http_methods(["DELETE"])
def batch_delete_students(request):
    """批量删除学生参与人"""
    try:
        data = json.loads(request.body)
        student_ids = data.get('student_ids', [])
        
        if not student_ids:
            return JsonResponse({
                'code': 400,
                'message': '缺少student_ids参数',
                'data': None
            })
        
        if not isinstance(student_ids, list):
            return JsonResponse({
                'code': 400,
                'message': 'student_ids必须是数组',
                'data': None
            })
        
        # 检查所有学生是否存在
        with connection.cursor() as cursor:
            placeholders = ', '.join(['%s'] * len(student_ids))
            cursor.execute(f"SELECT id FROM participants_calligraphy WHERE id IN ({placeholders})", student_ids)
            existing_students = [row[0] for row in cursor.fetchall()]
        
        # 找出不存在的ID
        non_existing_ids = set(student_ids) - set(existing_students)
        if non_existing_ids:
            return JsonResponse({
                'code': 404,
                'message': f'以下学生ID不存在: {list(non_existing_ids)}',
                'data': None
            })
        
        # 执行批量删除
        with connection.cursor() as cursor:
            placeholders = ', '.join(['%s'] * len(student_ids))
            cursor.execute(f"DELETE FROM participants_calligraphy WHERE id IN ({placeholders})", student_ids)
            deleted_count = cursor.rowcount
        
        return JsonResponse({
            'code': 200,
            'message': f'批量删除学生成功，共删除{deleted_count}条记录',
            'data': {
                'deleted_count': deleted_count,
                'deleted_ids': student_ids
            }
        })
        
    except json.JSONDecodeError:
        return JsonResponse({
            'code': 400,
            'message': 'JSON格式错误',
            'data': None
        })
    except Exception as e:
        return JsonResponse({
            'code': 500,
            'message': f'服务器错误: {str(e)}',
            'data': None
        })