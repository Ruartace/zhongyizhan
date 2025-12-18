from django.db import connection

# 检查配置表是否存在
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

with connection.cursor() as cursor:
    for table in config_tables:
        cursor.execute(f"SHOW TABLES LIKE '{table}';")
        result = cursor.fetchall()
        print(f"{table}: {'存在' if result else '不存在'}")