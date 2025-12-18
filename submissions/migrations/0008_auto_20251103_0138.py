# submissions/migrations/0008_add_workshop_comments.py
from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('submissions', '0007_participantstudent_participantteacher_submissionworkshop_workshopcategory'),
    ]

    operations = [
        # workshop_categories 表注释
        migrations.RunSQL(
            sql="ALTER TABLE workshop_categories COMMENT = '工作坊类别配置';",
            reverse_sql="ALTER TABLE workshop_categories COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE workshop_categories
                MODIFY COLUMN code VARCHAR(20) COMMENT '编码',
                MODIFY COLUMN name VARCHAR(50) COMMENT '名称',
                MODIFY COLUMN is_active TINYINT(1) COMMENT '是否启用';
            """,
            reverse_sql="""
            ALTER TABLE workshop_categories
                MODIFY COLUMN code VARCHAR(20),
                MODIFY COLUMN name VARCHAR(50),
                MODIFY COLUMN is_active TINYINT(1);
            """
        ),

        # submissions_workshop 表注释
        migrations.RunSQL(
            sql="ALTER TABLE submissions_workshop COMMENT = '艺术实践工作坊报名';",
            reverse_sql="ALTER TABLE submissions_workshop COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE submissions_workshop
                MODIFY COLUMN user_id BIGINT COMMENT '用户',
                MODIFY COLUMN project_name VARCHAR(200) COMMENT '项目名称',
                MODIFY COLUMN contact_name VARCHAR(100) COMMENT '联系人姓名',
                MODIFY COLUMN contact_phone VARCHAR(20) COMMENT '联系人电话',
                MODIFY COLUMN contact_position VARCHAR(100) COMMENT '联系人职务',
                MODIFY COLUMN contact_address LONGTEXT COMMENT '联系地址',
                MODIFY COLUMN contact_unit VARCHAR(200) COMMENT '联系人单位',
                MODIFY COLUMN email VARCHAR(200) COMMENT '电子邮箱',
                MODIFY COLUMN category_id BIGINT COMMENT '类别',
                MODIFY COLUMN project_intro LONGTEXT COMMENT '工作坊项目简介',
                MODIFY COLUMN design_idea LONGTEXT COMMENT '设计思路和特色描述',
                MODIFY COLUMN exhibition_plan LONGTEXT COMMENT '展区设计方案',
                MODIFY COLUMN video_file VARCHAR(100) COMMENT '上传工作坊视频',
                MODIFY COLUMN has_design_image TINYINT(1) COMMENT '本方案是否附设计图',
                MODIFY COLUMN design_image_sent TINYINT(1) COMMENT '设计图已发送',
                MODIFY COLUMN status VARCHAR(20) COMMENT '状态',
                MODIFY COLUMN rejection_reason LONGTEXT COMMENT '驳回理由',
                MODIFY COLUMN has_read_terms TINYINT(1) COMMENT '已阅读须知',
                MODIFY COLUMN created_at DATETIME(6) COMMENT '创建时间',
                MODIFY COLUMN updated_at DATETIME(6) COMMENT '更新时间';
            """,
            reverse_sql="""
            ALTER TABLE submissions_workshop
                MODIFY COLUMN user_id BIGINT,
                MODIFY COLUMN project_name VARCHAR(200),
                MODIFY COLUMN contact_name VARCHAR(100),
                MODIFY COLUMN contact_phone VARCHAR(20),
                MODIFY COLUMN contact_position VARCHAR(100),
                MODIFY COLUMN contact_address LONGTEXT,
                MODIFY COLUMN contact_unit VARCHAR(200),
                MODIFY COLUMN email VARCHAR(200),
                MODIFY COLUMN category_id BIGINT,
                MODIFY COLUMN project_intro LONGTEXT,
                MODIFY COLUMN design_idea LONGTEXT,
                MODIFY COLUMN exhibition_plan LONGTEXT,
                MODIFY COLUMN video_file VARCHAR(100),
                MODIFY COLUMN has_design_image TINYINT(1),
                MODIFY COLUMN design_image_sent TINYINT(1),
                MODIFY COLUMN status VARCHAR(20),
                MODIFY COLUMN rejection_reason LONGTEXT,
                MODIFY COLUMN has_read_terms TINYINT(1),
                MODIFY COLUMN created_at DATETIME(6),
                MODIFY COLUMN updated_at DATETIME(6);
            """
        ),

        # participants_teacher 表注释
        migrations.RunSQL(
            sql="ALTER TABLE participants_teacher COMMENT = '带队教师';",
            reverse_sql="ALTER TABLE participants_teacher COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE participants_teacher
                MODIFY COLUMN submission_id BIGINT COMMENT '申报',
                MODIFY COLUMN name VARCHAR(100) COMMENT '姓名',
                MODIFY COLUMN id_card VARCHAR(20) COMMENT '身份证号',
                MODIFY COLUMN ethnicity VARCHAR(50) COMMENT '民族',
                MODIFY COLUMN age INT COMMENT '年龄',
                MODIFY COLUMN gender VARCHAR(10) COMMENT '性别',
                MODIFY COLUMN school VARCHAR(200) COMMENT '学校',
                MODIFY COLUMN contact VARCHAR(100) COMMENT '联系方式',
                MODIFY COLUMN batch VARCHAR(10) COMMENT '批次';
            """,
            reverse_sql="""
            ALTER TABLE participants_teacher
                MODIFY COLUMN submission_id BIGINT,
                MODIFY COLUMN name VARCHAR(100),
                MODIFY COLUMN id_card VARCHAR(20),
                MODIFY COLUMN ethnicity VARCHAR(50),
                MODIFY COLUMN age INT,
                MODIFY COLUMN gender VARCHAR(10),
                MODIFY COLUMN school VARCHAR(200),
                MODIFY COLUMN contact VARCHAR(100),
                MODIFY COLUMN batch VARCHAR(10);
            """
        ),

        # participants_student 表注释
        migrations.RunSQL(
            sql="ALTER TABLE participants_student COMMENT = '学生';",
            reverse_sql="ALTER TABLE participants_student COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE participants_student
                MODIFY COLUMN submission_id BIGINT COMMENT '申报',
                MODIFY COLUMN name VARCHAR(100) COMMENT '姓名',
                MODIFY COLUMN id_card VARCHAR(20) COMMENT '身份证号',
                MODIFY COLUMN ethnicity VARCHAR(50) COMMENT '民族',
                MODIFY COLUMN age INT COMMENT '年龄',
                MODIFY COLUMN gender VARCHAR(10) COMMENT '性别',
                MODIFY COLUMN school VARCHAR(200) COMMENT '学校',
                MODIFY COLUMN grade VARCHAR(20) COMMENT '年级',
                MODIFY COLUMN student_id VARCHAR(20) COMMENT '学籍号',
                MODIFY COLUMN contact VARCHAR(100) COMMENT '联系方式',
                MODIFY COLUMN batch VARCHAR(10) COMMENT '批次';
            """,
            reverse_sql="""
            ALTER TABLE participants_student
                MODIFY COLUMN submission_id BIGINT,
                MODIFY COLUMN name VARCHAR(100),
                MODIFY COLUMN id_card VARCHAR(20),
                MODIFY COLUMN ethnicity VARCHAR(50),
                MODIFY COLUMN age INT,
                MODIFY COLUMN gender VARCHAR(10),
                MODIFY COLUMN school VARCHAR(200),
                MODIFY COLUMN grade VARCHAR(20),
                MODIFY COLUMN student_id VARCHAR(20),
                MODIFY COLUMN contact VARCHAR(100),
                MODIFY COLUMN batch VARCHAR(10);
            """
        ),
    ]