import os
import sys
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zhongyizhan.settings')
django.setup()

from django.db import connection

# 直接使用SQL来修复表结构
with connection.cursor() as cursor:
    print("检查并修复group_categories表结构...")
    
    # 需要添加的字段列表
    fields_to_add = [
        {'name': 'order', 'type': 'INT', 'default': 0, 'comment': '排序'},
        {'name': 'created_at', 'type': 'DATETIME', 'default': 'CURRENT_TIMESTAMP', 'comment': '创建时间'},
        {'name': 'updated_at', 'type': 'DATETIME', 'default': 'CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP', 'comment': '更新时间'}
    ]
    
    for field in fields_to_add:
        # 检查字段是否存在
        cursor.execute(f"SHOW COLUMNS FROM group_categories LIKE '{field['name']}';")
        result = cursor.fetchone()
        
        if result is None:
            print(f"{field['name']}字段不存在，正在添加...")
            try:
                sql = f"ALTER TABLE group_categories ADD COLUMN `{field['name']}` {field['type']} DEFAULT {field['default']} COMMENT '{field['comment']}';"
                cursor.execute(sql)
                print(f"✓ {field['name']}字段添加成功!")
            except Exception as e:
                print(f"✗ 添加{field['name']}字段失败: {e}")
        else:
            print(f"✓ {field['name']}字段已存在，无需添加")
    
    # 再次检查表结构确认
    print("\n更新后的表结构:")
    cursor.execute("SHOW COLUMNS FROM group_categories;")
    columns = cursor.fetchall()
    for column in columns:
        print(f"字段名: {column[0]}, 类型: {column[1]}, 是否为空: {column[2]}, 默认值: {column[3]}")
    
    print("\n表修复完成！")