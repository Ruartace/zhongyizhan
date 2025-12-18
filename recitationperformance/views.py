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

from competition_configs.models import RecitationPerformanceType,GroupCategory  # 从 competition_configs 导入          
from submissions.models import SubmissionRecitation,ParticipantTeacherRecitation,ParticipantStudentRecitation
from .serializers import (
    SubmissionRecitationCreateSerializer, 
    SubmissionRecitationListSerializer,
    ParticipantTeacherRecitationSerializer,
    ParticipantStudentRecitationSerializer
)

from competition_configs.models import RecitationPerformanceType,GroupCategory  # 从 competition_configs 导入          
from .models import  RecitationPerformance
from .serializers import (
    RecitationPerformanceSerializer, RecitationPerformanceCategorySerializer, RecitationPerformanceCategoryCreateSerializer
)

def is_admin(user):
    return user.is_authenticated and user.is_staff


class RecitationPerformanceViewSet(viewsets.ModelViewSet):
    queryset = RecitationPerformance.objects.filter(is_active=True)
    serializer_class = RecitationPerformanceSerializer
    permission_classes = [IsAdminUser]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'success': True,
            'message': '作品类型删除成功'
        }, status=status.HTTP_200_OK)


class RecitationPerformanceCategoryViewSet(viewsets.ModelViewSet):
    """
    作品分类视图集 - 使用 competition_configs 的模型
    """
    queryset = RecitationPerformanceType.objects.filter(is_active=True)  
    permission_classes = [IsAdminUser]

    def get_serializer_class(self):
        if self.action in ['create', 'update']:
            return RecitationPerformanceCategoryCreateSerializer
        return RecitationPerformanceCategorySerializer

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
def add_recitationperformance_category(request):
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
            if RecitationPerformanceType.objects.filter(code=code, is_active=True).exists():
                return JsonResponse({
                    'success': False,
                    'message': '该作品分类代码已存在'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # 方法1：使用原始SQL避免order字段问题
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO recitation_performance_types (code, name, is_active) VALUES (%s, %s, %s)",
                    [code, name, is_active]
                )
                category_id = cursor.lastrowid
                
                # 获取创建的对象
                cursor.execute(
                    "SELECT id, code, name, is_active FROM recitation_performance_types WHERE id = %s",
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
def delete_recitationperformance_category(request):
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
                    "SELECT id FROM recitation_performance_types WHERE id = %s AND is_active = %s",
                    [category_id, True]
                )
                if not cursor.fetchone():
                    return JsonResponse({
                        'success': False,
                        'message': '分类不存在'
                    }, status=status.HTTP_404_NOT_FOUND)
                
                # 执行软删除
                cursor.execute(
                    "UPDATE recitation_performance_types SET is_active = %s WHERE id = %s",
                    [False, category_id]
                )
                
                # 检查是否删除成功
                cursor.execute(
                    "SELECT id FROM recitation_performance_types WHERE id = %s AND is_active = %s",  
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
def update_recitationperformance_category(request):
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
                    "SELECT id, code FROM recitation_performance_types WHERE id = %s",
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
                        "SELECT id FROM recitation_performance_types WHERE code = %s AND id != %s AND is_active = %s",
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
                    
                    sql = f"UPDATE recitation_performance_types SET {', '.join(update_fields)} WHERE id = %s"
                    cursor.execute(sql, params)
                else:
                    return JsonResponse({
                        'success': False,
                        'message': '没有提供要更新的字段'
                    }, status=status.HTTP_400_BAD_REQUEST)
                
                # 获取更新后的数据
                cursor.execute(
                    "SELECT id, code, name, is_active FROM recitation_performance_types WHERE id = %s",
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
def get_recitationperformance_categories(request):
    """获取作品分类 (使用原始SQL)"""
    category_id = request.GET.get('id')
    
    # 使用原始SQL查询
    with connection.cursor() as cursor:
        if category_id:
            cursor.execute(
                "SELECT id, code, name, is_active FROM recitation_performance_types WHERE id = %s AND is_active = %s",
                [category_id, True]
            )
        else:
            cursor.execute(
                "SELECT id, code, name, is_active FROM recitation_performance_types WHERE is_active = %s ORDER BY name",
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




#报名主表相关
@csrf_exempt
@require_http_methods(["POST"])
@login_required
def submission_recitation_create_safe(request):
    """
    安全创建报名（完全使用原始SQL，避免ORM问题）
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_id = request.user.id
            
            print("接收到的报名数据:", data)  # 调试信息
            
            # 必需字段验证
            required_fields = ['performance_form_id', 'group_id', 'has_read_terms']
            for field in required_fields:
                if field not in data:
                    return JsonResponse({
                        'code': 400,
                        'message': f'缺少必要字段: {field}',
                        'data': None
                    })
            
            # 验证表演类型是否存在且激活
            performance_form_id = data['performance_form_id']
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, name FROM recitation_performance_types WHERE id = %s AND is_active = %s",
                    [performance_form_id, True]
                )
                performance_type = cursor.fetchone()
                if not performance_type:
                    return JsonResponse({
                        'code': 400,
                        'message': '演出类型不存在或不可用',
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
            
            # 构建插入语句和参数
            fields = [
                'user_id', 'performance_form_id', 'group_id', 
                'title', 'description', 'duration_minutes', 'duration_seconds',
                'contact_name', 'contact_phone', 'contact_address', 
                'performer_count', 'has_read_terms', 'status',
                'created_at', 'updated_at'  # 添加时间字段
            ]
            
            values = [
                user_id, 
                performance_form_id, 
                group_id,
                data.get('title', ''),
                data.get('description', ''),
                data.get('duration_minutes', 0),
                data.get('duration_seconds', 0),
                data.get('contact_name', ''),
                data.get('contact_phone', ''),
                data.get('contact_address', ''),
                data.get('performer_count', 0),
                data.get('has_read_terms', False),
                'draft',  # 默认状态为草稿
                current_time,  # created_at
                current_time   # updated_at
            ]
            
            # 处理文件字段（如果有）
            video_file = data.get('video_file')
            if video_file:
                fields.append('video_file')
                values.append(video_file)
            
            # 处理 is_original 字段
            is_original = data.get('is_original', False)
            fields.append('is_original')
            values.append(is_original)
            
            # 构建占位符
            placeholders = ['%s'] * len(fields)
            
            # 执行插入
            with connection.cursor() as cursor:
                sql = f"""
                    INSERT INTO submissions_recitation 
                    ({', '.join(fields)}) 
                    VALUES ({', '.join(placeholders)})
                """
                cursor.execute(sql, values)
                submission_id = cursor.lastrowid
            
            # 获取创建的报名完整信息
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        sd.id, sd.title, sd.description, sd.duration_minutes, sd.duration_seconds,
                        sd.contact_name, sd.contact_phone, sd.contact_address, sd.performer_count,
                        sd.video_file, sd.recitation_text_file, sd.is_original, sd.status, sd.has_read_terms, 
                        sd.created_at, sd.updated_at,
                        sd.user_id, sd.performance_form_id, sd.group_id,
                        dpt.name as performance_form_name, 
                        gc.name as group_name
                    FROM submissions_recitation sd
                    LEFT JOIN recitation_performance_types dpt ON sd.performance_form_id = dpt.id   
                    LEFT JOIN group_categories gc ON sd.group_id = gc.id
                    WHERE sd.id = %s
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
                    'duration_minutes': row[3],
                    'duration_seconds': row[4],
                    'contact_name': row[5],
                    'contact_phone': row[6],
                    'contact_address': row[7],
                    'performer_count': row[8],
                    'video_file': row[9],
                    'recitation_text_file': row[10],
                    'is_original': bool(row[11]),  # 转换为布尔值
                    'status': row[12],
                    'has_read_terms': bool(row[13]),  # 转换为布尔值
                    'created_at': row[14].isoformat() if row[14] else None,
                    'updated_at': row[15].isoformat() if row[15] else None,
                    'user_id': row[16],
                    'performance_form_id': row[17],
                    'group_id': row[18],
                    'performance_form_name': row[19],
                    'group_name': row[20]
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
def submission_recitation_list(request):
    """获取报名列表或创建新报名"""
    if request.method == 'GET':
        try:
            user_id = request.GET.get('user_id')
            status = request.GET.get('status')
            
            # 使用原始SQL查询报名列表，避免ORM问题
            with connection.cursor() as cursor:
                base_sql = """
                    SELECT 
                        sd.id, sd.title, sd.description, sd.duration_minutes, sd.duration_seconds,
                        sd.contact_name, sd.contact_phone, sd.is_original, sd.contact_address, sd.performer_count,
                        sd.video_file, sd.recitation_text_file, sd.status, sd.rejection_reason, sd.has_read_terms,
                        sd.created_at, sd.updated_at, sd.user_id, sd.performance_form_id, sd.group_id,
                        dpt.name as performance_form_name, 
                        gc.name as group_name
                    FROM submissions_recitation sd
                    LEFT JOIN recitation_performance_types dpt ON sd.performance_form_id = dpt.id   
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
                    'duration_minutes': row[3],
                    'duration_seconds': row[4],
                    'contact_name': row[5],
                    'contact_phone': row[6],
                    'is_original': row[7],
                    'contact_address': row[8],
                    'performer_count': row[9],
                    'video_file': row[10],
                    'recitation_text_file': row[11],
                    'status': row[12],
                    'rejection_reason': row[13],
                    'has_read_terms': row[14],
                    'created_at': row[15].isoformat() if row[15] else None,
                    'updated_at': row[16].isoformat() if row[16] else None,
                    'user_id': row[17],
                    'performance_form_id': row[18],
                    'group_id': row[19],
                    'performance_form_name': row[20],
                    'group_name': row[21]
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
        return submission_recitation_create_safe(request)


def get_submission_detail(pk):
    """
    获取报名详情的辅助函数（包含老师和学生信息）
    """
    with connection.cursor() as cursor:
        # 获取报名基本信息
        cursor.execute("""
            SELECT 
                sd.id, sd.title, sd.description, sd.duration_minutes, sd.duration_seconds,
                sd.contact_name, sd.contact_phone, sd.contact_address, sd.performer_count,
                sd.video_file, sd.recitation_text_file,sd.is_original, sd.status, sd.rejection_reason, sd.has_read_terms,
                sd.created_at, sd.updated_at, sd.user_id, sd.performance_form_id, sd.group_id,
                dpt.name as performance_form_name, 
                gc.name as group_name
            FROM submissions_recitation sd
            LEFT JOIN recitation_performance_types dpt ON sd.performance_form_id = dpt.id
            LEFT JOIN group_categories gc ON sd.group_id = gc.id
            WHERE sd.id = %s
        """, [pk])
        
        row = cursor.fetchone()
        if not row:
            return None
        
        # 构建报名基本信息
        submission_data = {
            'id': row[0],
            'title': row[1],
            'description': row[2],
            'duration_minutes': row[3],
            'duration_seconds': row[4],
            'contact_name': row[5],
            'contact_phone': row[6],
            'contact_address': row[7],
            'performer_count': row[8],
            'video_file': row[9],
            'recitation_text_file': row[10],
            'is_original': bool(row[11]),
            'status': row[12],
            'rejection_reason': row[13],
            'has_read_terms': bool(row[14]),
            'created_at': row[15].isoformat() if row[15] else None,
            'updated_at': row[16].isoformat() if row[16] else None,
            'user_id': row[17],
            'performance_form_id': row[18],
            'group_id': row[19],
            'performance_form_name': row[20],
            'group_name': row[21],
            'teachers': [],
            'students': []
        }
    
    # 获取老师信息
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, role, name, id_card, ethnicity, age, gender, school, contact, submission_id
            FROM participants_teacher_recitation 
            WHERE submission_id = %s
        """, [pk])
        
        teachers = cursor.fetchall()
        for teacher in teachers:
            teacher_data = {
                'id': teacher[0],
                'role': teacher[1],
                'name': teacher[2],
                'id_card': teacher[3],
                'ethnicity': teacher[4],
                'age': teacher[5],
                'gender': teacher[6],
                'school': teacher[7],
                'contact': teacher[8],
                'submission_id': teacher[9]
            }
            submission_data['teachers'].append(teacher_data)
    
    # 获取学生信息
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id,role, name, id_card, ethnicity, age, gender, grade, student_id, contact, school, submission_id
            FROM participants_student_recitation 
            WHERE submission_id = %s
        """, [pk])
        
        students = cursor.fetchall()
        for student in students:
            student_data = {
                'id': student[0],
                'role': student[1],
                'name': student[2],
                'id_card': student[3],
                'ethnicity': student[4],
                'age': student[5],
                'gender': student[6],
                'grade': student[7],
                'student_id': student[8],
                'contact': student[9],
                'school': student[10],
                'submission_id': student[11]
            }
            submission_data['students'].append(student_data)
    
    return submission_data



@csrf_exempt
@login_required
@require_http_methods(["GET", "PUT", "DELETE"])
def submission_recitation_detail(request, pk):
    """获取、更新或删除特定报名（使用原始SQL）"""
    # 首先检查报名是否存在
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, status, has_read_terms 
            FROM submissions_recitation 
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
                'duration_minutes': 'duration_minutes',
                'duration_seconds': 'duration_seconds',
                'contact_name': 'contact_name',
                'contact_phone': 'contact_phone',
                'contact_address': 'contact_address',
                'performer_count': 'performer_count',
                'has_read_terms': 'has_read_terms',
                'is_original': 'is_original',
                'performance_form_id': 'performance_form_id',
                'group_id': 'group_id'
            }
            
            # 验证并添加更新字段
            for field, db_field in allowed_fields.items():
                if field in data:
                    print(f"处理字段: {field}, 值: {data[field]}")  # 调试信息
                    
                    # 如果是外键字段，需要验证存在性
                    if field == 'performance_form_id':
                        with connection.cursor() as cursor:
                            cursor.execute(
                                "SELECT id FROM recitation_performance_types WHERE id = %s AND is_active = %s",
                                [data[field], True]
                            )
                            if not cursor.fetchone():
                                return JsonResponse({
                                    'code': 400,
                                    'message': '演出类型不存在或不可用',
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
                sql = f"UPDATE submissions_recitation SET {', '.join(update_fields)} WHERE id = %s"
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
            cursor.execute("DELETE FROM submissions_recitation WHERE id = %s", [pk])
        
        return JsonResponse({
            'code': 200,
            'message': '删除成功',
            'data': None
        })


@csrf_exempt
@login_required
@require_http_methods(["POST"])
def submit_recitation(request, pk):
    """提交报名（从草稿状态改为已提交）- 使用原始SQL"""
    # 首先检查报名是否存在
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, status, has_read_terms 
            FROM submissions_recitation 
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
            UPDATE submissions_recitation 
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
def add_teacher_participant(request, submission_id):
    """添加指导老师或老师伴奏"""
    try:
        # 检查报名是否存在
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM submissions_recitation WHERE id = %s", [submission_id])
            if not cursor.fetchone():
                return JsonResponse({
                    'code': 404,
                    'message': '报名记录不存在',
                    'data': None
                })
        
        data = json.loads(request.body)
        
        # 验证必需字段
        required_fields = ['role', 'name', 'id_card']
        for field in required_fields:
            if field not in data:
                return JsonResponse({
                    'code': 400,
                    'message': f'缺少必要字段: {field}',
                    'data': None
                })
        
        # 构建插入语句
        fields = ['submission_id', 'role', 'name', 'id_card']
        values = [submission_id, data['role'], data['name'], data['id_card']]
        
        # 可选字段
        optional_fields = {
            'ethnicity': 'ethnicity',
            'age': 'age',
            'gender': 'gender',
            'school': 'school',
            'contact': 'contact'
        }
        
        for field, db_field in optional_fields.items():
            if field in data:
                fields.append(db_field)
                values.append(data[field])
        
        # 执行插入
        with connection.cursor() as cursor:
            placeholders = ['%s'] * len(fields)
            sql = f"INSERT INTO participants_teacher_recitation ({', '.join(fields)}) VALUES ({', '.join(placeholders)})"
            cursor.execute(sql, values)
            participant_id = cursor.lastrowid
        
        # 获取刚插入的数据
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, role, name, id_card, ethnicity, age, gender, school, contact, submission_id
                FROM participants_teacher_recitation WHERE id = %s
            """, [participant_id])
            row = cursor.fetchone()
        
        teacher_data = {
            'id': row[0],
            'role': row[1],
            'name': row[2],
            'id_card': row[3],
            'ethnicity': row[4],
            'age': row[5],
            'gender': row[6],
            'school': row[7],
            'contact': row[8],
            'submission_id': row[9]
        }
        
        return JsonResponse({
            'code': 201,
            'message': '添加老师成功',
            'data': teacher_data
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
@require_http_methods(["POST"])
def add_student_participant(request, submission_id):
    """添加参赛学生"""
    try:
        # 检查报名是否存在
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM submissions_recitation WHERE id = %s", [submission_id])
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
        fields = ['submission_id', 'role', 'name', 'id_card']
        values = [submission_id, data['role'], data['name'], data['id_card']]
        
        # 可选字段
        optional_fields = {
            'ethnicity': 'ethnicity',
            'age': 'age',
            'gender': 'gender',
            'grade': 'grade',
            'student_id': 'student_id',
            'contact': 'contact',
            'school': 'school'
        }
        
        for field, db_field in optional_fields.items():
            if field in data:
                fields.append(db_field)
                values.append(data[field])
        
        # 执行插入
        with connection.cursor() as cursor:
            placeholders = ['%s'] * len(fields)
            sql = f"INSERT INTO participants_student_recitation ({', '.join(fields)}) VALUES ({', '.join(placeholders)})"
            cursor.execute(sql, values)
            participant_id = cursor.lastrowid
        
        # 获取刚插入的数据
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, name, role, id_card, ethnicity, age, gender, grade, student_id, contact, school, submission_id
                FROM participants_student_recitation WHERE id = %s
            """, [participant_id])
            row = cursor.fetchone()
        
        student_data = {
            'id': row[0],
            'name': row[1],
            'role': row[2],
            'id_card': row[3],
            'ethnicity': row[4],
            'age': row[5],
            'gender': row[6],
            'grade': row[7],
            'student_id': row[8],
            'contact': row[9],
            'school': row[10],
            'submission_id': row[11]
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
def delete_teacher_participant(request, teacher_id):
    """删除单个老师参与人"""
    try:
        # 检查老师是否存在
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, submission_id FROM participants_teacher_recitation WHERE id = %s", [teacher_id])
            teacher_row = cursor.fetchone()
            
            if not teacher_row:
                return JsonResponse({
                    'code': 404,
                    'message': '老师记录不存在',
                    'data': None
                })
        
        # 执行删除
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM participants_teacher_recitation WHERE id = %s", [teacher_id])
        
        return JsonResponse({
            'code': 200,
            'message': '删除老师成功',
            'data': {'deleted_id': teacher_id}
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
            cursor.execute("SELECT id, submission_id FROM participants_student_recitation WHERE id = %s", [student_id])
            student_row = cursor.fetchone()
            
            if not student_row:
                return JsonResponse({
                    'code': 404,
                    'message': '学生记录不存在',
                    'data': None
                })
        
        # 执行删除
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM participants_student_recitation WHERE id = %s", [student_id])
        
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
def batch_delete_teachers(request):
    """批量删除老师参与人"""
    try:
        data = json.loads(request.body)
        teacher_ids = data.get('teacher_ids', [])
        
        if not teacher_ids:
            return JsonResponse({
                'code': 400,
                'message': '缺少teacher_ids参数',
                'data': None
            })
        
        if not isinstance(teacher_ids, list):
            return JsonResponse({
                'code': 400,
                'message': 'teacher_ids必须是数组',
                'data': None
            })
        
        # 检查所有老师是否存在
        with connection.cursor() as cursor:
            placeholders = ', '.join(['%s'] * len(teacher_ids))
            cursor.execute(f"SELECT id FROM participants_teacher_recitation WHERE id IN ({placeholders})", teacher_ids)
            existing_teachers = [row[0] for row in cursor.fetchall()]
        
        # 找出不存在的ID
        non_existing_ids = set(teacher_ids) - set(existing_teachers)
        if non_existing_ids:
            return JsonResponse({
                'code': 404,
                'message': f'以下老师ID不存在: {list(non_existing_ids)}',
                'data': None
            })
        
        # 执行批量删除
        with connection.cursor() as cursor:
            placeholders = ', '.join(['%s'] * len(teacher_ids))
            cursor.execute(f"DELETE FROM participants_teacher_recitation WHERE id IN ({placeholders})", teacher_ids)
            deleted_count = cursor.rowcount
        
        return JsonResponse({
            'code': 200,
            'message': f'批量删除老师成功，共删除{deleted_count}条记录',
            'data': {
                'deleted_count': deleted_count,
                'deleted_ids': teacher_ids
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
            cursor.execute(f"SELECT id FROM participants_student_recitation WHERE id IN ({placeholders})", student_ids)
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
            cursor.execute(f"DELETE FROM participants_student_recitation WHERE id IN ({placeholders})", student_ids)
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