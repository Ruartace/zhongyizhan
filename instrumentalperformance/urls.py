from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'instrumentalperformance-types', views.InstrumentalPerformanceViewSet, basename='instrumentalperformance-type')
router.register(r'instrumentalperformance-categories', views.InstrumentalPerformanceCategoryViewSet, basename='instrumentalperformance-category')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-instrumentalperformance-category/', views.add_instrumentalperformance_category, name='add-instrumentalperformance-category'),
    path('delete-instrumentalperformance-category/', views.delete_instrumentalperformance_category, name='delete-instrumentalperformance-category'),
    path('update-instrumentalperformance-category/', views.update_instrumentalperformance_category, name='update-instrumentalperformance-category'),
    path('get-instrumentalperformance-categories/', views.get_instrumentalperformance_categories, name='get-instrumentalperformance-categories'),

    # 报名主表相关
    path('applications/', views.submission_instrumental_list, name='submission-instrumental-list'),
    path('applications/<int:pk>/', views.submission_instrumental_detail, name='submission-instrumental-detail'),
    path('applications/<int:pk>/submit/', views.submit_instrumental, name='submit-instrumental'),
    
    # 参赛人员相关
    path('participant/<int:submission_id>/add-teacher/', views.add_teacher_participant, name='add-teacher-participant'),
    path('participant/<int:submission_id>/add-student/', views.add_student_participant, name='add-student-participant'),
    path('participants/teacher/<int:teacher_id>/', views.delete_teacher_participant, name='delete-teacher-participant'),
    path('participants/student/<int:student_id>/', views.delete_student_participant, name='delete-student-participant'),
    path('participants/teachers/batch-delete/', views.batch_delete_teachers, name='batch-delete-teachers'),
    path('participants/students/batch-delete/', views.batch_delete_students, name='batch-delete-students'),
    
]