# submissions/migrations/0018_add_recitation_comments.py
from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('submissions',
         '0017_participantstudentrecitation_participantteacherrecitation_recitationperformancetype_submissionrecita'),
    ]

    operations = [
        # recitation_performance_types 表注释
        migrations.RunSQL(
            sql="ALTER TABLE recitation_performance_types COMMENT = '朗诵表演形式配置';",
            reverse_sql="ALTER TABLE recitation_performance_types COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE recitation_performance_types
                MODIFY COLUMN code VARCHAR(20) COMMENT '编码',
                MODIFY COLUMN name VARCHAR(50) COMMENT '名称',
                MODIFY COLUMN is_active TINYINT(1) COMMENT '是否启用';
            """,
            reverse_sql="""
            ALTER TABLE recitation_performance_types
                MODIFY COLUMN code VARCHAR(20),
                MODIFY COLUMN name VARCHAR(50),
                MODIFY COLUMN is_active TINYINT(1);
            """
        ),

        # submissions_recitation 表注释
        migrations.RunSQL(
            sql="ALTER TABLE submissions_recitation COMMENT = '朗诵作品报名';",
            reverse_sql="ALTER TABLE submissions_recitation COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE submissions_recitation
                MODIFY COLUMN user_id BIGINT COMMENT '用户',
                MODIFY COLUMN performance_form_id BIGINT COMMENT '表演形式',
                MODIFY COLUMN title VARCHAR(200) COMMENT '作品名称',
                MODIFY COLUMN contact_name VARCHAR(100) COMMENT '联系人姓名',
                MODIFY COLUMN contact_address LONGTEXT COMMENT '联系地址',
                MODIFY COLUMN duration_minutes INT COMMENT '作品时长（分）',
                MODIFY COLUMN duration_seconds INT COMMENT '作品时长（秒）',
                MODIFY COLUMN performer_count INT COMMENT '表演人数',
                MODIFY COLUMN contact_phone VARCHAR(20) COMMENT '联系人电话',
                MODIFY COLUMN group_id BIGINT COMMENT '组别',
                MODIFY COLUMN is_original TINYINT(1) COMMENT '是否为本届展演原创',
                MODIFY COLUMN description LONGTEXT COMMENT '作品描述',
                MODIFY COLUMN video_file VARCHAR(100) COMMENT '上传作品',
                MODIFY COLUMN recitation_text_file VARCHAR(100) COMMENT '上传朗诵文稿',
                MODIFY COLUMN status VARCHAR(20) COMMENT '状态',
                MODIFY COLUMN rejection_reason LONGTEXT COMMENT '驳回理由',
                MODIFY COLUMN has_read_terms TINYINT(1) COMMENT '已阅读须知',
                MODIFY COLUMN created_at DATETIME(6) COMMENT '创建时间',
                MODIFY COLUMN updated_at DATETIME(6) COMMENT '更新时间';
            """,
            reverse_sql="""
            ALTER TABLE submissions_recitation
                MODIFY COLUMN user_id BIGINT,
                MODIFY COLUMN performance_form_id BIGINT,
                MODIFY COLUMN title VARCHAR(200),
                MODIFY COLUMN contact_name VARCHAR(100),
                MODIFY COLUMN contact_address LONGTEXT,
                MODIFY COLUMN duration_minutes INT,
                MODIFY COLUMN duration_seconds INT,
                MODIFY COLUMN performer_count INT,
                MODIFY COLUMN contact_phone VARCHAR(20),
                MODIFY COLUMN group_id BIGINT,
                MODIFY COLUMN is_original TINYINT(1),
                MODIFY COLUMN description LONGTEXT,
                MODIFY COLUMN video_file VARCHAR(100),
                MODIFY COLUMN recitation_text_file VARCHAR(100),
                MODIFY COLUMN status VARCHAR(20),
                MODIFY COLUMN rejection_reason LONGTEXT,
                MODIFY COLUMN has_read_terms TINYINT(1),
                MODIFY COLUMN created_at DATETIME(6),
                MODIFY COLUMN updated_at DATETIME(6);
            """
        ),

        # participants_teacher_recitation 表注释
        migrations.RunSQL(
            sql="ALTER TABLE participants_teacher_recitation COMMENT = '指导教师/老师伴奏（朗诵）';",
            reverse_sql="ALTER TABLE participants_teacher_recitation COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE participants_teacher_recitation
                MODIFY COLUMN submission_id BIGINT COMMENT '申报',
                MODIFY COLUMN role VARCHAR(20) COMMENT '角色',
                MODIFY COLUMN name VARCHAR(100) COMMENT '姓名',
                MODIFY COLUMN id_card VARCHAR(20) COMMENT '身份证号',
                MODIFY COLUMN ethnicity VARCHAR(50) COMMENT '民族',
                MODIFY COLUMN age INT COMMENT '年龄',
                MODIFY COLUMN gender VARCHAR(10) COMMENT '性别',
                MODIFY COLUMN school VARCHAR(200) COMMENT '学校',
                MODIFY COLUMN contact VARCHAR(100) COMMENT '联系方式';
            """,
            reverse_sql="""
            ALTER TABLE participants_teacher_recitation
                MODIFY COLUMN submission_id BIGINT,
                MODIFY COLUMN role VARCHAR(20),
                MODIFY COLUMN name VARCHAR(100),
                MODIFY COLUMN id_card VARCHAR(20),
                MODIFY COLUMN ethnicity VARCHAR(50),
                MODIFY COLUMN age INT,
                MODIFY COLUMN gender VARCHAR(10),
                MODIFY COLUMN school VARCHAR(200),
                MODIFY COLUMN contact VARCHAR(100);
            """
        ),

        # participants_student_recitation 表注释
        migrations.RunSQL(
            sql="ALTER TABLE participants_student_recitation COMMENT = '参展学生/学生伴奏（朗诵）';",
            reverse_sql="ALTER TABLE participants_student_recitation COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE participants_student_recitation
                MODIFY COLUMN submission_id BIGINT COMMENT '申报',
                MODIFY COLUMN role VARCHAR(20) COMMENT '角色',
                MODIFY COLUMN name VARCHAR(100) COMMENT '姓名',
                MODIFY COLUMN id_card VARCHAR(20) COMMENT '身份证号',
                MODIFY COLUMN ethnicity VARCHAR(50) COMMENT '民族',
                MODIFY COLUMN age INT COMMENT '年龄',
                MODIFY COLUMN gender VARCHAR(10) COMMENT '性别',
                MODIFY COLUMN grade VARCHAR(20) COMMENT '年级',
                MODIFY COLUMN student_id VARCHAR(20) COMMENT '学籍号',
                MODIFY COLUMN contact VARCHAR(100) COMMENT '联系方式',
                MODIFY COLUMN school VARCHAR(200) COMMENT '学校';
            """,
            reverse_sql="""
            ALTER TABLE participants_student_recitation
                MODIFY COLUMN submission_id BIGINT,
                MODIFY COLUMN role VARCHAR(20),
                MODIFY COLUMN name VARCHAR(100),
                MODIFY COLUMN id_card VARCHAR(20),
                MODIFY COLUMN ethnicity VARCHAR(50),
                MODIFY COLUMN age INT,
                MODIFY COLUMN gender VARCHAR(10),
                MODIFY COLUMN grade VARCHAR(20),
                MODIFY COLUMN student_id VARCHAR(20),
                MODIFY COLUMN contact VARCHAR(100),
                MODIFY COLUMN school VARCHAR(200);
            """
        ),
    ]