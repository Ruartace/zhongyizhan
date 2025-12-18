# submissions/models.py
from django.db import models

# =============== 声乐模块（保持原样，暂不改造） ===============


class SubmissionVocal(models.Model):
    """声乐作品报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    performance_form = models.ForeignKey(
        "competition_configs.VocalPerformanceForm",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="performance_form_id",
        verbose_name="表演形式",
    )
    group = models.ForeignKey(
        "competition_configs.GroupCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="group_id",
        verbose_name="组别",
    )
    title = models.CharField(max_length=200, blank=True, verbose_name="作品标题")
    description = models.TextField(blank=True, max_length=200, verbose_name="作品描述")
    duration_minutes = models.IntegerField(default=0, verbose_name="作品时长（分）")
    duration_seconds = models.IntegerField(default=0, verbose_name="作品时长（秒）")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    performer_count = models.IntegerField(null=True, blank=True, verbose_name="表演人数")
    video_file = models.FileField(
        upload_to="vocal/videos/", blank=True, null=True, verbose_name="作品视频"
    )
    score_file = models.FileField(
        upload_to="vocal/scores/", blank=True, null=True, verbose_name="合唱谱"
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_vocal"
        verbose_name = "声乐作品报名"
        verbose_name_plural = "声乐作品报名"


class ParticipantVocal(models.Model):
    """声乐参赛人员"""

    ROLE_CHOICES = [
        ("teacher", "指导教师"),
        ("student", "参展学生"),
        ("conductor", "老师指挥"),
        ("accompanist", "老师伴奏"),
    ]

    submission = models.ForeignKey(
        SubmissionVocal, on_delete=models.CASCADE, verbose_name="申报"
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, verbose_name="角色")
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    grade = models.CharField(max_length=20, blank=True, verbose_name="年级")
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")

    class Meta:
        db_table = "participants_vocal"
        verbose_name = "声乐参赛人员"
        verbose_name_plural = "声乐参赛人员"


# submissions/models.py （追加：书法报名模块）


class SubmissionCalligraphy(models.Model):
    """书法作品报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    title = models.CharField(max_length=200, blank=True, verbose_name="作品名称")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    width_cm = models.IntegerField(null=True, blank=True, verbose_name="作品宽度(cm)")
    height_cm = models.IntegerField(null=True, blank=True, verbose_name="作品高度(cm)")
    creation_time = models.DateField(null=True, blank=True, verbose_name="创作时间")

    calligraphy_type = models.ForeignKey(
        "competition_configs.CalligraphyType",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="calligraphy_type_id",
        verbose_name="作品形式",
    )
    group = models.ForeignKey(
        "competition_configs.GroupCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="group_id",
        verbose_name="组别",
    )

    description = models.TextField(
        blank=True, max_length=200, verbose_name="创作说明（包括作品主题和创作过程）"
    )
    artwork_file = models.FileField(
        upload_to="calligraphy/artworks/", blank=True, null=True, verbose_name="上传作品"
    )
    instructor_name = models.CharField(max_length=100, blank=True, verbose_name="指导教师")
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_calligraphy"
        verbose_name = "书法作品报名"
        verbose_name_plural = "书法作品报名"


class ParticipantCalligraphy(models.Model):
    """书法参赛人员（作者）"""

    submission = models.ForeignKey(
        SubmissionCalligraphy, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="作者姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")

    class Meta:
        db_table = "participants_calligraphy"
        verbose_name = "书法参赛人员"
        verbose_name_plural = "书法参赛人员"


# submissions/models.py （追加：绘画作品报名模块）


# 如果你已创建 GroupCategory，请跳过此部分，复用已有表
# class GroupCategory(models.Model): ... # ← 已存在，无需重复定义


class SubmissionPainting(models.Model):
    """绘画作品报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    title = models.CharField(max_length=200, blank=True, verbose_name="作品名称")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    width_cm = models.IntegerField(null=True, blank=True, verbose_name="作品宽度(cm)")
    height_cm = models.IntegerField(null=True, blank=True, verbose_name="作品长度(cm)")
    creation_time = models.DateField(null=True, blank=True, verbose_name="创作时间")

    artwork_type = models.ForeignKey(
        "competition_configs.ArtworkType",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="artwork_type_id",
        verbose_name="作品形式",
    )
    group = models.ForeignKey(
        "competition_configs.GroupCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="group_id",
        verbose_name="组别",
    )

    description = models.TextField(
        blank=True, max_length=200, verbose_name="创作说明（包括作品主题和创作过程）"
    )
    artwork_file = models.FileField(
        upload_to="painting/artworks/", blank=True, null=True, verbose_name="上传作品"
    )
    instructor_name = models.CharField(max_length=100, blank=True, verbose_name="指导教师")
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_painting"
        verbose_name = "绘画作品报名"
        verbose_name_plural = "绘画作品报名"


class ParticipantPainting(models.Model):
    """绘画参赛人员（作者）"""

    submission = models.ForeignKey(
        SubmissionPainting, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="作者姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")

    class Meta:
        db_table = "participants_painting"
        verbose_name = "绘画参赛人员"
        verbose_name_plural = "绘画参赛人员"


# submissions/models.py （追加：艺术实践工作坊模块）


class SubmissionWorkshop(models.Model):
    """艺术实践工作坊报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    project_name = models.CharField(max_length=200, blank=True, verbose_name="项目名称")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    contact_position = models.CharField(
        max_length=100, blank=True, verbose_name="联系人职务"
    )
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    contact_unit = models.CharField(max_length=200, blank=True, verbose_name="联系人单位")
    email = models.CharField(max_length=200, blank=True, verbose_name="电子邮箱")

    category = models.ForeignKey(
        "competition_configs.WorkshopCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="workshop_category_id",
        verbose_name="工作坊类别",
    )

    project_intro = models.TextField(blank=True, max_length=500, verbose_name="工作坊项目简介")
    design_idea = models.TextField(blank=True, max_length=500, verbose_name="设计思路和特色描述")
    exhibition_plan = models.TextField(
        blank=True, max_length=500, verbose_name="展区设计方案"
    )
    video_file = models.FileField(
        upload_to="workshop/videos/", blank=True, null=True, verbose_name="上传工作坊视频"
    )
    has_design_image = models.BooleanField(default=False, verbose_name="本方案是否附设计图")

    # 用于记录是否已发送设计图邮件（可选）
    design_image_sent = models.BooleanField(default=False, verbose_name="设计图已发送")

    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_workshop"
        verbose_name = "艺术实践工作坊报名"
        verbose_name_plural = "艺术实践工作坊报名"


class ParticipantTeacher(models.Model):
    """带队教师"""

    submission = models.ForeignKey(
        SubmissionWorkshop, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")
    contact = models.CharField(max_length=100, verbose_name="联系方式")
    batch = models.CharField(
        max_length=10, choices=[("batch1", "第一批"), ("batch2", "第二批")], verbose_name="批次"
    )

    class Meta:
        db_table = "participants_teacher"
        verbose_name = "带队教师"
        verbose_name_plural = "带队教师"


class ParticipantStudent(models.Model):
    """学生"""

    submission = models.ForeignKey(
        SubmissionWorkshop, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")
    grade = models.CharField(max_length=20, blank=True, verbose_name="年级")
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")
    batch = models.CharField(
        max_length=10, choices=[("batch1", "第一批"), ("batch2", "第二批")], verbose_name="批次"
    )

    class Meta:
        db_table = "participants_student"
        verbose_name = "学生"
        verbose_name_plural = "学生"


# submissions/models.py （追加：美育改革成果模块）


class SubmissionAchievement(models.Model):
    """中小学美育改革创新优秀成果报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    title = models.CharField(max_length=200, blank=True, verbose_name="优秀成果名称")
    authors = models.CharField(
        max_length=200, blank=True, verbose_name="作者姓名"
    )  # 多人用逗号分隔
    responsible_position = models.CharField(
        max_length=100, blank=True, verbose_name="负责人职称"
    )
    email = models.CharField(max_length=200, blank=True, verbose_name="电子邮箱")
    achievement_code = models.CharField(
        max_length=50, blank=True, verbose_name="优秀成果代码"
    )
    description = models.TextField(blank=True, max_length=500, verbose_name="优秀成果简介")
    submit_unit = models.CharField(max_length=200, blank=True, verbose_name="报送单位")
    responsible_unit = models.CharField(
        max_length=200, blank=True, verbose_name="负责人单位"
    )
    responsible_phone = models.CharField(
        max_length=20, blank=True, verbose_name="负责人电话"
    )

    parent_category = models.ForeignKey(
        "competition_configs.AchievementCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="achievement_category_id",
        related_name="achievement_parent_categories",
        verbose_name="选题方向（大类）",
    )

    category = models.ForeignKey(
        "competition_configs.AchievementCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="achievement_subcategories",
        verbose_name="选题方向（小类）",
    )

    material_file = models.FileField(
        upload_to="achievement/materials/", blank=True, null=True, verbose_name="材料上传"
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_achievement"
        verbose_name = "中小学美育改革创新优秀成果"
        verbose_name_plural = "中小学美育改革创新优秀成果"


# submissions/models.py （器乐模块 - 修复版）


class SubmissionInstrumental(models.Model):
    """器乐作品报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    performance_form = models.ForeignKey(
        "competition_configs.InstrumentalPerformanceType",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="instrumental_performance_type_id",
        verbose_name="表演形式",
    )
    title = models.CharField(max_length=200, blank=True, verbose_name="作品名称")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    duration_minutes = models.IntegerField(default=0, verbose_name="作品时长（分）")
    duration_seconds = models.IntegerField(default=0, verbose_name="作品时长（秒）")
    performer_count = models.IntegerField(null=True, blank=True, verbose_name="表演人数")
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    group = models.ForeignKey(
        "competition_configs.GroupCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="组别",
    )
    is_original = models.BooleanField(default=False, verbose_name="是否为本届展演原创")
    description = models.TextField(blank=True, max_length=200, verbose_name="作品描述")
    video_file = models.FileField(
        upload_to="instrumental/videos/", blank=True, null=True, verbose_name="上传作品"
    )

    conductor_type = models.CharField(
        max_length=20,
        choices=[
            ("teacher", "指导教师"),
            ("student", "参展学生"),
        ],
        blank=True,
        verbose_name="指挥信息",
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_instrumental"
        verbose_name = "器乐作品报名"
        verbose_name_plural = "器乐作品报名"


# ✅ 改名：避免与工作坊的 ParticipantTeacher 冲突
class ParticipantTeacherInstrumental(models.Model):
    """指导教师（器乐）"""

    submission = models.ForeignKey(
        SubmissionInstrumental, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")
    contact = models.CharField(max_length=100, verbose_name="联系方式")

    class Meta:
        db_table = "participants_teacher_instrumental"
        verbose_name = "指导教师（器乐）"
        verbose_name_plural = "指导教师（器乐）"


# ✅ 改名：避免与工作坊的 ParticipantStudent 冲突
class ParticipantStudentInstrumental(models.Model):
    """参展学生（器乐）"""

    submission = models.ForeignKey(
        SubmissionInstrumental, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    grade = models.CharField(max_length=20, blank=True, verbose_name="年级")
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")

    class Meta:
        db_table = "participants_student_instrumental"
        verbose_name = "参展学生（器乐）"
        verbose_name_plural = "参展学生（器乐）"


# submissions/models.py （追加：舞蹈作品报名模块）


class SubmissionDance(models.Model):
    """舞蹈作品报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    performance_form = models.ForeignKey(
        "competition_configs.DancePerformanceType",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="performance_form_id",
        verbose_name="表演形式",
    )
    title = models.CharField(max_length=200, blank=True, verbose_name="作品名称")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    duration_minutes = models.IntegerField(default=0, verbose_name="作品时长（分）")
    duration_seconds = models.IntegerField(default=0, verbose_name="作品时长（秒）")
    performer_count = models.IntegerField(null=True, blank=True, verbose_name="表演人数")
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    group = models.ForeignKey(
        "competition_configs.GroupCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="组别",
    )
    is_original = models.BooleanField(default=False, verbose_name="是否为本届展演原创")
    description = models.TextField(blank=True, max_length=200, verbose_name="作品描述")
    video_file = models.FileField(
        upload_to="dance/videos/", blank=True, null=True, verbose_name="上传作品"
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_dance"
        verbose_name = "舞蹈作品报名"
        verbose_name_plural = "舞蹈作品报名"


class ParticipantTeacherDance(models.Model):
    """指导教师（舞蹈）"""

    submission = models.ForeignKey(
        SubmissionDance, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")
    contact = models.CharField(max_length=100, verbose_name="联系方式")

    class Meta:
        db_table = "participants_teacher_dance"
        verbose_name = "指导教师（舞蹈）"
        verbose_name_plural = "指导教师（舞蹈）"


class ParticipantStudentDance(models.Model):
    """参展学生（舞蹈）"""

    submission = models.ForeignKey(
        SubmissionDance, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    grade = models.CharField(max_length=20, blank=True, verbose_name="年级")
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")

    class Meta:
        db_table = "participants_student_dance"
        verbose_name = "参展学生（舞蹈）"
        verbose_name_plural = "参展学生（舞蹈）"


# submissions/models.py （更新：戏曲作品报名模块 - 优化版）


class SubmissionDrama(models.Model):
    """戏曲作品报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    performance_form = models.ForeignKey(
        "competition_configs.DramaPerformanceType",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="performance_form_id",
        verbose_name="表演形式",
    )
    title = models.CharField(max_length=200, blank=True, verbose_name="作品名称")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    duration_minutes = models.IntegerField(default=0, verbose_name="作品时长（分）")
    duration_seconds = models.IntegerField(default=0, verbose_name="作品时长（秒）")
    performer_count = models.IntegerField(null=True, blank=True, verbose_name="表演人数")
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    group = models.ForeignKey(
        "competition_configs.GroupCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="组别",
    )
    is_original = models.BooleanField(default=False, verbose_name="是否为本届展演原创")
    description = models.TextField(blank=True, max_length=200, verbose_name="作品描述")
    video_file = models.FileField(
        upload_to="drama/videos/", blank=True, null=True, verbose_name="上传作品"
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_drama"
        verbose_name = "戏曲作品报名"
        verbose_name_plural = "戏曲作品报名"


# ✅ 优化：教师 + 老师伴奏 共用一张表
class ParticipantTeacherDrama(models.Model):
    """指导教师 / 老师伴奏（戏曲）"""

    ROLE_CHOICES = [
        ("teacher", "指导教师"),
        ("accompanist", "老师伴奏"),
    ]

    submission = models.ForeignKey(
        SubmissionDrama, on_delete=models.CASCADE, verbose_name="申报"
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, verbose_name="角色")
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")
    contact = models.CharField(max_length=100, verbose_name="联系方式")

    class Meta:
        db_table = "participants_teacher_drama"
        verbose_name = "指导教师/老师伴奏（戏曲）"
        verbose_name_plural = "指导教师/老师伴奏（戏曲）"


# ✅ 优化：学生 + 学生伴奏 共用一张表
class ParticipantStudentDrama(models.Model):
    """参展学生 / 学生伴奏（戏曲）"""

    ROLE_CHOICES = [
        ("student", "参展学生"),
        ("accompanist", "学生伴奏"),
    ]

    submission = models.ForeignKey(
        SubmissionDrama, on_delete=models.CASCADE, verbose_name="申报"
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, verbose_name="角色")
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    grade = models.CharField(max_length=20, blank=True, verbose_name="年级")
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")

    class Meta:
        db_table = "participants_student_drama"
        verbose_name = "参展学生/学生伴奏（戏曲）"
        verbose_name_plural = "参展学生/学生伴奏（戏曲）"


# submissions/models.py （追加：朗诵作品报名模块）


class SubmissionRecitation(models.Model):
    """朗诵作品报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    performance_form = models.ForeignKey(
        "competition_configs.RecitationPerformanceType",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="recitation_performance_type_id",
        verbose_name="表演形式",
    )
    title = models.CharField(max_length=200, blank=True, verbose_name="作品名称")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    duration_minutes = models.IntegerField(default=0, verbose_name="作品时长（分）")
    duration_seconds = models.IntegerField(default=0, verbose_name="作品时长（秒）")
    performer_count = models.IntegerField(null=True, blank=True, verbose_name="表演人数")
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    group = models.ForeignKey(
        "competition_configs.GroupCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="组别",
    )
    is_original = models.BooleanField(default=False, verbose_name="是否为本届展演原创")
    description = models.TextField(blank=True, max_length=200, verbose_name="作品描述")
    video_file = models.FileField(
        upload_to="recitation/videos/", blank=True, null=True, verbose_name="上传作品"
    )
    recitation_text_file = models.FileField(
        upload_to="recitation/texts/", blank=True, null=True, verbose_name="上传朗诵文稿"
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_recitation"
        verbose_name = "朗诵作品报名"
        verbose_name_plural = "朗诵作品报名"


# ✅ 优化：教师 + 老师伴奏 共用一张表
class ParticipantTeacherRecitation(models.Model):
    """指导教师 / 老师伴奏（朗诵）"""

    ROLE_CHOICES = [
        ("teacher", "指导教师"),
        ("accompanist", "老师伴奏"),
    ]

    submission = models.ForeignKey(
        SubmissionRecitation, on_delete=models.CASCADE, verbose_name="申报"
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, verbose_name="角色")
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")
    contact = models.CharField(max_length=100, verbose_name="联系方式")

    class Meta:
        db_table = "participants_teacher_recitation"
        verbose_name = "指导教师/老师伴奏（朗诵）"
        verbose_name_plural = "指导教师/老师伴奏（朗诵）"


# ✅ 优化：学生 + 学生伴奏 共用一张表
class ParticipantStudentRecitation(models.Model):
    """参展学生 / 学生伴奏（朗诵）"""

    ROLE_CHOICES = [
        ("student", "参展学生"),
        ("accompanist", "学生伴奏"),
    ]

    submission = models.ForeignKey(
        SubmissionRecitation, on_delete=models.CASCADE, verbose_name="申报"
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, verbose_name="角色")
    name = models.CharField(max_length=100, verbose_name="姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    ethnicity = models.CharField(max_length=50, blank=True, verbose_name="民族")
    age = models.IntegerField(null=True, blank=True, verbose_name="年龄")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    grade = models.CharField(max_length=20, blank=True, verbose_name="年级")
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")
    school = models.CharField(max_length=200, blank=True, verbose_name="学校")

    class Meta:
        db_table = "participants_student_recitation"
        verbose_name = "参展学生/学生伴奏（朗诵）"
        verbose_name_plural = "参展学生/学生伴奏（朗诵）"


# submissions/models.py （追加：影视作品报名模块）


class SubmissionFilm(models.Model):
    """影视作品报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    title = models.CharField(max_length=200, blank=True, verbose_name="作品名称")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    work_type = models.ForeignKey(
        "competition_configs.FilmWorkType",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="film_work_type_id",
        verbose_name="作品形式",
    )
    video_file = models.FileField(
        upload_to="film/videos/", blank=True, null=True, verbose_name="上传作品"
    )
    creation_time = models.DateField(null=True, blank=True, verbose_name="创作时间")
    group = models.ForeignKey(
        "competition_configs.GroupCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="组别",
    )
    instructor_name = models.CharField(
        max_length=100, blank=True, verbose_name="指导教师"
    )  # 仅限一人
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    description = models.TextField(
        blank=True, max_length=200, verbose_name="创作说明（包括作品主题和创作过程）"
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_film"
        verbose_name = "影视作品报名"
        verbose_name_plural = "影视作品报名"


# ✅ 优化：作者信息
class ParticipantAuthorFilm(models.Model):
    """影视作品作者"""

    submission = models.ForeignKey(
        SubmissionFilm, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="作者姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")

    class Meta:
        db_table = "participants_author_film"
        verbose_name = "影视作品作者"
        verbose_name_plural = "影视作品作者"


# submissions/models.py （追加：手工艺制作模块）


class SubmissionCraft(models.Model):
    """手工艺制作报名主表"""

    user = models.ForeignKey("users.User", on_delete=models.CASCADE, verbose_name="用户")

    title = models.CharField(max_length=200, blank=True, verbose_name="作品名称")
    contact_name = models.CharField(max_length=100, blank=True, verbose_name="联系人姓名")
    contact_address = models.TextField(blank=True, verbose_name="联系地址")
    work_type = models.ForeignKey(
        "competition_configs.CraftWorkType",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="craft_work_type_id",
        verbose_name="作品形式",
    )
    work_category = models.ForeignKey(
        "competition_configs.CraftWorkCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="craft_work_category_id",
        verbose_name="作品类型",
    )
    group = models.ForeignKey(
        "competition_configs.GroupCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column="group_id",
        verbose_name="组别",
    )
    artwork_file = models.FileField(
        upload_to="craft/artworks/", blank=True, null=True, verbose_name="上传作品"
    )
    creation_time = models.DateField(null=True, blank=True, verbose_name="创作时间")
    width_cm = models.IntegerField(null=True, blank=True, verbose_name="作品宽度(cm)")
    height_cm = models.IntegerField(null=True, blank=True, verbose_name="作品长度(cm)")
    instructor_name = models.CharField(
        max_length=100, blank=True, verbose_name="指导教师"
    )  # 仅限一人
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name="联系人电话")
    description = models.TextField(
        blank=True, max_length=200, verbose_name="创作说明（包括作品主题和创作过程）"
    )
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "草稿"),
            ("pending", "待审核"),
            ("approved", "已通过"),
            ("rejected", "已驳回"),
        ],
        default="draft",
        verbose_name="状态",
    )
    rejection_reason = models.TextField(blank=True, verbose_name="驳回理由")
    has_read_terms = models.BooleanField(default=False, verbose_name="已阅读须知")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "submissions_craft"
        verbose_name = "手工艺制作报名"
        verbose_name_plural = "手工艺制作报名"


# ✅ 优化：作者信息（最多3人）
class ParticipantAuthorCraft(models.Model):
    """手工艺制作作者（最多3人）"""

    submission = models.ForeignKey(
        SubmissionCraft, on_delete=models.CASCADE, verbose_name="申报"
    )
    name = models.CharField(max_length=100, verbose_name="作者姓名")
    id_card = models.CharField(max_length=20, verbose_name="身份证号")
    gender = models.CharField(
        max_length=10,
        blank=True,
        choices=[("male", "男"), ("female", "女")],
        verbose_name="性别",
    )
    student_id = models.CharField(max_length=20, blank=True, verbose_name="学籍号")
    contact = models.CharField(max_length=100, verbose_name="联系方式")

    class Meta:
        db_table = "participants_author_craft"
        verbose_name = "手工艺制作作者"
        verbose_name_plural = "手工艺制作作者"


class PageNotice(models.Model):
    PAGE_CHOICES = [
        ("vocal", "声乐"),
        ("instrumental", "器乐"),
        ("dance", "舞蹈"),
        ("drama", "戏曲"),
        ("recitation", "朗诵"),
        ("film", "影视"),
        ("craft", "手工艺"),
        ("painting", "绘画"),
        ("calligraphy", "书法"),
        ("workshop", "工作坊"),
        ("achievement", "美育成果"),
    ]
    page = models.CharField(
        max_length=20, choices=PAGE_CHOICES, unique=True, verbose_name="页面"
    )
    notice_title = models.CharField(max_length=200, blank=True, verbose_name="公告标题")
    notice_content = models.TextField(blank=True, verbose_name="公告正文")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = "page_notices"
        verbose_name = "页面公告"
        verbose_name_plural = "页面公告"

    def __str__(self):
        return f"{self.get_page_display()} 公告"
