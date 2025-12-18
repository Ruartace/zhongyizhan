# -*- coding: utf-8 -*-
"""
dramaperformance 模块的模型定义。
包含报名类型以及组别管理相关的模型。
"""
from django.db import models
from users.models import User
from competition_configs.models import DramaPerformanceType  # 导入 competition_configs 的模型


class DramaPerformance(models.Model):
    """
    报名类型模型，用于定义不同的类型。
    """
    name = models.CharField(max_length=100, verbose_name="类型名称")
    code = models.SlugField(max_length=50, unique=True, verbose_name="类型代码")
    description = models.TextField(blank=True, verbose_name="描述")
    is_active = models.BooleanField(default=True, verbose_name="是否激活")

    class Meta:
        verbose_name = "类型"
        verbose_name_plural = "类型"
        ordering = ['name']

    def __str__(self):
        return self.name


class UserDramaperformance(models.Model):
    """
    用户表演信息模型，用于存储用户提交的表演作品详细信息。
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="用户")
    dramaperformance_type = models.CharField(max_length=100, verbose_name="类型")
    title = models.CharField(max_length=200, verbose_name="作品标题")
    description = models.TextField(blank=True, verbose_name="作品描述")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        verbose_name = "用户作品信息"
        verbose_name_plural = "用户作品信息"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.title}"


