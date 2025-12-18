import os
import sys
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zhongyizhan.settings')
django.setup()

from django.db import connection

def check_and_fix_constraints():
    """直接检查并修复所有外键约束"""
    with connection.cursor() as cursor:
        print("===== 开始检查和修复外键约束 =====")
        
        # 1. 确保vocal_performance_forms表存在
        print("\n1. 检查vocal_performance_forms表...")
        cursor.execute("SHOW TABLES LIKE 'vocal_performance_forms';")
        if not cursor.fetchall():
            print("  创建vocal_performance_forms表...")
            cursor.execute("""
                CREATE TABLE vocal_performance_forms (
                    id BIGINT AUTO_INCREMENT PRIMARY KEY,
                    code VARCHAR(20) NOT NULL UNIQUE,
                    name VARCHAR(50) NOT NULL,
                    is_active BOOLEAN DEFAULT TRUE,
                    `order` INT DEFAULT 0,
                    created_at DATETIME(6) NOT NULL,
                    updated_at DATETIME(6) NOT NULL
                );
            """)
            
            # 插入默认数据
            print("  插入默认数据...")
            cursor.execute("""
                INSERT INTO vocal_performance_forms (code, name, is_active, `order`, created_at, updated_at)
                VALUES 
                    ('solo', '独唱', 1, 1, NOW(), NOW()),
                    ('duet', '二重唱', 1, 2, NOW(), NOW()),
                    ('ensemble', '重唱/合唱', 1, 3, NOW(), NOW()),
                    ('other', '其他', 1, 99, NOW(), NOW());
            """)
        else:
            print("  vocal_performance_forms表已存在")
        
        # 2. 检查并修复submissions_vocal表的外键约束
        print("\n2. 检查submissions_vocal表的外键约束...")
        # 检查外键约束是否存在
        cursor.execute("""
            SELECT COUNT(*) FROM information_schema.KEY_COLUMN_USAGE 
            WHERE TABLE_NAME = 'submissions_vocal' 
            AND CONSTRAINT_NAME = 'fk_vocal_performance_form';
        """)
        if cursor.fetchone()[0] == 0:
            print("  创建vocal表的performance_form_id外键约束...")
            try:
                cursor.execute("""
                    ALTER TABLE submissions_vocal 
                    ADD CONSTRAINT fk_vocal_performance_form 
                    FOREIGN KEY (performance_form_id) 
                    REFERENCES vocal_performance_forms(id) 
                    ON DELETE SET NULL;
                """)
                print("  成功")
            except Exception as e:
                print(f"  失败: {e}")
        else:
            print("  fk_vocal_performance_form约束已存在")
        
        cursor.execute("""
            SELECT COUNT(*) FROM information_schema.KEY_COLUMN_USAGE 
            WHERE TABLE_NAME = 'submissions_vocal' 
            AND CONSTRAINT_NAME = 'fk_vocal_group';
        """)
        if cursor.fetchone()[0] == 0:
            print("  创建vocal表的group_id外键约束...")
            try:
                cursor.execute("""
                    ALTER TABLE submissions_vocal 
                    ADD CONSTRAINT fk_vocal_group 
                    FOREIGN KEY (group_id) 
                    REFERENCES group_categories(id) 
                    ON DELETE SET NULL;
                """)
                print("  成功")
            except Exception as e:
                print(f"  失败: {e}")
        else:
            print("  fk_vocal_group约束已存在")
        
        # 3. 检查并修复submissions_film表的外键约束
        print("\n3. 检查submissions_film表的外键约束...")
        cursor.execute("""
            SELECT COUNT(*) FROM information_schema.KEY_COLUMN_USAGE 
            WHERE TABLE_NAME = 'submissions_film' 
            AND CONSTRAINT_NAME = 'submissions_film_work_type_id_foreign';
        """)
        if cursor.fetchone()[0] == 0:
            print("  创建film表的外键约束...")
            try:
                cursor.execute("""
                    ALTER TABLE submissions_film 
                    ADD CONSTRAINT submissions_film_work_type_id_foreign 
                    FOREIGN KEY (work_type_id) 
                    REFERENCES film_work_types(id) 
                    ON DELETE SET NULL;
                """)
                print("  成功")
            except Exception as e:
                print(f"  失败: {e}")
        else:
            print("  submissions_film_work_type_id_foreign约束已存在")
        
        # 4. 检查并修复submissions_craft表的外键约束
        print("\n4. 检查submissions_craft表的外键约束...")
        cursor.execute("""
            SELECT COUNT(*) FROM information_schema.KEY_COLUMN_USAGE 
            WHERE TABLE_NAME = 'submissions_craft' 
            AND CONSTRAINT_NAME = 'submissions_craft_work_type_id_foreign';
        """)
        if cursor.fetchone()[0] == 0:
            print("  创建craft表的work_type_id外键约束...")
            try:
                cursor.execute("""
                    ALTER TABLE submissions_craft 
                    ADD CONSTRAINT submissions_craft_work_type_id_foreign 
                    FOREIGN KEY (work_type_id) 
                    REFERENCES craft_work_types(id) 
                    ON DELETE SET NULL;
                """)
                print("  成功")
            except Exception as e:
                print(f"  失败: {e}")
        else:
            print("  submissions_craft_work_type_id_foreign约束已存在")
        
        cursor.execute("""
            SELECT COUNT(*) FROM information_schema.KEY_COLUMN_USAGE 
            WHERE TABLE_NAME = 'submissions_craft' 
            AND CONSTRAINT_NAME = 'submissions_craft_work_category_id_foreign';
        """)
        if cursor.fetchone()[0] == 0:
            print("  创建craft表的work_category_id外键约束...")
            try:
                cursor.execute("""
                    ALTER TABLE submissions_craft 
                    ADD CONSTRAINT submissions_craft_work_category_id_foreign 
                    FOREIGN KEY (work_category_id) 
                    REFERENCES craft_work_categories(id) 
                    ON DELETE SET NULL;
                """)
                print("  成功")
            except Exception as e:
                print(f"  失败: {e}")
        else:
            print("  submissions_craft_work_category_id_foreign约束已存在")
        
        print("\n===== 检查和修复完成 =====")

if __name__ == '__main__':
    check_and_fix_constraints()