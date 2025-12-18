from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


router = DefaultRouter()
router.register(r'vocalperformance-forms', views.VocalPerformanceFormViewSet, basename='vocalperformance-type')
router.register(r'vocalperformance-categories', views.VocalPerformanceCategoryViewSet, basename='vocalperformance-category')
router.register(r'group-categories', views.GroupCategoryViewSet, basename='group-category')
router.register(r'group-options', views.GroupOptionViewSet, basename='group-option')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-vocalperformance-category/', views.add_vocalperformance_category, name='add-vocalperformance-category'),
    path('delete-vocalperformance-category/', views.delete_vocalperformance_category, name='delete-vocalperformance-category'),
    path('update-vocalperformance-category/', views.update_vocalperformance_category, name='update-vocalperformance-category'),
    path('get-vocalperformance-categories/', views.get_vocalperformance_categories, name='get-vocalperformance-categories'),


    # 报名主表相关
    path('applications/', views.vocal_performance_list, name='vocal-performance-list'),
    path('applications/<int:pk>/', views.vocal_performance_detail, name='vocal-performance-detail'),
    path('group-categories/', views.group_categories_list, name='group-categories-list'),
    path('performance-types/', views.performance_types, name='performance-types'),
    path('applications/<int:pk>/submit/', views.submit_performance, name='submit-performance'),

    # 参与人管理相关
    path('participants/', views.create_participant, name='create_participant'),
    path('participants/all/', views.get_all_participants, name='get_all_participants'),  
    path('participants/<int:submission_id>/', views.get_submission_id_participants, name='get_submission_id_participants'),
    path('participants/<int:id>/delete/', views.delete_participants, name='delete_participant_single'),
    path('participants/delete/', views.delete_participants, name='delete_participants_batch'),
    path('vocal-performances/', views.get_all_vocal_performances_with_participants, name='vocal-performances-with-participants'),
]
