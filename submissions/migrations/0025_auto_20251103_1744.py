from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('submissions', '0024_auto_20251103_1232'),
    ]

    operations = [
        # 声乐
        migrations.RunSQL(
            """
            ALTER TABLE `participants_vocal`
            ADD CONSTRAINT `fk_participants_vocal_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_vocal` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_vocal` DROP FOREIGN KEY `fk_participants_vocal_submission`;"
        ),
        # 书法
        migrations.RunSQL(
            """
            ALTER TABLE `participants_calligraphy`
            ADD CONSTRAINT `fk_participants_calligraphy_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_calligraphy` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_calligraphy` DROP FOREIGN KEY `fk_participants_calligraphy_submission`;"
        ),
        # 绘画
        migrations.RunSQL(
            """
            ALTER TABLE `participants_painting`
            ADD CONSTRAINT `fk_participants_painting_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_painting` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_painting` DROP FOREIGN KEY `fk_participants_painting_submission`;"
        ),
        # 工作坊 - 学生 & 教师
        migrations.RunSQL(
            """
            ALTER TABLE `participants_student`
            ADD CONSTRAINT `fk_participants_student_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_workshop` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_student` DROP FOREIGN KEY `fk_participants_student_submission`;"
        ),
        migrations.RunSQL(
            """
            ALTER TABLE `participants_teacher`
            ADD CONSTRAINT `fk_participants_teacher_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_workshop` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_teacher` DROP FOREIGN KEY `fk_participants_teacher_submission`;"
        ),
        # 器乐
        migrations.RunSQL(
            """
            ALTER TABLE `participants_student_instrumental`
            ADD CONSTRAINT `fk_participants_student_instr_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_instrumental` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_student_instrumental` DROP FOREIGN KEY `fk_participants_student_instr_submission`;"
        ),
        migrations.RunSQL(
            """
            ALTER TABLE `participants_teacher_instrumental`
            ADD CONSTRAINT `fk_participants_teacher_instr_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_instrumental` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_teacher_instrumental` DROP FOREIGN KEY `fk_participants_teacher_instr_submission`;"
        ),
        # 舞蹈
        migrations.RunSQL(
            """
            ALTER TABLE `participants_student_dance`
            ADD CONSTRAINT `fk_participants_student_dance_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_dance` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_student_dance` DROP FOREIGN KEY `fk_participants_student_dance_submission`;"
        ),
        migrations.RunSQL(
            """
            ALTER TABLE `participants_teacher_dance`
            ADD CONSTRAINT `fk_participants_teacher_dance_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_dance` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_teacher_dance` DROP FOREIGN KEY `fk_participants_teacher_dance_submission`;"
        ),
        # 戏曲
        migrations.RunSQL(
            """
            ALTER TABLE `participants_student_drama`
            ADD CONSTRAINT `fk_participants_student_drama_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_drama` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_student_drama` DROP FOREIGN KEY `fk_participants_student_drama_submission`;"
        ),
        migrations.RunSQL(
            """
            ALTER TABLE `participants_teacher_drama`
            ADD CONSTRAINT `fk_participants_teacher_drama_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_drama` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_teacher_drama` DROP FOREIGN KEY `fk_participants_teacher_drama_submission`;"
        ),
        # 朗诵
        migrations.RunSQL(
            """
            ALTER TABLE `participants_student_recitation`
            ADD CONSTRAINT `fk_participants_student_recitation_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_recitation` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_student_recitation` DROP FOREIGN KEY `fk_participants_student_recitation_submission`;"
        ),
        migrations.RunSQL(
            """
            ALTER TABLE `participants_teacher_recitation`
            ADD CONSTRAINT `fk_participants_teacher_recitation_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_recitation` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_teacher_recitation` DROP FOREIGN KEY `fk_participants_teacher_recitation_submission`;"
        ),
        # 影视
        migrations.RunSQL(
            """
            ALTER TABLE `participants_author_film`
            ADD CONSTRAINT `fk_participants_author_film_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_film` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_author_film` DROP FOREIGN KEY `fk_participants_author_film_submission`;"
        ),
        # 手工艺
        migrations.RunSQL(
            """
            ALTER TABLE `participants_author_craft`
            ADD CONSTRAINT `fk_participants_author_craft_submission`
            FOREIGN KEY (`submission_id`) REFERENCES `submissions_craft` (`id`)
            ON DELETE CASCADE ON UPDATE CASCADE;
            """,
            reverse_sql="ALTER TABLE `participants_author_craft` DROP FOREIGN KEY `fk_participants_author_craft_submission`;"
        ),
    ]