# utils/validation_utils.py
import re
from typing import Dict, List, Optional, Any
from django.core.exceptions import ValidationError


def validate_phone_number(phone: str) -> bool:
    """
    验证手机号码格式
    
    Args:
        phone: 手机号码
        
    Returns:
        bool: 是否为有效的手机号码
    """
    # 中国大陆手机号正则表达式
    pattern = r'^1[3-9]\d{9}$'
    return bool(re.match(pattern, phone))


def validate_id_card(id_card: str) -> bool:
    """
    验证身份证号码格式（简单验证）
    
    Args:
        id_card: 身份证号码
        
    Returns:
        bool: 是否为有效的身份证号码
    """
    # 18位身份证正则表达式
    pattern = r'^[1-9]\d{5}(19|20)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{3}[0-9Xx]$'
    return bool(re.match(pattern, id_card))


def validate_email(email: str) -> bool:
    """
    验证邮箱格式
    
    Args:
        email: 邮箱地址
        
    Returns:
        bool: 是否为有效的邮箱地址
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_name(name: str, min_length: int = 1, max_length: int = 20) -> bool:
    """
    验证姓名
    
    Args:
        name: 姓名
        min_length: 最小长度
        max_length: 最大长度
        
    Returns:
        bool: 是否为有效的姓名
    """
    # 支持中文、英文、点号和空格
    pattern = r'^[\u4e00-\u9fa5a-zA-Z\s.]+$'
    if not re.match(pattern, name):
        return False
    
    # 检查长度
    length = len(name.strip())
    return min_length <= length <= max_length


def validate_required_fields(data: Dict[str, Any], required_fields: List[str]) -> List[str]:
    """
    验证必填字段
    
    Args:
        data: 数据字典
        required_fields: 必填字段列表
        
    Returns:
        List[str]: 缺失的字段列表
    """
    missing_fields = []
    for field in required_fields:
        if field not in data or data[field] in (None, '', []):
            missing_fields.append(field)
    return missing_fields


def validate_string_length(value: Any, field_name: str, min_length: int = 0, max_length: int = 255) -> None:
    """
    验证字符串长度
    
    Args:
        value: 要验证的值
        field_name: 字段名称（用于错误消息）
        min_length: 最小长度
        max_length: 最大长度
        
    Raises:
        ValidationError: 如果长度不符合要求
    """
    if not isinstance(value, str):
        raise ValidationError(f"{field_name}必须是字符串类型")
    
    length = len(value)
    if length < min_length:
        raise ValidationError(f"{field_name}长度不能少于{min_length}个字符")
    if length > max_length:
        raise ValidationError(f"{field_name}长度不能超过{max_length}个字符")


def validate_positive_number(value: Any, field_name: str, allow_zero: bool = False) -> None:
    """
    验证正数
    
    Args:
        value: 要验证的值
        field_name: 字段名称（用于错误消息）
        allow_zero: 是否允许为0
        
    Raises:
        ValidationError: 如果不是有效的正数
    """
    if not isinstance(value, (int, float)):
        raise ValidationError(f"{field_name}必须是数字类型")
    
    if allow_zero:
        if value < 0:
            raise ValidationError(f"{field_name}不能为负数")
    else:
        if value <= 0:
            raise ValidationError(f"{field_name}必须大于0")


def validate_choices(value: Any, field_name: str, choices: List[Any]) -> None:
    """
    验证选项值
    
    Args:
        value: 要验证的值
        field_name: 字段名称（用于错误消息）
        choices: 允许的选项列表
        
    Raises:
        ValidationError: 如果值不在允许的选项中
    """
    if value not in choices:
        choices_str = ', '.join(str(choice) for choice in choices)
        raise ValidationError(f"{field_name}必须是以下值之一: {choices_str}")


def validate_vocal_performance_duration(minutes: int, seconds: int) -> None:
    """
    验证声乐表演时长
    
    Args:
        minutes: 分钟数
        seconds: 秒数
        
    Raises:
        ValidationError: 如果时长不符合要求
    """
    # 验证分钟数
    if minutes < 0:
        raise ValidationError("分钟数不能为负数")
    if minutes > 120:  # 最大2小时
        raise ValidationError("表演时长不能超过120分钟")
    
    # 验证秒数
    if seconds < 0 or seconds > 59:
        raise ValidationError("秒数必须在0-59之间")
    
    # 验证总时长
    total_seconds = minutes * 60 + seconds
    if total_seconds == 0:
        raise ValidationError("表演时长不能为0")
    if total_seconds > 7200:  # 最大2小时
        raise ValidationError("表演时长不能超过2小时")


def validate_performer_count(count: int) -> None:
    """
    验证表演者数量
    
    Args:
        count: 表演者数量
        
    Raises:
        ValidationError: 如果数量不符合要求
    """
    if not isinstance(count, int):
        raise ValidationError("表演者数量必须是整数")
    if count < 1:
        raise ValidationError("表演者数量至少为1人")
    if count > 100:
        raise ValidationError("表演者数量不能超过100人")


def sanitize_string(value: str) -> str:
    """
    清理字符串，去除首尾空格并替换连续空格
    
    Args:
        value: 原始字符串
        
    Returns:
        str: 清理后的字符串
    """
    if not isinstance(value, str):
        return value
    
    # 去除首尾空格
    value = value.strip()
    
    # 替换连续的空格为单个空格
    value = re.sub(r'\s+', ' ', value)
    
    return value


def validate_address(address: str, max_length: int = 200) -> None:
    """
    验证地址
    
    Args:
        address: 地址字符串
        max_length: 最大长度
        
    Raises:
        ValidationError: 如果地址不符合要求
    """
    if not isinstance(address, str):
        raise ValidationError("地址必须是字符串类型")
    
    # 清理地址
    address = sanitize_string(address)
    
    # 检查长度
    if len(address) == 0:
        raise ValidationError("地址不能为空")
    if len(address) > max_length:
        raise ValidationError(f"地址长度不能超过{max_length}个字符")