import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zhongyizhan.settings')
django.setup()

# 使用Django的数据库连接
from django.db import connection

# 查询submissions_vocal表结构
with connection.cursor() as cursor:
    cursor.execute('DESCRIBE submissions_vocal')
    table_structure = cursor.fetchall()
    
    print('Submissions_vocal表结构:')
    print('字段名\t类型\t是否为空\t键\t默认值\t额外信息')
    print('-' * 60)
    for row in table_structure:
        print('\t'.join(str(field) if field else 'None' for field in row))
    
    # 也检查competition_configs中的相关表
    print('\n\n相关配置表检查:')
    
    # 检查VocalPerformanceForm表
    cursor.execute('SHOW TABLES LIKE "%performance%"')
    performance_tables = cursor.fetchall()
    print('\nPerformance相关表:')
    for table in performance_tables:
        print(table[0])
    
    # 检查GroupCategory表
    cursor.execute('SHOW TABLES LIKE "%group%"')
    group_tables = cursor.fetchall()
    print('\nGroup相关表:')
    for table in group_tables:
        print(table[0])