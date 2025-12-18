from django.urls import path
from competition_configs.views import (
    get_vocal_performance_forms,
    get_group_categories,
    get_vocal_configs,
    get_vocal_performance_forms_dropdown,
    get_vocal_groups_dropdown,
    admin_get_group_categories,
    admin_create_group_category,
    admin_update_group_category,
    admin_delete_group_category
)

urlpatterns = [
    # 声乐表演形式配置
    path('vocal/performance-forms/', get_vocal_performance_forms, name='get_vocal_performance_forms'),
    # 组别配置
    path('group-categories/', get_group_categories, name='get_group_categories'),
    # 声乐相关所有配置（组合接口）
    path('vocal/configs/', get_vocal_configs, name='get_vocal_configs'),
    # 下拉选项相关API
    path('dropdown/vocal-forms/', get_vocal_performance_forms_dropdown, name='get_vocal_performance_forms_dropdown'),
    path('dropdown/vocal-groups/', get_vocal_groups_dropdown, name='get_vocal_groups_dropdown'),
    # 管理员组别管理接口
    path('admin/group-categories/', admin_get_group_categories, name='admin_get_group_categories'),
    path('admin/group-categories/create/', admin_create_group_category, name='admin_create_group_category'),
    path('admin/group-categories/update/', admin_update_group_category, name='admin_update_group_category'),
    path('admin/group-categories/delete/', admin_delete_group_category, name='admin_delete_group_category'),
]