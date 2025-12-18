# utils包初始化文件

# 导出OSS相关功能
from .oss import OSSClient, OSSStorage, uploader, oss_client

# 导出导入导出相关功能
from .import_export import (
    BaseImporterExporter,
    VocalImporterExporter,
    create_importer_exporter
)

# 导出文件处理工具
from .file_utils import (
    # 文件验证函数
    validate_file_size,
    validate_file_type,
    validate_image_file,
    validate_video_file,
    validate_document_file,
    validate_vocal_files,
    # 文件操作函数
    get_file_extension,
    generate_unique_filename,
    get_file_info,
    # 常量
    ALLOWED_IMAGE_TYPES,
    ALLOWED_IMAGE_EXTENSIONS,
    ALLOWED_VIDEO_TYPES,
    ALLOWED_VIDEO_EXTENSIONS,
    ALLOWED_DOCUMENT_TYPES,
    ALLOWED_DOCUMENT_EXTENSIONS,
    MAX_IMAGE_SIZE_MB,
    MAX_VIDEO_SIZE_MB,
    MAX_DOCUMENT_SIZE_MB
)

# 导出验证工具
from .validation_utils import (
    # 格式验证
    validate_phone_number,
    validate_id_card,
    validate_email,
    validate_name,
    validate_address,
    # 数据验证
    validate_required_fields,
    validate_string_length,
    validate_positive_number,
    validate_choices,
    # 业务验证
    validate_vocal_performance_duration,
    validate_performer_count,
    # 工具函数
    sanitize_string
)

# 导出视图工具
from .view_utils import (
    # 响应处理
    create_json_response,
    handle_validation_error,
    parse_request_body,
    # 分页和排序
    get_pagination_params,
    paginate_queryset,
    get_sort_params,
    # 过滤
    filter_queryset_by_request,
    # 视图基类和装饰器
    BaseAPIView,
    require_auth,
    # 序列化
    serialize_model,
    serialize_queryset
)

__all__ = [
    # OSS相关
    'OSSClient',
    'OSSStorage',
    'uploader',
    'oss_client',
    # 导入导出相关
    'BaseImporterExporter',
    'VocalImporterExporter',
    'create_importer_exporter',
    # 文件验证
    'validate_file_size',
    'validate_file_type',
    'validate_image_file',
    'validate_video_file',
    'validate_document_file',
    'validate_vocal_files',
    # 文件操作
    'get_file_extension',
    'generate_unique_filename',
    'get_file_info',
    # 常量
    'ALLOWED_IMAGE_TYPES',
    'ALLOWED_IMAGE_EXTENSIONS',
    'ALLOWED_VIDEO_TYPES',
    'ALLOWED_VIDEO_EXTENSIONS',
    'ALLOWED_DOCUMENT_TYPES',
    'ALLOWED_DOCUMENT_EXTENSIONS',
    'MAX_IMAGE_SIZE_MB',
    'MAX_VIDEO_SIZE_MB',
    'MAX_DOCUMENT_SIZE_MB',
    # 格式验证
    'validate_phone_number',
    'validate_id_card',
    'validate_email',
    'validate_name',
    'validate_address',
    # 数据验证
    'validate_required_fields',
    'validate_string_length',
    'validate_positive_number',
    'validate_choices',
    # 业务验证
    'validate_vocal_performance_duration',
    'validate_performer_count',
    # 工具函数
    'sanitize_string',
    # 响应处理
    'create_json_response',
    'handle_validation_error',
    'parse_request_body',
    # 分页和排序
    'get_pagination_params',
    'paginate_queryset',
    'get_sort_params',
    # 过滤
    'filter_queryset_by_request',
    # 视图基类和装饰器
    'BaseAPIView',
    'require_auth',
    # 序列化
    'serialize_model',
    'serialize_queryset'
]