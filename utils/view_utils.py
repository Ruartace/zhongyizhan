# utils/view_utils.py
from typing import Dict, List, Any, Optional
from django.http import JsonResponse, HttpResponseBadRequest
from django.views import View
from django.db.models import Model, QuerySet
from django.core.exceptions import ValidationError
import json


def create_json_response(data: Any = None, success: bool = True, message: str = "", 
                        status_code: int = 200) -> JsonResponse:
    """
    创建标准化的JSON响应
    
    Args:
        data: 响应数据
        success: 是否成功
        message: 响应消息
        status_code: HTTP状态码
        
    Returns:
        JsonResponse: 标准化的JSON响应对象
    """
    response_data = {
        'success': success,
        'message': message,
    }
    
    if data is not None:
        response_data['data'] = data
    
    return JsonResponse(response_data, status=status_code)


def handle_validation_error(error: ValidationError) -> JsonResponse:
    """
    处理验证错误，返回标准化的错误响应
    
    Args:
        error: ValidationError异常对象
        
    Returns:
        JsonResponse: 错误响应对象
    """
    # 处理错误消息
    if hasattr(error, 'message_dict'):
        # 表单验证错误（字典格式）
        errors = error.message_dict
    elif hasattr(error, 'messages'):
        # 其他验证错误（列表格式）
        errors = {'non_field_errors': error.messages}
    else:
        # 字符串错误
        errors = {'non_field_errors': [str(error)]}
    
    return create_json_response(
        data={'errors': errors},
        success=False,
        message='数据验证失败',
        status_code=400
    )


def parse_request_body(request) -> Dict[str, Any]:
    """
    解析请求体，支持JSON和表单数据
    
    Args:
        request: HTTP请求对象
        
    Returns:
        Dict[str, Any]: 解析后的数据字典
    
    Raises:
        ValueError: 如果请求体解析失败
    """
    if request.content_type == 'application/json':
        try:
            return json.loads(request.body)
        except json.JSONDecodeError:
            raise ValueError("无效的JSON格式")
    else:
        # 处理表单数据
        data = dict(request.POST)
        # 将单值列表转换为单个值
        for key, value in data.items():
            if isinstance(value, list) and len(value) == 1:
                data[key] = value[0]
        return data


def get_pagination_params(request, default_page: int = 1, default_page_size: int = 10) -> Dict[str, int]:
    """
    获取分页参数
    
    Args:
        request: HTTP请求对象
        default_page: 默认页码
        default_page_size: 默认每页大小
        
    Returns:
        Dict[str, int]: 包含page和page_size的字典
    """
    try:
        page = int(request.GET.get('page', default_page))
        page_size = int(request.GET.get('page_size', default_page_size))
        
        # 确保页码和每页大小为正数
        page = max(1, page)
        page_size = max(1, min(page_size, 100))  # 限制最大每页100条
        
        return {'page': page, 'page_size': page_size}
    except (ValueError, TypeError):
        return {'page': default_page, 'page_size': default_page_size}


def paginate_queryset(queryset: QuerySet, page: int, page_size: int) -> Dict[str, Any]:
    """
    分页处理查询集
    
    Args:
        queryset: Django查询集
        page: 页码
        page_size: 每页大小
        
    Returns:
        Dict[str, Any]: 包含分页信息和数据的字典
    """
    # 计算总数
    total = queryset.count()
    
    # 计算分页
    start = (page - 1) * page_size
    end = start + page_size
    
    # 获取当前页数据
    items = list(queryset[start:end])
    
    # 计算总页数
    total_pages = (total + page_size - 1) // page_size
    
    return {
        'items': items,
        'page': page,
        'page_size': page_size,
        'total': total,
        'total_pages': total_pages,
        'has_next': page < total_pages,
        'has_prev': page > 1
    }


def get_sort_params(request, default_sort: str = 'id', allowed_sorts: List[str] = None) -> str:
    """
    获取排序参数
    
    Args:
        request: HTTP请求对象
        default_sort: 默认排序字段
        allowed_sorts: 允许的排序字段列表
        
    Returns:
        str: 排序字段（带排序方向）
    """
    sort = request.GET.get('sort', default_sort)
    
    # 验证排序字段
    if allowed_sorts:
        # 处理降序
        if sort.startswith('-'):
            field_name = sort[1:]
            if field_name in allowed_sorts:
                return sort
        elif sort in allowed_sorts:
            return sort
        # 如果不允许，返回默认排序
        return default_sort
    
    return sort


def filter_queryset_by_request(queryset: QuerySet, request, allowed_filters: List[str]) -> QuerySet:
    """
    根据请求参数过滤查询集
    
    Args:
        queryset: Django查询集
        request: HTTP请求对象
        allowed_filters: 允许的过滤字段列表
        
    Returns:
        QuerySet: 过滤后的查询集
    """
    filters = {}
    
    # 获取查询参数
    for field in allowed_filters:
        value = request.GET.get(field)
        if value is not None:
            filters[field] = value
    
    # 应用过滤
    if filters:
        queryset = queryset.filter(**filters)
    
    return queryset


class BaseAPIView(View):
    """
    API视图基类，提供通用功能
    """
    
    def dispatch(self, request, *args, **kwargs):
        """
        重写dispatch方法，添加异常处理
        """
        try:
            return super().dispatch(request, *args, **kwargs)
        except ValidationError as e:
            return handle_validation_error(e)
        except ValueError as e:
            return create_json_response(
                success=False,
                message=str(e),
                status_code=400
            )
        except Exception as e:
            # 在生产环境中，应该记录异常并返回更通用的错误消息
            return create_json_response(
                success=False,
                message=f'服务器错误: {str(e)}',
                status_code=500
            )
    
    def get_request_data(self, request) -> Dict[str, Any]:
        """
        获取请求数据
        """
        if request.method in ['GET', 'DELETE']:
            return dict(request.GET)
        else:
            return parse_request_body(request)
    
    def success_response(self, data: Any = None, message: str = "成功") -> JsonResponse:
        """
        返回成功响应
        """
        return create_json_response(data=data, success=True, message=message)
    
    def error_response(self, message: str = "失败", status_code: int = 400, data: Any = None) -> JsonResponse:
        """
        返回错误响应
        """
        return create_json_response(data=data, success=False, message=message, status_code=status_code)


def require_auth(view_func):
    """
    认证装饰器（简化版本）
    
    注意：在实际使用中，应该使用Django的login_required装饰器或DRF的认证机制
    """
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return create_json_response(
                success=False,
                message="需要登录",
                status_code=401
            )
        return view_func(request, *args, **kwargs)
    return wrapper


def serialize_model(instance: Model, fields: List[str] = None) -> Dict[str, Any]:
    """
    序列化模型实例为字典
    
    Args:
        instance: Django模型实例
        fields: 要序列化的字段列表，None表示所有字段
        
    Returns:
        Dict[str, Any]: 序列化后的字典
    """
    from django.forms.models import model_to_dict
    
    # 如果指定了字段，只序列化这些字段
    if fields:
        return model_to_dict(instance, fields=fields)
    
    # 否则序列化所有字段
    return model_to_dict(instance)


def serialize_queryset(queryset: QuerySet, fields: List[str] = None) -> List[Dict[str, Any]]:
    """
    序列化查询集为字典列表
    
    Args:
        queryset: Django查询集
        fields: 要序列化的字段列表
        
    Returns:
        List[Dict[str, Any]]: 序列化后的字典列表
    """
    return [serialize_model(instance, fields) for instance in queryset]