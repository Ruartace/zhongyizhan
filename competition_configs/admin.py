from django.contrib import admin
from competition_configs.models import (
    VocalPerformanceForm,
    GroupCategory,
    CompetitionConfig,
    AchievementCategory,
    CalligraphyType,
    ArtworkType,
    WorkshopCategory,
    InstrumentalPerformanceType,
    DancePerformanceType,
    DramaPerformanceType,
    RecitationPerformanceType,
    FilmWorkType,
    CraftWorkType,
    CraftWorkCategory
)


# 为所有基础配置模型创建通用的Admin类
def create_base_config_admin(model_class):
    """为继承自BaseConfig的模型创建通用的Admin类"""
    class BaseConfigAdmin(admin.ModelAdmin):
        list_display = ('name', 'code', 'is_active', 'order', 'created_at')
        list_filter = ('is_active',)
        search_fields = ('name', 'code')
        ordering = ('order', 'created_at')
        list_editable = ('order', 'is_active')
    return BaseConfigAdmin

# 注册所有基础配置模型
admin.register(VocalPerformanceForm)(create_base_config_admin(VocalPerformanceForm))
admin.register(GroupCategory)(create_base_config_admin(GroupCategory))
admin.register(CalligraphyType)(create_base_config_admin(CalligraphyType))
admin.register(ArtworkType)(create_base_config_admin(ArtworkType))
admin.register(WorkshopCategory)(create_base_config_admin(WorkshopCategory))
admin.register(InstrumentalPerformanceType)(create_base_config_admin(InstrumentalPerformanceType))
admin.register(DancePerformanceType)(create_base_config_admin(DancePerformanceType))
admin.register(DramaPerformanceType)(create_base_config_admin(DramaPerformanceType))
admin.register(RecitationPerformanceType)(create_base_config_admin(RecitationPerformanceType))
admin.register(FilmWorkType)(create_base_config_admin(FilmWorkType))
admin.register(CraftWorkType)(create_base_config_admin(CraftWorkType))
admin.register(CraftWorkCategory)(create_base_config_admin(CraftWorkCategory))


@admin.register(CompetitionConfig)
class CompetitionConfigAdmin(admin.ModelAdmin):
    """竞赛通用配置管理"""
    list_display = ('key', 'description', 'updated_at')
    search_fields = ('key', 'description')
    ordering = ('key',)
    readonly_fields = ('created_at', 'updated_at')
    list_per_page = 20


@admin.register(AchievementCategory)
class AchievementCategoryAdmin(admin.ModelAdmin):
    """优秀成果类别管理（支持层级结构）"""
    list_display = ('name', 'code', 'parent', 'is_active', 'order', 'created_at')
    list_filter = ('is_active', 'parent')
    search_fields = ('name', 'code')
    ordering = ('order', 'created_at')
    list_editable = ('order', 'is_active', 'parent')
    # 优化层级显示
    raw_id_fields = ('parent',)
    autocomplete_fields = ('parent',)
