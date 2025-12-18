from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):

    dependencies = [
        ('submissions', '0023_pagenotice'),
    ]

    operations = [
        # 声乐
        migrations.AlterField(
            model_name='participantvocal',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissionvocal',
                verbose_name='申报'
            ),
        ),
        # 书法
        migrations.AlterField(
            model_name='participantcalligraphy',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissioncalligraphy',
                verbose_name='申报'
            ),
        ),
        # 绘画
        migrations.AlterField(
            model_name='participantpainting',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissionpainting',
                verbose_name='申报'
            ),
        ),
        # 工作坊 - 学生 & 教师
        migrations.AlterField(
            model_name='participantstudent',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissionworkshop',
                verbose_name='申报'
            ),
        ),
        migrations.AlterField(
            model_name='participantteacher',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissionworkshop',
                verbose_name='申报'
            ),
        ),
        # 器乐
        migrations.AlterField(
            model_name='participantstudentinstrumental',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissioninstrumental',
                verbose_name='申报'
            ),
        ),
        migrations.AlterField(
            model_name='participantteacherinstrumental',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissioninstrumental',
                verbose_name='申报'
            ),
        ),
        # 舞蹈
        migrations.AlterField(
            model_name='participantstudentdance',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissiondance',
                verbose_name='申报'
            ),
        ),
        migrations.AlterField(
            model_name='participantteacherdance',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissiondance',
                verbose_name='申报'
            ),
        ),
        # 戏曲
        migrations.AlterField(
            model_name='participantstudentdrama',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissiondrama',
                verbose_name='申报'
            ),
        ),
        migrations.AlterField(
            model_name='participantteacherdrama',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissiondrama',
                verbose_name='申报'
            ),
        ),
        # 朗诵
        migrations.AlterField(
            model_name='participantstudentrecitation',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissionrecitation',
                verbose_name='申报'
            ),
        ),
        migrations.AlterField(
            model_name='participantteacherrecitation',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissionrecitation',
                verbose_name='申报'
            ),
        ),
        # 影视
        migrations.AlterField(
            model_name='participantauthorfilm',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissionfilm',
                verbose_name='申报'
            ),
        ),
        # 手工艺
        migrations.AlterField(
            model_name='participantauthorcraft',
            name='submission',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                to='submissions.submissioncraft',
                verbose_name='申报'
            ),
        ),
    ]
