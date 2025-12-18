# utils/file_utils.py
import os
from django.core.exceptions import ValidationError
from typing import Tuple, List, Optional

# 允许的图片类型
ALLOWED_IMAGE_TYPES = {
    'image/jpeg', 'image/jpg', 'image/png', 'image/gif', 'image/webp'
}
ALLOWED_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}

# 允许的视频类型
ALLOWED_VIDEO_TYPES = {
    'video/mp4', 'video/avi', 'video/mov', 'video/wmv', 'video/flv', 'video/mpg', 'video/mpeg'
}
ALLOWED_VIDEO_EXTENSIONS = {'.mp4', '.avi', '.mov', '.wmv', '.flv', '.mpg', '.mpeg'}

# 允许的文档类型
ALLOWED_DOCUMENT_TYPES = {
    'application/pdf', 'application/msword', 
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
    'application/vnd.ms-excel', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
}
ALLOWED_DOCUMENT_EXTENSIONS = {'.pdf', '.doc', '.docx', '.xls', '.xlsx'}

# 文件大小限制（单位：MB）
DEFAULT_MAX_SIZE_MB = 10
MAX_IMAGE_SIZE_MB = 5
MAX_VIDEO_SIZE_MB = 200
MAX_DOCUMENT_SIZE_MB = 50


def get_file_extension(filename: str) -> str:
    """
    获取文件扩展名（小写）
    
    Args:
        filename: 文件名
        
    Returns:
        str: 文件扩展名（包含点）
    """
    return os.path.splitext(filename)[1].lower()


def validate_file_size(file_obj, max_size_mb: int = DEFAULT_MAX_SIZE_MB) -> None:
    """
    验证文件大小
    
    Args:
        file_obj: 文件对象
        max_size_mb: 最大允许大小（MB）
        
    Raises:
        ValidationError: 如果文件大小超过限制
    """
    # 获取文件大小
    file_obj.seek(0, os.SEEK_END)
    file_size = file_obj.tell()
    file_obj.seek(0)  # 重置文件指针
    
    max_size_bytes = max_size_mb * 1024 * 1024
    if file_size > max_size_bytes:
        raise ValidationError(f"文件大小不能超过{max_size_mb}MB")


def validate_file_type(filename: str, allowed_extensions: set) -> None:
    """
    根据文件扩展名验证文件类型
    
    Args:
        filename: 文件名
        allowed_extensions: 允许的扩展名集合
        
    Raises:
        ValidationError: 如果文件类型不允许
    """
    extension = get_file_extension(filename)
    if extension not in allowed_extensions:
        allowed_str = ', '.join(allowed_extensions)
        raise ValidationError(f"不支持的文件类型。允许的类型: {allowed_str}")


def validate_image_file(file_obj, max_size_mb: int = MAX_IMAGE_SIZE_MB) -> None:
    """
    验证图片文件
    
    Args:
        file_obj: 文件对象
        max_size_mb: 最大允许大小（MB）
        
    Raises:
        ValidationError: 如果文件不符合要求
    """
    # 验证文件大小
    validate_file_size(file_obj, max_size_mb)
    
    # 验证文件类型
    validate_file_type(file_obj.name, ALLOWED_IMAGE_EXTENSIONS)


def validate_video_file(file_obj, max_size_mb: int = MAX_VIDEO_SIZE_MB) -> None:
    """
    验证视频文件
    
    Args:
        file_obj: 文件对象
        max_size_mb: 最大允许大小（MB）
        
    Raises:
        ValidationError: 如果文件不符合要求
    """
    # 验证文件大小
    validate_file_size(file_obj, max_size_mb)
    
    # 验证文件类型
    validate_file_type(file_obj.name, ALLOWED_VIDEO_EXTENSIONS)


def validate_document_file(file_obj, max_size_mb: int = MAX_DOCUMENT_SIZE_MB) -> None:
    """
    验证文档文件
    
    Args:
        file_obj: 文件对象
        max_size_mb: 最大允许大小（MB）
        
    Raises:
        ValidationError: 如果文件不符合要求
    """
    # 验证文件大小
    validate_file_size(file_obj, max_size_mb)
    
    # 验证文件类型
    validate_file_type(file_obj.name, ALLOWED_DOCUMENT_EXTENSIONS)


def generate_unique_filename(original_filename: str, prefix: str = "") -> str:
    """
    生成唯一的文件名
    
    Args:
        original_filename: 原始文件名
        prefix: 可选的前缀
        
    Returns:
        str: 唯一的文件名
    """
    import uuid
    from datetime import datetime
    
    extension = get_file_extension(original_filename)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    random_str = uuid.uuid4().hex[:8]
    
    filename_parts = [part for part in [prefix, timestamp, random_str] if part]
    return f"{'_'.join(filename_parts)}{extension}"


def get_file_info(file_obj) -> dict:
    """
    获取文件信息
    
    Args:
        file_obj: 文件对象
        
    Returns:
        dict: 包含文件信息的字典
    """
    # 获取文件大小
    file_obj.seek(0, os.SEEK_END)
    file_size = file_obj.tell()
    file_obj.seek(0)  # 重置文件指针
    
    return {
        'name': file_obj.name,
        'size': file_size,
        'size_mb': round(file_size / (1024 * 1024), 2),
        'extension': get_file_extension(file_obj.name),
    }


def validate_vocal_files(video_file=None, score_file=None) -> Tuple[bool, List[str]]:
    """
    验证声乐报名相关文件
    
    Args:
        video_file: 视频文件对象
        score_file: 乐谱文件对象
        
    Returns:
        Tuple[bool, List[str]]: (是否验证通过, 错误信息列表)
    """
    errors = []
    
    # 验证视频文件
    if video_file:
        try:
            validate_video_file(video_file)
        except ValidationError as e:
            errors.append(f"视频文件错误: {str(e)}")
    
    # 验证乐谱文件
    if score_file:
        try:
            validate_document_file(score_file)
        except ValidationError as e:
            errors.append(f"乐谱文件错误: {str(e)}")
    
    return len(errors) == 0, errors