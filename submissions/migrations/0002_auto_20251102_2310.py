# submissions/migrations/000X_add_db_comments.py
from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('submissions', '0001_initial'),  # ← 请替换为你的上一个迁移文件名
    ]

    operations = [
        # --- submissions_vocal 表注释 ---
        migrations.RunSQL(
            sql="ALTER TABLE submissions_vocal COMMENT = '声乐作品报名';",
            reverse_sql="ALTER TABLE submissions_vocal COMMENT = '';"
        ),

        # --- submissions_vocal 字段注释 ---
        migrations.RunSQL(
            sql="""
            ALTER TABLE submissions_vocal
                MODIFY COLUMN id BIGINT COMMENT 'ID',
                MODIFY COLUMN performance_form VARCHAR(50) COMMENT '表演形式',
                MODIFY COLUMN `group` VARCHAR(50) COMMENT '组别',
                MODIFY COLUMN title VARCHAR(200) COMMENT '作品标题',
                MODIFY COLUMN description LONGTEXT COMMENT '作品描述',
                MODIFY COLUMN duration_minutes INT COMMENT '作品时长（分）',
                MODIFY COLUMN duration_seconds INT COMMENT '作品时长（秒）',
                MODIFY COLUMN contact_name VARCHAR(100) COMMENT '联系人姓名',
                MODIFY COLUMN contact_phone VARCHAR(20) COMMENT '联系人电话',
                MODIFY COLUMN contact_address LONGTEXT COMMENT '联系地址',
                MODIFY COLUMN performer_count INT COMMENT '表演人数',
                MODIFY COLUMN video_file VARCHAR(100) COMMENT '作品视频',
                MODIFY COLUMN score_file VARCHAR(100) COMMENT '合唱谱',
                MODIFY COLUMN status VARCHAR(20) COMMENT '状态',
                MODIFY COLUMN rejection_reason LONGTEXT COMMENT '驳回理由',
                MODIFY COLUMN has_read_terms TINYINT(1) COMMENT '已阅读须知',
                MODIFY COLUMN created_at DATETIME(6) COMMENT '创建时间',
                MODIFY COLUMN updated_at DATETIME(6) COMMENT '更新时间',
                MODIFY COLUMN user_id BIGINT COMMENT '用户';
            """,
            reverse_sql="""
            ALTER TABLE submissions_vocal
                MODIFY COLUMN id BIGINT,
                MODIFY COLUMN performance_form VARCHAR(50),
                MODIFY COLUMN `group` VARCHAR(50),
                MODIFY COLUMN title VARCHAR(200),
                MODIFY COLUMN description LONGTEXT,
                MODIFY COLUMN duration_minutes INT,
                MODIFY COLUMN duration_seconds INT,
                MODIFY COLUMN contact_name VARCHAR(100),
                MODIFY COLUMN contact_phone VARCHAR(20),
                MODIFY COLUMN contact_address LONGTEXT,
                MODIFY COLUMN performer_count INT,
                MODIFY COLUMN video_file VARCHAR(100),
                MODIFY COLUMN score_file VARCHAR(100),
                MODIFY COLUMN status VARCHAR(20),
                MODIFY COLUMN rejection_reason LONGTEXT,
                MODIFY COLUMN has_read_terms TINYINT(1),
                MODIFY COLUMN created_at DATETIME(6),
                MODIFY COLUMN updated_at DATETIME(6),
                MODIFY COLUMN user_id BIGINT;
            """
        ),

        # --- participants_vocal 表注释 ---
        migrations.RunSQL(
            sql="ALTER TABLE participants_vocal COMMENT = '声乐参赛人员';",
            reverse_sql="ALTER TABLE participants_vocal COMMENT = '';"
        ),

        # --- participants_vocal 字段注释 ---
        migrations.RunSQL(
            sql="""
            ALTER TABLE participants_vocal
                MODIFY COLUMN id BIGINT COMMENT 'ID',
                MODIFY COLUMN role VARCHAR(20) COMMENT '角色',
                MODIFY COLUMN name VARCHAR(100) COMMENT '姓名',
                MODIFY COLUMN id_card VARCHAR(20) COMMENT '身份证号',
                MODIFY COLUMN ethnicity VARCHAR(50) COMMENT '民族',
                MODIFY COLUMN age INT COMMENT '年龄',
                MODIFY COLUMN gender VARCHAR(10) COMMENT '性别',
                MODIFY COLUMN grade VARCHAR(20) COMMENT '年级',
                MODIFY COLUMN student_id VARCHAR(20) COMMENT '学籍号',
                MODIFY COLUMN contact VARCHAR(100) COMMENT '联系方式',
                MODIFY COLUMN submission_id BIGINT COMMENT '申报';
            """,
            reverse_sql="""
            ALTER TABLE participants_vocal
                MODIFY COLUMN id BIGINT,
                MODIFY COLUMN role VARCHAR(20),
                MODIFY COLUMN name VARCHAR(100),
                MODIFY COLUMN id_card VARCHAR(20),
                MODIFY COLUMN ethnicity VARCHAR(50),
                MODIFY COLUMN age INT,
                MODIFY COLUMN gender VARCHAR(10),
                MODIFY COLUMN grade VARCHAR(20),
                MODIFY COLUMN student_id VARCHAR(20),
                MODIFY COLUMN contact VARCHAR(100),
                MODIFY COLUMN submission_id BIGINT;
            """
        ),
    ]