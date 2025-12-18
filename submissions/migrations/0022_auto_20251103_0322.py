# submissions/migrations/0022_add_craft_comments.py
from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('submissions', '0021_craftworkcategory_craftworktype_participantauthorcraft_submissioncraft'),
    ]

    operations = [
        # craft_work_types 表注释
        migrations.RunSQL(
            sql="ALTER TABLE craft_work_types COMMENT = '手工艺作品形式配置';",
            reverse_sql="ALTER TABLE craft_work_types COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE craft_work_types
                MODIFY COLUMN code VARCHAR(20) COMMENT '编码',
                MODIFY COLUMN name VARCHAR(50) COMMENT '名称',
                MODIFY COLUMN is_active TINYINT(1) COMMENT '是否启用';
            """,
            reverse_sql="""
            ALTER TABLE craft_work_types
                MODIFY COLUMN code VARCHAR(20),
                MODIFY COLUMN name VARCHAR(50),
                MODIFY COLUMN is_active TINYINT(1);
            """
        ),

        # craft_work_categories 表注释
        migrations.RunSQL(
            sql="ALTER TABLE craft_work_categories COMMENT = '手工艺作品类型配置';",
            reverse_sql="ALTER TABLE craft_work_categories COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE craft_work_categories
                MODIFY COLUMN code VARCHAR(20) COMMENT '编码',
                MODIFY COLUMN name VARCHAR(50) COMMENT '名称',
                MODIFY COLUMN is_active TINYINT(1) COMMENT '是否启用';
            """,
            reverse_sql="""
            ALTER TABLE craft_work_categories
                MODIFY COLUMN code VARCHAR(20),
                MODIFY COLUMN name VARCHAR(50),
                MODIFY COLUMN is_active TINYINT(1);
            """
        ),

        # submissions_craft 表注释
        migrations.RunSQL(
            sql="ALTER TABLE submissions_craft COMMENT = '手工艺制作报名';",
            reverse_sql="ALTER TABLE submissions_craft COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE submissions_craft
                MODIFY COLUMN user_id BIGINT COMMENT '用户',
                MODIFY COLUMN title VARCHAR(200) COMMENT '作品名称',
                MODIFY COLUMN contact_name VARCHAR(100) COMMENT '联系人姓名',
                MODIFY COLUMN contact_address LONGTEXT COMMENT '联系地址',
                MODIFY COLUMN work_type_id BIGINT COMMENT '作品形式',
                MODIFY COLUMN work_category_id BIGINT COMMENT '作品类型',
                MODIFY COLUMN group_id BIGINT COMMENT '组别',
                MODIFY COLUMN artwork_file VARCHAR(100) COMMENT '上传作品',
                MODIFY COLUMN creation_time DATE COMMENT '创作时间',
                MODIFY COLUMN width_cm INT COMMENT '作品宽度(cm)',
                MODIFY COLUMN height_cm INT COMMENT '作品长度(cm)',
                MODIFY COLUMN instructor_name VARCHAR(100) COMMENT '指导教师',
                MODIFY COLUMN contact_phone VARCHAR(20) COMMENT '联系人电话',
                MODIFY COLUMN description LONGTEXT COMMENT '创作说明（包括作品主题和创作过程）',
                MODIFY COLUMN status VARCHAR(20) COMMENT '状态',
                MODIFY COLUMN rejection_reason LONGTEXT COMMENT '驳回理由',
                MODIFY COLUMN has_read_terms TINYINT(1) COMMENT '已阅读须知',
                MODIFY COLUMN created_at DATETIME(6) COMMENT '创建时间',
                MODIFY COLUMN updated_at DATETIME(6) COMMENT '更新时间';
            """,
            reverse_sql="""
            ALTER TABLE submissions_craft
                MODIFY COLUMN user_id BIGINT,
                MODIFY COLUMN title VARCHAR(200),
                MODIFY COLUMN contact_name VARCHAR(100),
                MODIFY COLUMN contact_address LONGTEXT,
                MODIFY COLUMN work_type_id BIGINT,
                MODIFY COLUMN work_category_id BIGINT,
                MODIFY COLUMN group_id BIGINT,
                MODIFY COLUMN artwork_file VARCHAR(100),
                MODIFY COLUMN creation_time DATE,
                MODIFY COLUMN width_cm INT,
                MODIFY COLUMN height_cm INT,
                MODIFY COLUMN instructor_name VARCHAR(100),
                MODIFY COLUMN contact_phone VARCHAR(20),
                MODIFY COLUMN description LONGTEXT,
                MODIFY COLUMN status VARCHAR(20),
                MODIFY COLUMN rejection_reason LONGTEXT,
                MODIFY COLUMN has_read_terms TINYINT(1),
                MODIFY COLUMN created_at DATETIME(6),
                MODIFY COLUMN updated_at DATETIME(6);
            """
        ),

        # participants_author_craft 表注释
        migrations.RunSQL(
            sql="ALTER TABLE participants_author_craft COMMENT = '手工艺制作作者';",
            reverse_sql="ALTER TABLE participants_author_craft COMMENT = '';"
        ),
        migrations.RunSQL(
            sql="""
            ALTER TABLE participants_author_craft
                MODIFY COLUMN submission_id BIGINT COMMENT '申报',
                MODIFY COLUMN name VARCHAR(100) COMMENT '作者姓名',
                MODIFY COLUMN id_card VARCHAR(20) COMMENT '身份证号',
                MODIFY COLUMN gender VARCHAR(10) COMMENT '性别',
                MODIFY COLUMN student_id VARCHAR(20) COMMENT '学籍号',
                MODIFY COLUMN contact VARCHAR(100) COMMENT '联系方式';
            """,
            reverse_sql="""
            ALTER TABLE participants_author_craft
                MODIFY COLUMN submission_id BIGINT,
                MODIFY COLUMN name VARCHAR(100),
                MODIFY COLUMN id_card VARCHAR(20),
                MODIFY COLUMN gender VARCHAR(10),
                MODIFY COLUMN student_id VARCHAR(20),
                MODIFY COLUMN contact VARCHAR(100);
            """
        ),
    ]