import os
import sys
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zhongyizhan.settings')
django.setup()

from django.db import connection

# 检查表结构 (MySQL语法)
with connection.cursor() as cursor:
    # 查询表结构
    cursor.execute("SHOW COLUMNS FROM group_categories;")
    columns = cursor.fetchall()
    
    print("Group Categories表结构:")
    for column in columns:
        print(f"字段名: {column[0]}, 类型: {column[1]}, 是否为空: {column[2]}, 默认值: {column[3]}")

    # 检查是否有数据
    cursor.execute("SELECT COUNT(*) FROM group_categories;")
    count = cursor.fetchone()[0]
    print(f"\n表中记录数: {count}")
    
    # 也尝试直接查询数据看看
    try:
        cursor.execute("SELECT * FROM group_categories LIMIT 5;")
        data = cursor.fetchall()
        print(f"\n前5条记录: {data}")
    except Exception as e:
        print(f"\n查询数据时出错: {e}")