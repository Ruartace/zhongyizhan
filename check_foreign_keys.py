#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
检查数据库中的外键约束情况
"""

import os
import sys

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 设置Django环境变量
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "zhongyizhan.settings")

# 导入Django
import django
django.setup()

# 导入数据库连接
from django.db import connection

def check_foreign_keys():
    """检查数据库中的外键约束"""
    print("===== 检查数据库外键约束 =====")
    
    # 要检查的表 - 包含所有报名相关表
    tables_to_check = [
        # 报名表
        'submissions_vocal',
        'submissions_film', 
        'submissions_craft',
        'submissions_calligraphy',
        'submissions_painting',
        'submissions_workshop',
        'submissions_achievement',
        'submissions_instrumental',
        'submissions_dance',
        'submissions_drama',
        'submissions_recitation',
        # 关联的配置表
        'achievement_categories',
        'vocal_performance_forms',
        'group_categories',
        'calligraphy_types',
        'artwork_types',
        'workshop_categories',
        'instrumental_performance_types',
        'dance_performance_types',
        'drama_performance_types',
        'recitation_performance_types',
        'film_work_types',
        'craft_work_types',
        'craft_work_categories'
    ]
    
    with connection.cursor() as cursor:
        # 1. 检查表是否存在
        print("\n1. 检查表是否存在:")
        for table in tables_to_check:
            cursor.execute(f"SHOW TABLES LIKE '{table}'")
            result = cursor.fetchone()
            if result:
                print(f"✅ 表 {table} 存在")
            else:
                print(f"❌ 表 {table} 不存在")
        
        # 2. 检查表结构和外键约束
        print("\n2. 检查表结构和外键约束:")
        for table in tables_to_check:
            print(f"\n----- 表 {table} 的结构和外键 -----")
            # 获取表结构
            cursor.execute(f"SHOW COLUMNS FROM {table}")
            columns = cursor.fetchall()
            print("\n列信息:")
            print("列名, 类型, 是否为空, 键, 默认值, 额外信息")
            for col in columns:
                print(", ".join(str(c) for c in col))
            
            # 获取外键约束
            cursor.execute(f"""
                SELECT 
                    COLUMN_NAME, 
                    CONSTRAINT_NAME, 
                    REFERENCED_TABLE_NAME, 
                    REFERENCED_COLUMN_NAME
                FROM
                    INFORMATION_SCHEMA.KEY_COLUMN_USAGE
                WHERE
                    TABLE_NAME = '{table}'
                    AND REFERENCED_TABLE_NAME IS NOT NULL
            """)
            foreign_keys = cursor.fetchall()
            
            if foreign_keys:
                print("\n外键约束:")
                print("列名, 约束名, 引用表名, 引用列名")
                for fk in foreign_keys:
                    print(", ".join(str(k) for k in fk))
            else:
                print("\n❌ 没有找到外键约束")
    
    # 3. 检查vocal_performance_forms表中的数据
    print("\n3. 检查vocal_performance_forms表中的数据:")
    with connection.cursor() as cursor:
        try:
            cursor.execute("SELECT * FROM vocal_performance_forms")
            rows = cursor.fetchall()
            if rows:
                print(f"✅ 找到 {len(rows)} 条记录:")
                # 获取列名
                cursor.execute("SHOW COLUMNS FROM vocal_performance_forms")
                columns = [col[0] for col in cursor.fetchall()]
                print(", ".join(columns))
                for row in rows:
                    print(", ".join(str(r) for r in row))
            else:
                print("❌ 表中没有数据")
        except Exception as e:
            print(f"❌ 查询数据时出错: {e}")

if __name__ == "__main__":
    check_foreign_keys()
    print("\n===== 检查完成 =====")