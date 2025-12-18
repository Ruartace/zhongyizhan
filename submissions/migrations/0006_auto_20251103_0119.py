# submissions/migrations/0006_add_painting_comments.py
from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('submissions', '0005_artworktype_participantpainting_submissionpainting'),
    ]

    operations = [
        # 为表添加注释
        migrations.RunSQL(
            "ALTER TABLE artwork_types COMMENT = '作品形式配置';",
            reverse_sql="ALTER TABLE artwork_types COMMENT = '';"
        ),
        migrations.RunSQL(
            "ALTER TABLE submissions_painting COMMENT = '绘画作品报名';",
            reverse_sql="ALTER TABLE submissions_painting COMMENT = '';"
        ),
        migrations.RunSQL(
            "ALTER TABLE participants_painting COMMENT = '绘画参赛人员';",
            reverse_sql="ALTER TABLE participants_painting COMMENT = '';"
        ),

        # 为字段添加注释（跳过 id 和外键的类型修改，只加 COMMENT）
        migrations.RunSQL(
            """
            ALTER TABLE artwork_types
                MODIFY code VARCHAR(20) COMMENT '编码',
                MODIFY name VARCHAR(50) COMMENT '名称',
                MODIFY is_active TINYINT(1) COMMENT '是否启用';
            """,
            reverse_sql="""
            ALTER TABLE artwork_types
                MODIFY code VARCHAR(20),
                MODIFY name VARCHAR(50),
                MODIFY is_active TINYINT(1);
            """
        ),
        migrations.RunSQL(
            """
            ALTER TABLE submissions_painting
                MODIFY title VARCHAR(200) COMMENT '作品名称',
                MODIFY contact_name VARCHAR(100) COMMENT '联系人姓名',
                MODIFY contact_phone VARCHAR(20) COMMENT '联系人电话',
                MODIFY contact_address LONGTEXT COMMENT '联系地址',
                MODIFY width_cm INT COMMENT '作品宽度(cm)',
                MODIFY height_cm INT COMMENT '作品长度(cm)',
                MODIFY creation_time DATE COMMENT '创作时间',
                MODIFY artwork_type_id BIGINT COMMENT '作品形式',
                MODIFY group_id BIGINT COMMENT '组别',
                MODIFY description LONGTEXT COMMENT '创作说明（包括作品主题和创作过程）',
                MODIFY artwork_file VARCHAR(100) COMMENT '上传作品',
                MODIFY instructor_name VARCHAR(100) COMMENT '指导教师',
                MODIFY status VARCHAR(20) COMMENT '状态',
                MODIFY rejection_reason LONGTEXT COMMENT '驳回理由',
                MODIFY has_read_terms TINYINT(1) COMMENT '已阅读须知',
                MODIFY created_at DATETIME(6) COMMENT '创建时间',
                MODIFY updated_at DATETIME(6) COMMENT '更新时间',
                MODIFY user_id BIGINT COMMENT '用户';
            """,
            reverse_sql="""
            ALTER TABLE submissions_painting
                MODIFY title VARCHAR(200),
                MODIFY contact_name VARCHAR(100),
                MODIFY contact_phone VARCHAR(20),
                MODIFY contact_address LONGTEXT,
                MODIFY width_cm INT,
                MODIFY height_cm INT,
                MODIFY creation_time DATE,
                MODIFY artwork_type_id BIGINT,
                MODIFY group_id BIGINT,
                MODIFY description LONGTEXT,
                MODIFY artwork_file VARCHAR(100),
                MODIFY instructor_name VARCHAR(100),
                MODIFY status VARCHAR(20),
                MODIFY rejection_reason LONGTEXT,
                MODIFY has_read_terms TINYINT(1),
                MODIFY created_at DATETIME(6),
                MODIFY updated_at DATETIME(6),
                MODIFY user_id BIGINT;
            """
        ),
        migrations.RunSQL(
            """
            ALTER TABLE participants_painting
                MODIFY name VARCHAR(100) COMMENT '作者姓名',
                MODIFY id_card VARCHAR(20) COMMENT '身份证号',
                MODIFY gender VARCHAR(10) COMMENT '性别',
                MODIFY student_id VARCHAR(20) COMMENT '学籍号',
                MODIFY contact VARCHAR(100) COMMENT '联系方式',
                MODIFY submission_id BIGINT COMMENT '申报';
            """,
            reverse_sql="""
            ALTER TABLE participants_painting
                MODIFY name VARCHAR(100),
                MODIFY id_card VARCHAR(20),
                MODIFY gender VARCHAR(10),
                MODIFY student_id VARCHAR(20),
                MODIFY contact VARCHAR(100),
                MODIFY submission_id BIGINT;
            """
        ),
    ]