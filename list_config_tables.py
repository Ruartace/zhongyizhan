import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zhongyizhan.settings')
django.setup()

from django.db import connection

# 所有应该存在的配置表
config_tables = [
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

# 检查每个表是否存在
print('配置表存在情况检查:')
print('-' * 50)
missing_tables = []

with connection.cursor() as cursor:
    for table in config_tables:
        cursor.execute(f"SHOW TABLES LIKE '{table}';")
        exists = cursor.fetchall()
        if exists:
            print(f"✓ {table} - 存在")
        else:
            print(f"✗ {table} - 不存在")
            missing_tables.append(table)

print('-' * 50)
if missing_tables:
    print(f"缺失的表 ({len(missing_tables)}个): {', '.join(missing_tables)}")
else:
    print("所有配置表都存在")