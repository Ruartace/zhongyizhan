from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'recitationperformance-types', views.RecitationPerformanceViewSet, basename='recitationperformance-type')
router.register(r'recitationperformance-categories', views.RecitationPerformanceCategoryViewSet, basename='recitationperformance-category')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-recitationperformance-category/', views.add_recitationperformance_category, name='add-recitationperformance-category'),
    path('delete-recitationperformance-category/', views.delete_recitationperformance_category, name='delete-recitationperformance-category'),
    path('update-recitationperformance-category/', views.update_recitationperformance_category, name='update-recitationperformance-category'),
    path('get-recitationperformance-categories/', views.get_recitationperformance_categories, name='get-recitationperformance-categories'),

    # 报名主表相关
    path('applications/', views.submission_recitation_list, name='submission-recitation-list'),
    path('applications/<int:pk>/', views.submission_recitation_detail, name='submission-recitation-detail'),
    path('applications/<int:pk>/submit/', views.submit_recitation, name='submit-recitation'),
    
    # 参赛人员相关
    path('participant/<int:submission_id>/add-teacher/', views.add_teacher_participant, name='add-teacher-participant'),
    path('participant/<int:submission_id>/add-student/', views.add_student_participant, name='add-student-participant'),
    path('participants/teacher/<int:teacher_id>/', views.delete_teacher_participant, name='delete-teacher-participant'),
    path('participants/student/<int:student_id>/', views.delete_student_participant, name='delete-student-participant'),
    path('participants/teachers/batch-delete/', views.batch_delete_teachers, name='batch-delete-teachers'),
    path('participants/students/batch-delete/', views.batch_delete_students, name='batch-delete-students'),
    
]