from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'dramaperformance-types', views.DramaPerformanceViewSet, basename='dramaperformance-type')
router.register(r'dramaperformance-categories', views.DramaPerformanceCategoryViewSet, basename='dramaperformance-category')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-dramaperformance-category/', views.add_dramaperformance_category, name='add-dramaperformance-category'),
    path('delete-dramaperformance-category/', views.delete_dramaperformance_category, name='delete-dramaperformance-category'),
    path('update-dramaperformance-category/', views.update_dramaperformance_category, name='update-dramaperformance-category'),
    path('get-dramaperformance-categories/', views.get_dramaperformance_categories, name='get-dramaperformance-categories'),

    # 报名主表相关
    path('applications/', views.submission_drama_list, name='submission-drama-list'),
    path('applications/<int:pk>/', views.submission_drama_detail, name='submission-drama-detail'),
    path('applications/<int:pk>/submit/', views.submit_drama, name='submit-drama'),
    
    # 参赛人员相关
    path('participant/<int:submission_id>/add-teacher/', views.add_teacher_participant, name='add-teacher-participant'),
    path('participant/<int:submission_id>/add-student/', views.add_student_participant, name='add-student-participant'),
    path('participants/teacher/<int:teacher_id>/', views.delete_teacher_participant, name='delete-teacher-participant'),
    path('participants/student/<int:student_id>/', views.delete_student_participant, name='delete-student-participant'),
    path('participants/teachers/batch-delete/', views.batch_delete_teachers, name='batch-delete-teachers'),
    path('participants/students/batch-delete/', views.batch_delete_students, name='batch-delete-students'),
]
    