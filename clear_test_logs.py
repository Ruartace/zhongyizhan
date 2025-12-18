#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
清理测试日志脚本

用途：在系统正式上线前清理测试阶段产生的审计日志
使用方法：python clear_test_logs.py
注意事项：请确保在确认无误后再执行清理操作
"""

import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import django
django.setup()

from audit_logs.models import LogRecord
from django.conf import settings
import datetime

def clear_test_logs():
    """
    清理测试阶段的日志数据
    """
    print("===== 测试日志清理工具 =====")
    print("警告：此操作将删除所有现有的审计日志记录！")
    print(f"当前日志功能状态: {'已开启' if getattr(settings, 'ENABLE_AUDIT_LOGS', True) else '已关闭'}")
    
    # 获取当前日志记录数量
    log_count = LogRecord.objects.count()
    print(f"当前系统中共有 {log_count} 条日志记录")
    
    if log_count == 0:
        print("系统中没有日志记录需要清理")
        return
    
    # 确认操作
    confirm = input("是否确认清理所有日志记录？(y/N): ")
    if confirm.lower() != 'y':
        print("操作已取消")
        return
    
    # 执行清理
    try:
        # 临时禁用日志记录，避免记录清理操作本身
        original_setting = settings.ENABLE_AUDIT_LOGS
        settings.ENABLE_AUDIT_LOGS = False
        
        # 记录清理前的时间点
        start_time = datetime.datetime.now()
        
        # 删除所有日志记录
        deleted_count, _ = LogRecord.objects.all().delete()
        
        # 恢复原始设置
        settings.ENABLE_AUDIT_LOGS = original_setting
        
        end_time = datetime.datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        print(f"\n✅ 清理完成！")
        print(f"删除了 {deleted_count} 条日志记录")
        print(f"耗时: {duration:.2f} 秒")
        print("\n提示：系统正式上线前，请记得在 settings.py 中将 ENABLE_AUDIT_LOGS 设置为 True")
        
    except Exception as e:
        # 确保恢复设置
        settings.ENABLE_AUDIT_LOGS = original_setting
        print(f"\n❌ 清理失败: {str(e)}")

def show_log_statistics():
    """
    显示日志统计信息
    """
    print("===== 日志统计信息 =====")
    
    total_logs = LogRecord.objects.count()
    print(f"总日志条数: {total_logs}")
    
    if total_logs > 0:
        # 按操作类型统计
        print("\n按操作类型统计:")
        operation_stats = LogRecord.objects.values('operation').annotate(count=Count('id')).order_by('-count')
        for stat in operation_stats[:10]:  # 显示前10种操作
            print(f"  {stat['operation']}: {stat['count']} 条")
        
        # 最近的几条日志
        print("\n最近的5条日志:")
        recent_logs = LogRecord.objects.order_by('-operation_time')[:5]
        for log in recent_logs:
            operator = log.operator.username if log.operator else '系统'
            print(f"  [{log.operation_time.strftime('%Y-%m-%d %H:%M:%S')}] {operator} - {log.operation}")
    
    print()

if __name__ == "__main__":
    from django.db.models import Count
    
    # 显示统计信息
    show_log_statistics()
    
    # 提供清理选项
    action = input("请选择操作:\n1. 清理所有测试日志\n2. 退出\n请输入选择 (1/2): ")
    
    if action == '1':
        clear_test_logs()
    else:
        print("已退出")