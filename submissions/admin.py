# submissions/admin.py
from django.contrib import admin

from .models import ParticipantStudent  # 工作坊学生
from .models import ParticipantTeacher  # 工作坊教师
from .models import (  # === 页面提示模型 ===; === 声乐 ===; === 书法 ===; === 绘画 ===; === 艺术实践工作坊 ===; === 美育改革创新成果 ===; === 器乐 ===; === 舞蹈 ===; === 戏曲 ===; === 朗诵 ===; === 影视 ===; === 手工艺 ===
    PageNotice,
    ParticipantAuthorCraft,
    ParticipantAuthorFilm,
    ParticipantCalligraphy,
    ParticipantPainting,
    ParticipantStudentDance,
    ParticipantStudentDrama,
    ParticipantStudentInstrumental,
    ParticipantStudentRecitation,
    ParticipantTeacherDance,
    ParticipantTeacherDrama,
    ParticipantTeacherInstrumental,
    ParticipantTeacherRecitation,
    ParticipantVocal,
    SubmissionAchievement,
    SubmissionCalligraphy,
    SubmissionCraft,
    SubmissionDance,
    SubmissionDrama,
    SubmissionFilm,
    SubmissionInstrumental,
    SubmissionPainting,
    SubmissionRecitation,
    SubmissionVocal,
    SubmissionWorkshop,
)

# ========================
# 报名数据管理
# ========================


@admin.register(PageNotice)
class PageNoticeAdmin(admin.ModelAdmin):
    list_display = ("get_page_display", "notice_title", "updated_at")
    list_editable = ("notice_title",)

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser


# ========================
# 声乐报名管理（硬编码）
# ========================


@admin.register(SubmissionVocal)
class SubmissionVocalAdmin(admin.ModelAdmin):
    list_display = ("title", "contact_name", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("title", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantVocal)
class ParticipantVocalAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "submission", "student_id")
    list_filter = ("role",)
    search_fields = ("name", "id_card", "contact")
    ordering = ("submission",)


# ========================
# 书法报名管理
# ========================


@admin.register(SubmissionCalligraphy)
class SubmissionCalligraphyAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "contact_name",
        "group",
        "calligraphy_type",
        "status",
        "created_at",
    )
    list_filter = ("status", "group", "calligraphy_type")
    search_fields = ("title", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantCalligraphy)
class ParticipantCalligraphyAdmin(admin.ModelAdmin):
    list_display = ("name", "submission", "student_id")
    search_fields = ("name", "id_card", "contact")
    ordering = ("submission",)


# ========================
# 绘画报名管理
# ========================


@admin.register(SubmissionPainting)
class SubmissionPaintingAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "contact_name",
        "group",
        "artwork_type",
        "status",
        "created_at",
    )
    list_filter = ("status", "group", "artwork_type")
    search_fields = ("title", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantPainting)
class ParticipantPaintingAdmin(admin.ModelAdmin):
    list_display = ("name", "submission", "student_id")
    search_fields = ("name", "id_card", "contact")
    ordering = ("submission",)


# ========================
# 艺术实践工作坊
# ========================


@admin.register(SubmissionWorkshop)
class SubmissionWorkshopAdmin(admin.ModelAdmin):
    list_display = ("project_name", "contact_name", "category", "status", "created_at")
    list_filter = ("status", "category")
    search_fields = ("project_name", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantTeacher)
class ParticipantTeacherAdmin(admin.ModelAdmin):
    list_display = ("name", "submission", "school")
    search_fields = ("name", "id_card", "contact")
    list_filter = ("submission__status",)
    ordering = ("submission",)


@admin.register(ParticipantStudent)
class ParticipantStudentAdmin(admin.ModelAdmin):
    list_display = ("name", "submission", "school", "grade")
    search_fields = ("name", "id_card", "student_id")
    list_filter = ("submission__status",)
    ordering = ("submission",)


# ========================
# 美育改革创新成果
# ========================


@admin.register(SubmissionAchievement)
class SubmissionAchievementAdmin(admin.ModelAdmin):
    list_display = ("title", "authors", "category", "status", "created_at")
    list_filter = ("status", "category")
    search_fields = ("title", "authors", "email")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


# ========================
# 器乐报名管理
# ========================


@admin.register(SubmissionInstrumental)
class SubmissionInstrumentalAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "contact_name",
        "group",
        "performance_form",
        "status",
        "created_at",
    )
    list_filter = ("status", "group", "performance_form")
    search_fields = ("title", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantTeacherInstrumental)
class ParticipantTeacherInstrumentalAdmin(admin.ModelAdmin):
    list_display = ("name", "submission")
    list_filter = ("submission__status",)
    search_fields = ("name", "id_card")
    ordering = ("submission",)


@admin.register(ParticipantStudentInstrumental)
class ParticipantStudentInstrumentalAdmin(admin.ModelAdmin):
    list_display = ("name", "submission", "grade")
    list_filter = ("submission__status",)
    search_fields = ("name", "id_card", "student_id")
    ordering = ("submission",)


# ========================
# 舞蹈报名管理
# ========================


@admin.register(SubmissionDance)
class SubmissionDanceAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "contact_name",
        "group",
        "performance_form",
        "status",
        "created_at",
    )
    list_filter = ("status", "group", "performance_form")
    search_fields = ("title", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantTeacherDance)
class ParticipantTeacherDanceAdmin(admin.ModelAdmin):
    list_display = ("name", "submission")
    list_filter = ("submission__status",)
    search_fields = ("name", "id_card")
    ordering = ("submission",)


@admin.register(ParticipantStudentDance)
class ParticipantStudentDanceAdmin(admin.ModelAdmin):
    list_display = ("name", "submission", "grade")
    list_filter = ("submission__status",)
    search_fields = ("name", "id_card", "student_id")
    ordering = ("submission",)


# ========================
# 戏曲报名管理
# ========================


@admin.register(SubmissionDrama)
class SubmissionDramaAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "contact_name",
        "group",
        "performance_form",
        "status",
        "created_at",
    )
    list_filter = ("status", "group", "performance_form")
    search_fields = ("title", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantTeacherDrama)
class ParticipantTeacherDramaAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "submission")
    list_filter = ("role", "submission__status")
    search_fields = ("name", "id_card")
    ordering = ("submission",)


@admin.register(ParticipantStudentDrama)
class ParticipantStudentDramaAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "submission", "grade")
    list_filter = ("role", "submission__status")
    search_fields = ("name", "id_card", "student_id")
    ordering = ("submission",)


# ========================
# 朗诵报名管理
# ========================


@admin.register(SubmissionRecitation)
class SubmissionRecitationAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "contact_name",
        "group",
        "performance_form",
        "status",
        "created_at",
    )
    list_filter = ("status", "group", "performance_form")
    search_fields = ("title", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantTeacherRecitation)
class ParticipantTeacherRecitationAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "submission")
    list_filter = ("role", "submission__status")
    search_fields = ("name", "id_card")
    ordering = ("submission",)


@admin.register(ParticipantStudentRecitation)
class ParticipantStudentRecitationAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "submission", "grade")
    list_filter = ("role", "submission__status")
    search_fields = ("name", "id_card", "student_id")
    ordering = ("submission",)


# ========================
# 影视报名管理
# ========================


@admin.register(SubmissionFilm)
class SubmissionFilmAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "contact_name",
        "group",
        "work_type",
        "status",
        "created_at",
    )
    list_filter = ("status", "group", "work_type")
    search_fields = ("title", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantAuthorFilm)
class ParticipantAuthorFilmAdmin(admin.ModelAdmin):
    list_display = ("name", "submission", "student_id")
    search_fields = ("name", "id_card")
    ordering = ("submission",)


# ========================
# 手工艺报名管理
# ========================


@admin.register(SubmissionCraft)
class SubmissionCraftAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "contact_name",
        "group",
        "work_type",
        "work_category",
        "status",
        "created_at",
    )
    list_filter = ("status", "group", "work_type", "work_category")
    search_fields = ("title", "contact_name", "contact_phone")
    readonly_fields = ("user", "created_at", "updated_at")
    ordering = ("-created_at",)


@admin.register(ParticipantAuthorCraft)
class ParticipantAuthorCraftAdmin(admin.ModelAdmin):
    list_display = ("name", "submission", "student_id")
    search_fields = ("name", "id_card")
    ordering = ("submission",)
