from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.conf import settings
from django.utils import timezone
import json


class LogRecord(models.Model):
    """
    简化审计日志模型
    记录用户的关键操作，包含：操作执行者、时间、操作、对象、IP地址
    """
    # 操作执行者
    operator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                 null=True, blank=True, related_name="log_records",
                                 verbose_name="操作执行者", help_text="执行此操作的用户")

    # 时间
    operation_time = models.DateTimeField(auto_now_add=True, verbose_name="操作时间",
                                          help_text="操作发生的时间")

    # 操作
    operation = models.CharField(max_length=128, verbose_name="操作类型",
                                 help_text="例如：用户登录、创建订单、更新商品、删除用户等")

    # 对象
    target_object = models.CharField(max_length=255, blank=True, verbose_name="操作对象",
                                     help_text="被操作的对象标识，如：订单#123、用户admin等")

    # IP地址
    ip_address = models.GenericIPAddressField(null=True, blank=True, verbose_name="IP地址",
                                              help_text="执行操作的用户IP地址")

    class Meta:
        db_table = "log_records"  # 表名
        verbose_name = "操作日志"
        verbose_name_plural = "操作日志"
        ordering = ["-operation_time"]  # 默认按时间倒序
        indexes = [
            models.Index(fields=["operation"]),
            models.Index(fields=["operation_time"]),
            models.Index(fields=["operator", "operation_time"]),
            models.Index(fields=["target_object"]),
        ]

    def __str__(self):
        """
        返回日志记录的字符串表示
        """
        operator_info = self.operator.username if self.operator else "系统"
        target_info = f" - {self.target_object}" if self.target_object else ""
        return f"[{self.operation_time.strftime('%Y-%m-%d %H:%M:%S')}] {operator_info} - {self.operation}{target_info}"

    def to_dict(self):
        """
        将日志记录转换为字典格式
        """
        return {
            "id": self.id,
            "operator": self.operator.username if self.operator else None,
            "operation": self.operation,
            "target_object": self.target_object,
            "ip_address": self.ip_address,
            "operation_time": self.operation_time.isoformat(),
        }

    @classmethod
    def record(cls, operator, operation, target_object="", ip_address=None):
        """
        便捷地创建并保存一条日志记录

        Args:
            operator (User): 执行操作的用户实例。
            operation (str): 操作类型，如 "用户登录", "创建订单"。
            target_object (str, optional): 操作对象的标识。默认为空字符串。
            ip_address (str, optional): 执行操作的用户IP地址。默认为None。

        Returns:
            LogRecord or None: 创建并保存的 LogRecord 实例，或者None（当日志功能关闭时）。
        """
        # 检查是否开启日志记录功能
        from django.conf import settings
        if not getattr(settings, 'ENABLE_AUDIT_LOGS', True):
            return None
            
        log_entry = cls(
            operator=operator,
            operation=operation,
            target_object=target_object,
            ip_address=ip_address,
        )
        log_entry.save()
        return log_entry
