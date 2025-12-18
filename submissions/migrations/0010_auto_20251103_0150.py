# submissions/migrations/0010_add_achievement_comments.py
from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('submissions', '0009_achievementcategory_submissionachievement'),
    ]

    operations = [
        # achievement_categories 表注释
        migrations.RunSQL(
            sql="ALTER TABLE achievement_categories COMMENT = '优秀成果类别配置';",
            reverse_sql="ALTER TABLE achievement_categories COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE achievement_categories
                MODIFY COLUMN code VARCHAR(20) COMMENT '编码',
                MODIFY COLUMN name VARCHAR(50) COMMENT '名称',
                MODIFY COLUMN is_active TINYINT(1) COMMENT '是否启用';
            """,
            reverse_sql="""
            ALTER TABLE achievement_categories
                MODIFY COLUMN code VARCHAR(20),
                MODIFY COLUMN name VARCHAR(50),
                MODIFY COLUMN is_active TINYINT(1);
            """
        ),

        # submissions_achievement 表注释
        migrations.RunSQL(
            sql="ALTER TABLE submissions_achievement COMMENT = '中小学美育改革创新优秀成果';",
            reverse_sql="ALTER TABLE submissions_achievement COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE submissions_achievement
                MODIFY COLUMN user_id BIGINT COMMENT '用户',
                MODIFY COLUMN title VARCHAR(200) COMMENT '优秀成果名称',
                MODIFY COLUMN authors VARCHAR(200) COMMENT '作者姓名',
                MODIFY COLUMN responsible_position VARCHAR(100) COMMENT '负责人职称',
                MODIFY COLUMN email VARCHAR(200) COMMENT '电子邮箱',
                MODIFY COLUMN achievement_code VARCHAR(50) COMMENT '优秀成果代码',
                MODIFY COLUMN description LONGTEXT COMMENT '优秀成果简介',
                MODIFY COLUMN submit_unit VARCHAR(200) COMMENT '报送单位',
                MODIFY COLUMN responsible_unit VARCHAR(200) COMMENT '负责人单位',
                MODIFY COLUMN responsible_phone VARCHAR(20) COMMENT '负责人电话',
                MODIFY COLUMN category_id BIGINT COMMENT '类别（选题方向）',
                MODIFY COLUMN material_file VARCHAR(100) COMMENT '材料上传',
                MODIFY COLUMN status VARCHAR(20) COMMENT '状态',
                MODIFY COLUMN rejection_reason LONGTEXT COMMENT '驳回理由',
                MODIFY COLUMN has_read_terms TINYINT(1) COMMENT '已阅读须知',
                MODIFY COLUMN created_at DATETIME(6) COMMENT '创建时间',
                MODIFY COLUMN updated_at DATETIME(6) COMMENT '更新时间';
            """,
            reverse_sql="""
            ALTER TABLE submissions_achievement
                MODIFY COLUMN user_id BIGINT,
                MODIFY COLUMN title VARCHAR(200),
                MODIFY COLUMN authors VARCHAR(200),
                MODIFY COLUMN responsible_position VARCHAR(100),
                MODIFY COLUMN email VARCHAR(200),
                MODIFY COLUMN achievement_code VARCHAR(50),
                MODIFY COLUMN description LONGTEXT,
                MODIFY COLUMN submit_unit VARCHAR(200),
                MODIFY COLUMN responsible_unit VARCHAR(200),
                MODIFY COLUMN responsible_phone VARCHAR(20),
                MODIFY COLUMN category_id BIGINT,
                MODIFY COLUMN material_file VARCHAR(100),
                MODIFY COLUMN status VARCHAR(20),
                MODIFY COLUMN rejection_reason LONGTEXT,
                MODIFY COLUMN has_read_terms TINYINT(1),
                MODIFY COLUMN created_at DATETIME(6),
                MODIFY COLUMN updated_at DATETIME(6);
            """
        ),
    ]