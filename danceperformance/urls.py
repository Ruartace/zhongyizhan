from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'danceperformance-types', views.DancePerformanceTypeViewSet, basename='danceperformance-type')
router.register(r'danceperformance-categories', views.DancePerformanceCategoryViewSet, basename='danceperformance-category')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-danceperformance-category/', views.add_danceperformance_category, name='add-danceperformance-category'),
    path('delete-danceperformance-category/', views.delete_danceperformance_category, name='delete-danceperformance-category'),
    path('update-danceperformance-category/', views.update_danceperformance_category, name='update-danceperformance-category'),
    path('get-danceperformance-categories/', views.get_danceperformance_categories, name='get-danceperformance-categories'),

    # 报名主表相关
    path('applications/', views.submission_dance_list, name='submission-dance-list'),
    path('applications/<int:pk>/', views.submission_dance_detail, name='submission-dance-detail'),
    path('applications/<int:pk>/submit/', views.submit_dance, name='submit-dance'),
    
    # 参赛人员相关
    path('participant/<int:submission_id>/add-teacher/', views.add_teacher_participant, name='add-teacher-participant'),
    path('participant/<int:submission_id>/add-student/', views.add_student_participant, name='add-student-participant'),
    path('participants/teacher/<int:teacher_id>/', views.delete_teacher_participant, name='delete-teacher-participant'),
    path('participants/student/<int:student_id>/', views.delete_student_participant, name='delete-student-participant'),
    path('participants/teachers/batch-delete/', views.batch_delete_teachers, name='batch-delete-teachers'),
    path('participants/students/batch-delete/', views.batch_delete_students, name='batch-delete-students'),
    
]