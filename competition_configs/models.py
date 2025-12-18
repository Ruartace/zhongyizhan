from django.db import models


class BaseConfig(models.Model):
    """基础配置模型，提供通用字段"""
    code = models.CharField(max_length=20, unique=True, verbose_name='编码')
    name = models.CharField(max_length=50, verbose_name='名称')
    is_active = models.BooleanField(default=True, verbose_name='是否启用')
    order = models.IntegerField(default=0, verbose_name='排序')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        abstract = True
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return self.name


class VocalPerformanceForm(BaseConfig):
    """声乐表演形式配置"""
    class Meta:
        db_table = 'vocal_performance_forms'
        verbose_name = '声乐表演形式'
        verbose_name_plural = '声乐表演形式'


class GroupCategory(BaseConfig):
    """组别配置（通用）"""
    class Meta:
        db_table = 'group_categories'
        verbose_name = '组别'
        verbose_name_plural = '组别'


class CalligraphyType(BaseConfig):
    """书法作品形式配置（楷书、行书等）"""
    class Meta:
        db_table = 'calligraphy_types'
        verbose_name = '书法作品形式'
        verbose_name_plural = '书法作品形式'


class ArtworkType(BaseConfig):
    """绘画作品形式配置（国画、水彩等）"""
    class Meta:
        db_table = 'artwork_types'
        verbose_name = '绘画作品形式'
        verbose_name_plural = '绘画作品形式'


class WorkshopCategory(BaseConfig):
    """工作坊类别配置"""
    class Meta:
        db_table = 'workshop_categories'
        verbose_name = '工作坊类别'
        verbose_name_plural = '工作坊类别'


class AchievementCategory(BaseConfig):
    """优秀成果类别配置（支持层级结构）"""
    parent = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='父类别'
    )
    parent_name = models.CharField(
        max_length=255,
         null=True,
          blank=True, 
          verbose_name='父类别名称'
    )
    
    class Meta:
        db_table = 'achievement_categories'
        verbose_name = '优秀成果类别'
        verbose_name_plural = '优秀成果类别'
    
    def __str__(self):
        if self.parent:
            return f"{self.parent.name} - {self.name}"
        return self.name


class InstrumentalPerformanceType(BaseConfig):
    """器乐表演形式配置"""
    class Meta:
        db_table = 'instrumental_performance_types'
        verbose_name = '器乐表演形式'
        verbose_name_plural = '器乐表演形式'


class DancePerformanceType(BaseConfig):
    """舞蹈表演形式配置"""
    class Meta:
        db_table = 'dance_performance_types'
        verbose_name = '舞蹈表演形式'
        verbose_name_plural = '舞蹈表演形式'


class DramaPerformanceType(BaseConfig):
    """戏曲表演形式配置"""
    class Meta:
        db_table = 'drama_performance_types'
        verbose_name = '戏曲表演形式'
        verbose_name_plural = '戏曲表演形式'


class RecitationPerformanceType(BaseConfig):
    """朗诵表演形式配置"""
    class Meta:
        db_table = 'recitation_performance_types'
        verbose_name = '朗诵表演形式'
        verbose_name_plural = '朗诵表演形式'


class FilmWorkType(BaseConfig):
    """影视作品形式配置"""
    class Meta:
        db_table = 'film_work_types'
        verbose_name = '影视作品形式'
        verbose_name_plural = '影视作品形式'


class CraftWorkType(BaseConfig):
    """手工艺作品形式配置"""
    class Meta:
        db_table = 'craft_work_types'
        verbose_name = '手工艺作品形式'
        verbose_name_plural = '手工艺作品形式'


class CraftWorkCategory(BaseConfig):
    """手工艺作品类型配置"""
    class Meta:
        db_table = 'craft_work_categories'
        verbose_name = '手工艺作品类型'
        verbose_name_plural = '手工艺作品类型'


class CompetitionConfig(models.Model):
    """竞赛通用配置"""
    key = models.CharField(max_length=50, unique=True, verbose_name='配置键')
    value = models.TextField(blank=True, verbose_name='配置值')
    description = models.CharField(max_length=200, blank=True, verbose_name='配置说明')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        db_table = 'competition_configs'
        verbose_name = '竞赛配置'
        verbose_name_plural = '竞赛配置'
    
    def __str__(self):
        return self.description or self.key
